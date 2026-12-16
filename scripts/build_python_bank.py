import json,random,math,collections,pathlib
from itertools import product
R=random.Random(3135)
bank=[]
def add(c,slides,topic,q,correct,wrong,why,d=4,trap=None):
    opts=[str(correct)]+list(map(str,wrong))
    assert len(opts)==4 and len(set(opts))==4,(q,opts)
    bank.append(dict(chapter=c,topic=topic,question=q,options=opts,answer=0,difficulty=d,explanation=why,source=f'CO3135 · Session {c:02} · Slide {slides}',trap=trap or '',takeaway='',published=True))
def code(s):return '\n```python\n'+s+'\n```'
def calc(c,slides,topic,q,correct,distr,why,d=4):
    wrong=[]
    for x in distr:
        if str(x)!=str(correct) and str(x) not in list(map(str,wrong)):wrong.append(x)
    if len(wrong)<3 and isinstance(correct,(int,float)):
        for z in [correct+1,correct-1,correct+2,correct*2]:
            if z!=correct and str(z) not in list(map(str,wrong)):wrong.append(z)
    assert len(wrong)>=3,(q,correct,distr)
    if topic in {'Join cardinality','Chain rule','Gradient accumulation','Optimizer step','Grounding','Chunking','Reranking','Token costs','Context budget','Cross-entropy','Broadcasting','Stack / concatenate','Frozen backbone'} and d==4:d=5
    traps={
        'Broadcasting':'So shape từ chiều cuối, không ghép từ chiều đầu.',
        'Object model':'Sao chép nông không tách object lồng bên trong.',
        'Mutable default':'Default mutable tồn tại qua nhiều lần gọi hàm.',
        'Closures':'Closure đọc giá trị lúc gọi, không phải lúc tạo.',
        'Iterator exhaustion':'Iterator đã tiêu thụ không tự khởi động lại.',
        'Mutation / rebinding':'+= có thể mutate; + tạo object mới.',
        'Join cardinality':'Key trùng hai phía có thể nhân số hàng; không mặc định one-to-one.',
        'Confusion matrix':'Chọn mẫu số theo đại lượng cần đo; accuracy không thay cho recall.',
        'Gradient accumulation':'Phân biệt số microbatch và số lần cập nhật tham số.',
        'Cross-entropy':'Dùng log tự nhiên và xác suất lớp đúng, không phải xác suất lớn nhất.',
        'Context budget':'Tổng token input và output phải nằm trong giới hạn đã cho.',
        'Reranking':'Phân biệt tập candidate, thứ hạng và số kết quả cuối.',
        'Stack / concatenate':'Stack tạo chiều mới; concatenate nối chiều có sẵn.',
        'Data splitting':'Tách tập trước khi fit preprocessing.',
        'Frozen backbone':'Đóng băng tham số không đồng nghĩa bỏ qua forward pass.',
        'Shared storage':'Cùng vùng nhớ không có nghĩa cùng object Python.',
    }
    add(c,slides,topic,q,correct,wrong[:3],why,d,trap=traps.get(topic))
def case(c,slide,topic,stem,good,bad1,bad2,bad3,why,d=3):
    add(c,slide,topic,stem,good,[bad1,bad2,bad3],why,d)
# 1: executable snippets with independently derived outputs
def pyq(src,slides,topic,wrong,why,d=4):
    import io,contextlib
    o=io.StringIO()
    try:
        with contextlib.redirect_stdout(o):exec(src,{})
        ans=o.getvalue().strip()
    except Exception as e:ans=type(e).__name__
    calc(1,slides,topic,'Kết quả khi chạy đoạn Python sau là gì?'+code(src),ans,wrong,why,d)
for i in range(1,9):
    a,b=i,i+11
    pyq(f'a = [[{a}], [{b}]]\nb = a.copy()\nb[0].append(7)\nb[1] = [0]\nprint(a)', '7–15','Object model',[str([[a],[b]]),str([[a,7],[0]]),str([[a],[0]])],'Shallow copy tách list ngoài nhưng chia sẻ list con; append tác động list con, còn gán b[1] thay binding riêng.',5)
    pyq(f'def f(x, acc=[]):\n    acc.append(x)\n    return acc\na=f({a})\nb=f({b})\nprint(a, b)', '17–22','Mutable default',[f'[{a}] [{b}]',f'[{a}] [{a}, {b}]',f'[{b}] [{b}]'],'Default được tạo khi def chạy; hai tên trỏ tới một list đã tích lũy cả hai phần tử.',4)
    pyq(f'fs = [lambda: i for i in range({a+2})]\nprint([f() for f in fs[:3]])','32–40','Closures',[str([0,1,2]),str([a,a,a]),str([a+2]*3)],'Lambda đọc binding i khi được gọi, sau vòng lặp i bằng giá trị cuối; slicing danh sách hàm không đổi closure.',5)
    pyq(f'g = (i*i for i in range({a+2}))\nprint(next(g), sum(g), list(g))','43–47','Iterator exhaustion',[f'0 {a+2} []',f'1 {sum(j*j for j in range(a+2))} []',f'0 {sum(j*j for j in range(a+2))} [0]'],'next tiêu thụ phần tử đầu, sum tiêu thụ phần còn lại, iterator đã cạn nên list(g) rỗng.')
    pyq(f'a = [{a}, {b}]\nb = a\na += [0]\na = a + [9]\nprint(b, a)','7–15','Mutation / rebinding',[f'[{a}, {b}] [{a}, {b}, 0, 9]',f'[{a}, {b}, 0, 9] [{a}, {b}, 0, 9]',f'[{a}, {b}, 0] [{a}, {b}, 9]'],'+= với list sửa object gốc; + tạo list mới rồi gán lại a. b vẫn giữ list đã append 0.',5)
    pyq(f'rows=[({a}, 2),({b}, 1),({a}, 3)]\nrows.sort(key=lambda r:r[1])\nprint(rows[0], rows[-1])','32–40','Sorting',[f'({a}, 2) ({a}, 3)',f'({a}, 3) ({b}, 1)',f'({b}, 1) ({a}, 2)'],'Key chọn phần tử thứ hai của tuple; sort sắp tại chỗ theo 1, 2, 3.')
    pyq(f'def f(*args, sep=":", **kw):\n    return len(args), sep, len(kw)\nprint(f({a}, {b}, sep="-", x=1, y=2))','17–22','Function signature',["(4, '-', 0)","(3, ':', 2)","(2, ':', 3)"],'Hai positional trong args, sep là keyword-only được bind riêng, x/y nằm trong kwargs.',3) if i==1 else pyq(f'def f(x, *args, **kw):\n    return x + sum(args), len(kw)\nprint(f({a}, {b}, {a+1}, k=3))','17–22','Function signature',[str((a+b,1)),str((a+b+a+1,0)),str((b+a+1,1))],'x nhận đối số đầu, args là tuple hai đối số còn lại; kw chứa một key.',3)
    pyq(f'xs = [{a}, {b}, 0]\nprint([x+1 for x in xs if x], list(zip(xs, range(2))))','32–40','Comprehensions / zip',[f'[{a+1}, {b+1}, 1] {[(a,0),(b,1)]}',f'[{a+1}, {b+1}] {[(a,0),(b,1),(0,2)]}',f'[{a}, {b}] {[(a,0),(b,1)]}'],'0 falsy nên bị loại; zip mặc định dừng khi iterable ngắn hơn hết phần tử.',4)
# remaining conceptual cards: each has genuine case, variants via contextual scenario
def families(c,slide,topic,entries):
    ranges={
      (4,'Table reasoning'):['8–17','12–17','12–17','19–20','19–20','8–17','22–26','28–35','28–35','28–35','37–42','37–42','44–58','44–58','37–42','22–26','28–35','28–35','44–58','8–17'],
      (5,'Leakage and preprocessing'):['27–31','27–31','18–25','18–25','8–16','8–16','8–16','27–31','27–31','18–25','33–39','33–39','33–39','33–39','33–39','41–53','41–53','18–25','41–53','27–31'],
      (6,'Evaluation reasoning'):['14–15','8–12','17–27','17–27','30–34','30–34','30–34','30–34','8–12','8–12','35–40','35–40','35–40','35–40','30–34','42–55','42–55','42–55','42–55','35–40'],
      (7,'Model reasoning'):['8–10','8–10','8–10','8–10','8–10','12–19','12–19','12–19','12–19','21–24','21–24','21–24','21–24','26–32','26–32','26–32','26–32','26–32','26–32','34–49','34–49','34–49','34–49','12–19','21–24','8–10','21–24','21–24','34–49','34–49'],
      (8,'LLM and retrieval reasoning'):['8–9','8–9','11–17','11–17','11–17','19–25','11–17','19–25','19–25','27–30','27–30','27–30','32–40','32–40','32–40','32–40','32–40','32–40','32–40','32–40','8–9','8–9','42–50','42–50','32–40','32–40','42–50','27–30','42–50','11–17'],
      (9,'RAG and agent reasoning'):['8–12','8–12','8–12','8–12','14–19','14–19','14–19','14–19','14–19','14–19','14–19','21–27','21–27','21–27','21–27','21–27','29–34','29–34','29–34','29–34','29–34','36–37','36–37','36–37','39–49','39–49','39–49','39–49','39–49','21–27'],
    }.get((c,topic))
    for index,e in enumerate(entries):
        stem,good,*rest=e.split('|')
        assert len(rest)==4
        case(c,ranges[index] if ranges else slide,topic,stem,good,*rest[:3],rest[3],d=2 if index%4==0 else 3)
families(1,'24–30','OOP',[
'Trong diamond D(B,C), B và C cùng kế thừa A. super() chạy trong method của B trên D gọi lớp nào tiếp theo nếu C có method tương ứng?|C theo MRO của D|A vì là cha của B|D vì instance là D|B vì method đang ở B|super() tìm lớp tiếp theo trong MRO thực tế, không cố định cha trực tiếp.',
'Class khai báo items=[] bên ngoài __init__; hai instance cùng append. Cách sửa đúng?|Tạo self.items=[] trong __init__|Thêm @staticmethod cho append|Thêm __repr__ cho class|Đổi self thành tham số x|Class attribute mutable có thể dùng chung; instance attribute tạo riêng.'
,'Dùng dataclass với field list riêng cho mỗi instance. Chọn gì?|field(default_factory=list)|field(default=[])|items = [] ở class body|field(default_factory=[])|Factory được gọi cho mỗi instance và list là callable.'
,'Khi cần biểu diễn object để debug, method phù hợp nhất?|__repr__|__len__|__eq__|__iter__|__repr__ biểu diễn object; các dunder khác có nhiệm vụ riêng.'
,'a == b trả True với hai instance. Kết luận chắc chắn?|Giá trị so sánh theo __eq__ là True|Hai instance chung identity|Hai instance chung storage|Hai instance cùng hash do mặc định|Equality là hợp đồng so sánh, không khẳng định identity.'
])
families(1,'49–56','Exceptions and files',[
'Đọc CSV có một dòng số sai định dạng. Cách xử lý giữ các dòng tốt và quan sát lỗi?|Bắt ValueError cho từng dòng và ghi lỗi|Bắt mọi exception quanh chương trình và bỏ qua|Bỏ toàn bộ file nếu một số sai|Ép tất cả dữ liệu thành chuỗi và huấn luyện|Bắt đúng loại lỗi ở phạm vi nhỏ, log để kiểm chất lượng.',
'Khi lỗi xảy ra trong with open(...) as f, điều gì đúng?|Context manager vẫn thực hiện dọn tài nguyên|File luôn ở trạng thái mở tới cuối process|except tự động sửa nội dung file|with tự bỏ qua mọi exception|Context manager thực thi __exit__ kể cả có exception; không tự đảm bảo suppress lỗi.',
'Đã có chuỗi JSON trong RAM và muốn parse. API nào?|json.loads(s)|json.load(s)|json.dumps(s)|json.dump(s)|loads đọc chuỗi, load nhận file-like; dumps/dump serialize.',
'Trong try/except/else/finally, else chạy khi nào?|Khi try hoàn tất mà không có exception|Mỗi khi except bắt được lỗi|Khi finally ném lỗi|Chỉ khi try có return|else chạy khi try hoàn tất bình thường (không return/break/continue).',
'Ghép đường dẫn nền tảng khác nhau. Chọn?|Path("data") / "readings.csv"| "data" + "readings.csv"|json.loads("data/readings.csv")|open("data") + "readings.csv"|pathlib hỗ trợ ghép path rõ và portable.'
])
families(1,'58–78','Performance and verification',[
'CPU-bound Python thuần trên CPython GIL thông thường, 8 threads đảm bảo gì?|Không đảm bảo tăng tốc song song bytecode|Luôn tăng tốc 8 lần|Luôn dùng cùng 8 GPU|Mỗi thread có interpreter riêng|GIL giới hạn chạy Python bytecode song song; I/O và native kernels khác.',
'Muốn so loop và NumPy, benchmark công bằng cần gì?|Cùng dữ liệu, phép tính và chi phí chuyển đổi phù hợp|Chỉ đo NumPy sau khi bỏ hết overhead|So hai kích thước input khác nhau|Chỉ dùng một kết quả nhanh nhất|Đo cùng workload và điều kiện; ghi rõ boundary.',
'Type hint x:int có tác dụng nào mặc định?|Mô tả hợp đồng cho công cụ kiểm tra|Ép mọi x thành int khi gọi|Ném TypeError cho mọi float|Tự thêm assertion khi chạy|Python type hints không mặc định enforce runtime.',
'Agent tạo pipeline chạy nhưng fit scaler trước split. Kiểm tra nào phát hiện chính xác?|Audit preprocessing và train/test separation|Chỉ chạy python -m py_compile|Chỉ kiểm số dòng code|Chỉ tăng số lần chạy|Code chạy vẫn có thể sai logic và leakage.',
'Thay đổi dependency giữa hai project độc lập. Cách giảm xung đột?|Tạo môi trường ảo riêng mỗi project|Dùng cùng global site-packages bắt buộc|Đổi tên file Python|Chỉ đặt random.seed|venv cô lập dependency.',
'Muốn kiểm tra cleaner không mất hàng hợp lệ, cần gì?|Test input nhỏ với expected rows rõ ràng|Chỉ kiểm không có SyntaxError|Chỉ kiểm input tồn tại|Chỉ kiểm runtime dưới 1 giây|Test behavior và invariants, không chỉ syntax.',
'Git có ích gì trong workflow agent?|Review diff và revert thay đổi đã commit|Bảo đảm mọi câu trả lời đúng|Thay thế toàn bộ unit test|Tự ngăn mọi secret bị commit|Version control hỗ trợ kiểm soát thay đổi, không chứng minh correctness.',
'Seed giống nhau giữa hai hardware/version đảm bảo gì?|Giúp kiểm soát ngẫu nhiên nhưng không đảm bảo tuyệt đối|Luôn identical bit-for-bit|Tự fix mọi race condition|Chỉ ảnh hưởng file CSV|Seed là một thành phần reproducibility, cần kiểm soát environment và thuật toán.',
'Khi hàm không có return value, Python trả gì?|None|False|0|Chuỗi rỗng|Hàm không return giá trị trả None.',
'Counter phù hợp nhất với tác vụ nào?|Đếm frequency của các phần tử|Sắp xếp theo tensor axes|Khởi tạo GPU arena|Parse JSON schema|Counter ánh xạ hashable item tới counts.',
'Decorator làm gì với function?|Nhận function và trả object thay thế function|Luôn chạy function đúng một lần|Luôn deep copy closure|Biến function thành class bắt buộc|Decorator được áp dụng khi định nghĩa; wrapper có thể gọi function gốc.',
'Generator dùng cho dữ liệu lớn vì sao?|Chỉ tính phần tử theo nhu cầu|Luôn lưu toàn bộ input vào RAM|Tự tạo nhiều GPU|Luôn chạy nhanh hơn list|Lazy evaluation giới hạn memory output nhưng không bảo đảm nhanh hơn.'
])
# 1 count 86; add distinct code outputs via 14 variants
for i in range(7):
    pyq(f'a=[{i}, {i+2}]\nb=a[:]\nb[0]=99\nprint(a==b, a is b)','7–15','Equality',[ 'True False','False True','True True'],'Slice tạo list ngoài độc lập; gán b[0] không sửa a, giá trị khác và identity khác.',2)
    pyq(f'x={i+1}\ntry:\n    print(x // 0)\nexcept ZeroDivisionError:\n    print("caught")\nfinally:\n    print(x)','49–56','Exception flow',[f'caught',f'{i+1}\ncaught','ZeroDivisionError'],'except xử lý lỗi chia cho 0; finally vẫn chạy sau except.',4)
assert len(bank)==100,len(bank)
# 2: shape arithmetic, memory and numerical operators
for n in range(3,13):
    m=n+1;k=n+2
    calc(2,'31–36','Reduction',f'X.shape=({n},{m},{k}). X.mean(axis=(0,2)).shape?',f'({m},)',[f'({n},)',f'({k},)',f'({n},{k})'],'Các trục 0,2 bị loại; chỉ còn trục 1.')
    calc(2,'38–43','Broadcasting',f'Broadcast ({n},1,{k}) + (1,{m},{k}) ra shape nào?',f'({n},{m},{k})',[f'({n},1,{k})',f'({m},{n},{k})','ValueError'],'Trục size 1 mở rộng và các trục còn lại tương thích.')
    calc(2,'38–43','Broadcasting',f'X.shape=({n},{m}). Cần trừ trung bình riêng từng hàng. mu phải có shape nào để broadcast trực tiếp?',f'({n},1)',[f'({n},)',f'(1,{m})',f'({m},1)'],'Một scalar cho mỗi hàng, giữ axis 1 bằng keepdims.')
    calc(2,'45–47','Matrix product',f'A.shape=({n},{m}), B.shape=({m},{k}). (A @ B).shape?',f'({n},{k})',[f'({m},{m})',f'({n},{m})',f'({k},{n})'],'Matmul thu gọn chiều trong m; giữ chiều ngoài.')
    calc(2,'24–29','Indexing',f'a.shape=({n},{m},{k}). a[0:2, 1, :].shape?',f'(2,{k})',[f'(2,1,{k})',f'({n},{k})',f'(2,{m})'],'Slice giữ trục 0, integer loại trục 1, : giữ trục cuối.')
    calc(2,'18–22','Reshape',f'Cho a=np.arange({n*m}).reshape({n},{m}); b=a.T. b[1, 2] bằng?',2*m+1,[m+2,2*n+1,2*m+2],'Transpose đổi trục; b[1,2]=a[2,1]=2*m+1.')
    calc(2,'8–16','Dtype memory',f'Mảng float32 ({n},{m},{k}) lưu dữ liệu chiếm bao nhiêu byte (không tính metadata)?',n*m*k*4,[n*m*k*8,n*m*k,n*m*k*2],'float32 có 4 bytes/element; nhân tổng số phần tử.')
    calc(2,'45–47','Stack / concatenate',f'Có {n} mảng shape ({m},{k}). np.stack(arrays,axis=1).shape?',f'({m},{n},{k})',[f'({n},{m},{k})',f'({m*n},{k})',f'({m},{k*n})'],'Stack thêm trục mới tại axis 1; concatenate ghép trên trục hiện có.')
for i in range(5):
    calc(2,'24–29','View / copy',f'a=np.arange({i+8}); b=a[{i}:{i+3}]; c=a[[{i},{i+1}]]; b[0]=99; c[1]=88. a[{i}:{i+2}] là?',f'[99 {i+1}]',[f'[{i} 88]',f'[99 88]',f'[{i} {i+1}]'],'Basic slice chia sẻ buffer; fancy indexing tạo copy.')
    calc(2,'45–47','argmax',f'M=np.array([[{i}, {i+9}, {i+1}], [{i+8}, {i}, {i+2}]]). M.argmax(axis=1)?','[1 0]',['[0 1]',f'[{i+9} {i+8}]','[1 2]'],'argmax trả vị trí cực đại từng hàng, không trả giá trị.')
families(2,'49–66','Visualization',[
'Ảnh RGB shape (3,64,64) cần hiển thị imshow. Chuyển nào đúng?|transpose(1,2,0)|reshape(64,64,3)|transpose(0,2,1)|flatten()|Transpose hoán vị axis, reshape không sửa đúng thứ tự channel.',
'Muốn xem tương quan hai đặc trưng liên tục. Plot nào phù hợp?|Scatter plot|Histogram đơn biến|Pie chart|Line theo index tùy ý|Scatter thể hiện các cặp tọa độ của hai biến.',
'Muốn so phân bố của một feature. Dùng gì?|Histogram|Scatter một điểm|Line theo tên class|imshow vector thô|Histogram thể hiện tần suất theo bins.',
'np.shares_memory(a,b) trả True. Điều này chứng minh gì?|Có vùng dữ liệu bị chia sẻ|Hai shape giống nhau|Hai object cùng identity|Hai array luôn contiguous|Memory overlap khác identity và shape.',
'np.arange(0,5,2) xuất hiện phần tử 5 không?|Không, stop exclusive|Có, luôn gồm endpoint|Có nếu dtype float|Có nếu step là số chẵn|arange giống range về stop; linspace mặc định gồm endpoint.',
'np.ones((3,4))+np.ones((3,)) thất bại. Vì sao?|4 và 3 xung đột ở trục cuối|3 và 3 xung đột ở trục đầu|Mảng phải chung rank|Cả hai phải cùng dtype int|Broadcast align từ phải sang trái.',
'Trường hợp nào cần dùng & thay vì and?|Kết hợp hai boolean mask ndarray|Kết hợp hai bool scalar bắt buộc|Nhân hai ma trận|Nối hai vector|& là elementwise, and đòi truth value của toàn array.',
'Muốn random reproducible và độc lập. Cách phù hợp?|Tạo default_rng(seed) và truyền generator|Reset global seed mỗi phép tính|Bỏ seed và gọi random liên tục|Dùng np.zeros thay randomness|Generator có state riêng, giúp tái lập.',
'BGR bị đọc như RGB; shape vẫn đúng. Vì sao nguy hiểm?|Sai ý nghĩa channel mà không báo lỗi shape|Luôn ném TypeError|Luôn hoán vị trục chính xác|Tự động sửa khi gọi imshow|Semantic layout phải được kiểm cùng shape.',
'Figure và Axes khác gì?|Figure là canvas; Axes là một plot|Figure là một scalar; Axes là tensor|Figure là trục x; Axes là trục y|Figure là legend; Axes là title|Một Figure chứa một hoặc nhiều Axes.'
])
assert len(bank)==200,len(bank)
# 3
for i in range(1,11):
    calc(3,'16–21','Shared storage',f'a=np.array([{i}.0, 2.0]); t=torch.from_numpy(a); u=torch.tensor(a); t[0]=99; u[1]=88. Giá trị a?',f'[99.0, 2.0]',[f'[{i}.0, 88.0]',f'[99.0, 88.0]',f'[{i}.0, 2.0]'],'from_numpy chia sẻ buffer; tensor copy.')
    calc(3,'30–37','Autograd',f'x=torch.tensor({i}.0,requires_grad=True). y=x**2 + 3*x; y.backward(). x.grad.item()?',2*i+3,[2*i,i*i+3*i,i+3],'dy/dx = 2x + 3.')
    calc(3,'30–37','Gradient accumulation',f'x={i}.0 là leaf tensor cần grad. Lặp 3 lần tạo y=x**2 mới và gọi backward, không clear grad. grad cuối?',6*i,[2*i,3*i,4*i],'Mỗi lần backward cộng 2x vào grad; 3 lần thành 6x.')
    calc(3,'30–37','Optimizer step',f'Với x={i}.0, loss=x**2, SGD lr=0.1, một update không momentum. x mới?',f'{0.8*i:.1f}',[f'{1.2*i:.1f}',f'{0.9*i:.1f}',f'{i:.1f}'],'SGD x ← x - lr*(2x) = 0.8x.')
    calc(3,'23–28','Tensor memory',f'Tensor float64 ({i+2},128) đổi sang float32. Dữ liệu output chiếm bao nhiêu bytes?',(i+2)*128*4,[(i+2)*128*8,(i+2)*128*2,(i+2)*128],'float32 4 bytes/element; float64 8.')
    calc(3,'50–62','Projection pushdown',f'Parquet có {i+8} cột float32, {i+2} triệu hàng. Chỉ đọc 2 cột. Bao nhiêu MB dữ liệu số chưa nén của 2 cột (MB=10^6 bytes)?',8*(i+2),[4*(i+2),8*(i+8),4*(i+8)*(i+2)],'2 cột × số hàng × 4 bytes; thực tế compressed I/O khác.')
families(3,'16–35','Conversion',[
'Tensor CPU cần grad, muốn NumPy để log mà không giữ graph. Cách nào?|t.detach().numpy()|t.numpy()|t.requires_grad_().numpy()|torch.tensor(t).cuda().numpy()|Cắt graph trước khi convert CPU tensor.',
'Tensor GPU cần grad, lấy ndarray. Cách nào?|t.detach().cpu().numpy()|t.detach().numpy()|t.cpu().numpy()|t.cuda().numpy()|Detach và chuyển CPU trước khi NumPy.',
'Muốn bản sao độc lập không graph. Cách nào?|t.detach().clone()|t.detach()|t.view(-1)|t.numpy()|detach cắt graph, clone tách storage.',
'Inference với dropout. Cần thao tác nào?|model.eval() và torch.no_grad()|Chỉ model.eval() để tắt graph|Chỉ torch.no_grad() để tắt dropout|Chỉ optimizer.zero_grad()|eval thay layer behavior; no_grad ngừng recording.',
'Model GPU, batch CPU. Chọn sửa nào?|Chuyển batch tới device của model|Chuyển labels thành float64|Gọi backward trước forward|Dùng reshape thay chuyển device|Các operand phải có device tương thích.',
'Layer float32 nhận NumPy float64. Sửa ở boundary?|Chuyển input sang float32 tương thích model|Luôn chuyển labels sang float32|Tắt gradient cho mọi tham số|Đổi CPU thành GPU nhưng giữ dtype|dtype phải phù hợp; device là vấn đề riêng.',
't.to("cuda") gọi mà bỏ kết quả. t ban đầu CPU. Kết luận?|t vẫn là CPU|t đã tự chuyển GPU|t trở thành ndarray|t bị xóa storage|to trả tensor kết quả, không mutate t tại chỗ.',
'Khi gọi backward hai lần trên cùng graph mặc định?|Có thể lỗi vì graph đã giải phóng|Luôn trả grad=0|Luôn tự tạo graph mới|Luôn copy sang CPU|Graph trung gian thường được giải phóng sau backward.',
'Gradient biểu thị gì?|Đạo hàm loss theo tham số|Giá trị tham số sau update|Learning rate tự động|Số batch mỗi epoch|Gradient là độ nhạy, optimizer quyết định update.',
'TensorFlow GradientTape có nhiệm vụ gì?|Ghi phép toán để tính gradient|Chỉ chuyển dtype|Nén tensor thành Parquet|Thay thế toàn bộ optimizer|Tape ghi operations, lấy gradient theo biến.'
])
families(3,'43–62','Columnar storage',[
'Arrow và Parquet khác nhau thế nào?|Arrow chủ yếu layout RAM, Parquet lưu cột trên disk|Arrow là file CSV, Parquet là Python list|Arrow là optimizer, Parquet là gradient|Cả hai chỉ dành GPU|Layout trao đổi bộ nhớ khác định dạng lưu trữ.',
'Projection pushdown giảm công việc gì?|Đọc cột không cần thiết|Tự xóa nhãn sai|Tự train classifier|Bỏ batch cuối|Chỉ đọc cột phục vụ truy vấn.',
'Predicate pushdown giúp gì?|Có thể bỏ row groups không thỏa điều kiện|Luôn đọc mọi row group trước|Tự giảm số features|Tự thay metric|Statistics có thể skip vùng dữ liệu không phù hợp.',
'Lazy scan Polars thực thi lúc nào?|Khi collect hoặc thao tác yêu cầu kết quả|Ngay khi tạo plan|Ngay khi gọi select luôn|Chỉ khi chuyển GPU|Lazy xây plan để optimizer tối ưu rồi mới thực thi.',
'Vì sao cột mixed dtype không phù hợp tensor số duy nhất?|Tensor số thường đồng nhất dtype|Tensor không có shape|Tensor không thể chứa matrix|Tensor chỉ đọc CSV|Bảng có schema, null, loại dữ liệu đa dạng.',
'Arrow conversion có luôn zero-copy?|Không, phụ thuộc layout và kiểu dữ liệu|Có, kể cả chuyển CPU→GPU|Có cho mọi string null|Chỉ cần gọi clone|Zero copy cần layout và buffer phù hợp.',
'So tốc độ CSV và Parquet, điều kiện nào phù hợp?|Cùng projection, filter và workload thực tế|CSV đọc mọi hàng còn Parquet bảng khác|Chỉ so file size không chạy|Dùng máy khác không ghi cấu hình|Benchmark phải công bằng và rõ chi phí.',
'Dataset đọc từ disk rồi đến GPU. Thứ tự nào hợp lý?|Read narrow → convert dtype → tensor → device|GPU → CSV → train split → Arrow|Copy mọi cột → float64 → discard input|Train → read Parquet → label|Tránh I/O, conversion và transfer thừa.',
'Khi dtype float64 cần đổi float32, zero-copy toàn chuỗi có chắc không?|Không, dtype mới thường cần storage khác|Có, reinterpret luôn giữ số|Có nếu input là list|Có nếu gọi detach|Thay precision thường thực sự convert values.',
'Muốn một cột cụ thể từ pandas.read_parquet, cách nào tốt?|Truyền columns=[...] khi đọc|Đọc toàn bộ rồi mới drop cột|Convert mọi cột sang list|Đọc hai file CSV khác|Projection tại read boundary giảm dữ liệu thừa.'
])
for i in range(10):
    calc(3,'30–37','Chain rule',f'x={i+1}.0; a=2*x; loss=a**2. Đạo hàm theo x?',8*(i+1),[4*(i+1),2*(i+1),4*(i+1)**2],'dL/dx=2a·2=8x.')
    calc(3,'30–37','Clear gradients',f'x={i+1}.0, hai lần y=x**3 được tạo lại, gọi zero_() giữa hai backward. Grad cuối?',3*(i+1)**2,[6*(i+1)**2,(i+1)**3,3*(i+1)**2+1],'Clear grad loại tích lũy cũ; đạo hàm 3x².')
assert len(bank)==300,len(bank)
# 4 table cardinality, grouping, selection
for n in range(3,13):
    m=n+1
    for kind,correct in [('inner',n*m),('left',n*m+2),('outer',n*m+5)]:
        calc(4,'28–35','Join cardinality',f'Bảng L có {n} dòng key A và 2 dòng key B; R có {m} dòng key A và 3 dòng key C. {kind} merge theo key trả bao nhiêu hàng?',correct,[n+m+5,n*m,n*m+2,n*m+3,n*m+5,correct+1],'Các bản ghi trùng A tạo tích Descartes n×m; left giữ B, outer giữ thêm C.')
    calc(4,'12–17','loc / iloc',f'DataFrame index [{10*n}, {10*n+10}, {10*n+20}] và cột v=[7,8,9]. df.loc[{10*n}:{10*n+10},"v"].tolist()?', '[7, 8]',['[7]','[8, 9]','[7, 8, 9]'],'loc slice theo label, gồm endpoint.')
    calc(4,'22–26','Group transform',f'DataFrame {n} nhóm, mỗi nhóm {m} hàng, không null. groupby("key")["v"].transform("mean") có bao nhiêu values?',n*m,[n,m,n+m],'transform giữ index gốc, một giá trị cho từng hàng.')
    calc(4,'22–26','Group aggregate',f'Bảng có {n*m} hàng, {n} key duy nhất. groupby("key")["v"].agg(["mean","sum"]).shape?',f'({n},2)',[f'({n*m},2)',f'(2,{n})',f'({n},1)'],'Một hàng mỗi group, hai cột thống kê.')
    calc(4,'28–35','Concat',f'concat hai DataFrame cùng schema, lần lượt {n} và {m} hàng, axis=0, ignore_index=True. Số hàng?',n+m,[n*m,max(n,m),n+m+1],'Stack theo axis=0 nối hàng, không tự deduplicate.')
    calc(4,'19–20','Missing values',f'Cột có {n} NaN và {m} giá trị số. count() trả?',m,[n,n+m,0],'count bỏ qua missing; size tính tất cả.')
families(4,'8–58','Table reasoning',[
'df["x"] và df[["x"]] khác nhau thế nào?|Series và DataFrame|DataFrame và Series|Hai Series có cùng rank|Hai ndarray không index|Double brackets chọn danh sách cột và giữ rank 2.',
'Index sau filter là [5,9,15]. Lấy hàng đầu tiên bằng cách nào?|df.iloc[0]|df.loc[0]|df.loc[1]|df.iloc[5]|iloc dùng vị trí, loc dùng label.',
'Muốn thay x ở các dòng thỏa mask trong df. Chọn gì?|df.loc[mask,"x"]=0|sub=df[mask]; sub["x"]=0|df[mask]["x"]=0|df["x"].copy().iloc[0]=0|Gán một bước qua df.loc tránh chained assignment.',
'Điền NaN bằng median dùng cho model. Lấy median ở đâu?|Train data|Toàn bộ data trước split|Test data duy nhất|Validation và test gộp lại|Median là parameter fitted, phải học trên train.',
'Muốn kiểm missing chính xác. Chọn gì?|df.isna()|df == np.nan|df == 0|df.astype(str) == ""|isna nhận diện nhiều kiểu missing.',
'Series s index [a,b], t index [b,a]. s+t căn theo gì?|Index label|Vị trí tuyệt đối|Thứ tự dtype|Độ dài tên index|Pandas alignment theo label.',
'GroupBy muốn tạo tỷ lệ mỗi transaction trên tổng city. Dùng gì?|transform("sum") để align từng hàng|agg("sum") rồi chia theo position|drop_duplicates sau merge|sort_index để tính total|transform trả kết quả cùng index.',
'Muốn giữ tất cả khách hàng kể cả chưa có đơn, customer ở trái. Join nào?|Left join|Inner join|Right join|Cross join|Left giữ key phía trái, nhưng có thể nhân rows.',
'Muốn đảm bảo right key là duy nhất khi nhiều left rows. validate?|many_to_one|one_to_many|many_to_many|cross|Many left rows hợp nhất với một right row cho mỗi key.',
'Phát hiện unmatched keys sau merge outer. Dùng gì?|indicator=True|sort=True|copy=True|suffixes=("_x","_y")|Indicator cung cấp left_only/right_only/both.',
'Lazy Polars có lợi ích gì?|Optimizer nhìn plan trước khi thực thi|Mọi câu lệnh tự chạy ngay|Không bao giờ đọc disk|Chỉ tối ưu kiểu string|Lazy cho projection/predicate pushdown.',
'Engine phù hợp truy vấn SQL trên file Parquet không server?|DuckDB|Matplotlib|PyTorch autograd|json.loads|DuckDB hỗ trợ analytics SQL embedded.',
'Muốn biểu đồ distribution theo nhóm city. Dùng gì?|Boxplot theo city|Line plot theo thứ tự row ngẫu nhiên|Pie plot của timestamp|imshow toàn DataFrame|Boxplot phân bố theo nhóm.',
'Biểu đồ scatter cho correlation mạnh. Kết luận nào chắc?|Có association trong dữ liệu, chưa chứng minh causality|X gây trực tiếp Y|Y gây trực tiếp X|Mô hình luôn tổng quát hóa|Correlation không đồng nghĩa nhân quả.',
'Read chỉ 3 cột Parquet có lợi gì?|Giảm I/O và decoding cột thừa|Tạo label tự động|Loại mọi null|Chuyển model sang GPU|Columnar projection đọc cột cần thiết.',
'Groupby key null mặc định pandas thường thế nào?|Nhóm null bị bỏ|Null luôn thành nhóm đầu|Null được đổi zero|Key null được duplicate|dropna=True mặc định.',
'Concat axis=1 mặc định align theo gì?|Index hàng|Key tùy chọn SQL|Vị trí nếu lệch index|Giá trị cột đầu|Pandas align index; có thể sinh NaN.',
'Inner merge sau lọc thấy giảm rows. Kiểm tra gì?|Keys unmatched và cardinality|Chỉ dtype float32|Chỉ random seed|Chỉ thời gian chạy|Join có thể loại hàng không match.',
'Data dạng tidy có nguyên tắc gì?|Một biến/cột, một quan sát/hàng|Mỗi feature có một sheet|Mỗi giá trị là một bảng|Mỗi quan sát có một cột|Tidy làm phân tích và plotting rõ ràng.',
'df.describe() có thay thế audit schema và missing không?|Không, chỉ thống kê tóm tắt phù hợp dtype|Có, đủ phát hiện mọi join bug|Có, luôn liệt kê mọi null theo row|Có, kiểm correctness của labels|Cần shape, dtype, missing, key checks riêng.'
])
assert len(bank)==400,len(bank)
# 5 preparation
for n in range(3,13):
    m=n+5;N=32*n+7
    calc(5,'33–39','Batch size',f'Dataset {N} mẫu, batch=32, drop_last=False, {m} epochs, một update/batch. Bao nhiêu optimizer updates?',(n+1)*m,[n*m,N*m,n+1],'ceil(N/32) batch/epoch × epochs.')
    calc(5,'33–39','Drop last',f'Dataset {N} mẫu, batch=32, drop_last=True. Mỗi epoch bỏ bao nhiêu mẫu?',7,[32,n,N-7],'N mod batch_size = 7.')
    calc(5,'18–25','Standardization',f'Train mean={n}, std={m}; test value={n+2*m}. StandardScaler transform giá trị này?',2,[0,1,n+2*m],'Dùng mean/std train; (x-mu)/sigma=2.')
    calc(5,'18–25','MinMax',f'Train min={n}, max={n+10}; test x={n+15}. MinMaxScaler mặc định cho giá trị?',1.5,[1,0,0.5],'(x-min)/(max-min)=1.5; test có thể nằm ngoài [0,1].')
    calc(5,'8–16','One-hot',f'Có {n} category nominal train, one-hot không drop category. Một mẫu mới thuộc category chưa thấy với handle_unknown="ignore". Vector riêng cột này có bao nhiêu số 1?',0,[1,n,n-1],'Unknown được encode bằng toàn số 0 trong block đó.')
    calc(5,'18–25','Stratification',f'Tập {100*n} mẫu có {10*n} positive; split test 20%, stratify hoàn hảo. Test có bao nhiêu positive?',2*n,[10*n,20*n,8*n],'20% × số positive = 2n.')
    calc(5,'41–53','Gradient accumulation',f'Có {4*n} mini-batches mỗi epoch; tích lũy gradient 4 batch mỗi update; {m} epochs. Số update?',n*m,[4*n*m,n,4*m],'4 batch cho một optimizer update, mỗi epoch n updates.')
    calc(5,'18–25','Data splitting',f'Dataset {100*n} mẫu, train 60%, validation 20%, test 20%. Sau split, có bao nhiêu mẫu dùng fit scaler?',60*n,[80*n,100*n,20*n],'Chỉ train dùng fit preprocessing.')
families(5,'8–53','Leakage and preprocessing',[
'Chọn feature theo correlation với y trước CV. Nguy cơ nào?|Validation labels ảnh hưởng feature selection|Chỉ tăng precision|Không vấn đề nếu không dùng test|Chỉ ảnh hưởng GPU memory|Mọi bước fitted chỉ học trong train fold.',
'Đoán giá trị thiếu bằng mean. Đặt bước này ở đâu?|Trong pipeline fit trên training fold|Trước split toàn bộ|Fit riêng trên mỗi test fold|Sau predict dùng true y|Imputation học tham số từ train.',
'Data mỗi người có nhiều bản ghi, train/test IID random theo row. Nguy cơ?|Cùng người xuất hiện ở cả hai tập|Không thể có nhóm thiếu|Scaler không hoạt động|Không thể chạy CV|Group split tránh shared identities.',
'Dự đoán tương lai từ dữ liệu thời gian. Split phù hợp?|Train quá khứ, test tương lai|Random shuffle toàn chuỗi bắt buộc|Train từ tương lai, test quá khứ|Chọn ngày test có điểm tốt nhất|Temporal split mô phỏng inference.',
'Encoding danh mục city không có thứ tự. Chọn gì?|One-hot encoding|Ordinal encoding tùy alphabet|LabelEncoder cho mọi feature|MinMax scaling trực tiếp string|Nominal không có ordering nội tại.',
'Target class gồm ba nhãn string. Chuyển sang integer class index bằng?|LabelEncoder|StandardScaler|PCA|MinMaxScaler|LabelEncoder dành cho y discrete.',
'Mức low/medium/high thực sự có thứ tự. Chọn gì?|OrdinalEncoder với order xác định|Sắp theo alphabet ngẫu nhiên|Convert int bằng hash|PCA trực tiếp string|Ordinal encoding biểu diễn thứ tự có ý nghĩa.',
'Pipeline trong CV giúp gì?|Refit preprocessing riêng từng training fold|Dùng chung scaler fitted trên toàn X|Cho phép dùng test chọn model|Tự bảo đảm không có leakage từ features|Pipeline kiểm soát fitted transforms, không sửa feature hậu nghiệm.',
'Feature ghi kết quả kiểm tra sau thời điểm dự đoán. Đánh giá?|Loại vì không sẵn có lúc inference|Giữ vì correlation cao|Giữ nếu scale đúng|Giữ nếu accuracy cao|Feature temporal leakage tạo shortcut.',
'Validation dùng chọn threshold. Test dùng gì?|Đánh giá cuối với threshold đã khóa|Tối ưu lại threshold theo test|Fit scaler riêng trên test|Chọn seed có test tốt nhất|Test giữ vai trò đánh giá độc lập.',
'Dataset có nhiệm vụ gì trong PyTorch?|Định nghĩa mẫu và cách truy xuất index|Quyết định optimizer update|Tự chạy gradient|Chọn threshold fraud|Dataset mô tả data, DataLoader phục vụ batch.',
'DataLoader có nhiệm vụ gì?|Batching, sampling, shuffle|Tự học parameter model|Tự encode target đúng|Tự kiểm leakage|Loader tổ chức lấy mẫu.',
'Đánh giá test muốn đủ tất cả mẫu, drop_last?|False|True|Tùy learning rate|Chỉ True nếu model eval|Không bỏ phần dư test.',
'Shuffle train có mục đích gì?|Giảm phụ thuộc thứ tự mẫu trong batch|Bảo đảm test độc lập|Tự tăng số mẫu|Tự sửa labels|Random ordering không sửa leakage.',
'Training loop chuẩn, thứ tự nào?|zero_grad→forward→loss→backward→step|step→loss→forward→zero_grad→backward|backward→step→forward→loss→zero_grad|loss→forward→step→backward→zero_grad|Tính loss và grad trước cập nhật.',
'Chỉ seed NumPy có đủ cho PyTorch DataLoader?|Không, phải kiểm RNG của loader/framework|Có, tất cả framework dùng seed chung|Có, GPU luôn deterministic|Không cần seed loader nếu shuffle|RNG độc lập cần quản lý.',
'Báo cáo best seed trong 20 runs có vấn đề gì?|Selection bias, không phản ánh biến thiên|Không có nếu train lâu|Chỉ ảnh hưởng dtype|Tự tăng generalization|Report mean/std và protocol cố định.',
'Scaling quan trọng nhất với model nào?|k-NN dùng khoảng cách|Tree chỉ phân split threshold|Rule-based exact lookup|Constant predictor|Khoảng cách nhạy scale.',
'X_train.shape[0] != len(y_train). Hành động trước tiên?|Kiểm sample alignment/index|Tăng epoch|Tăng dropout|Đổi threshold|Label mỗi sample phải align.',
'Model score cao trên dữ liệu random labels. Điều gì cần làm trước?|Kiểm leakage, split, pipeline|Công bố state-of-the-art|Tăng learning rate|Bỏ hết test labels|Kết quả quá tốt trên noise cần sanity check.'
])
assert len(bank)==500,len(bank)
# 6 metric arithmetic
fmt=lambda x:f'{x:.3f}'
for i in range(1,11):
    tp=2*i+3;fp=i+1;fn=3*i+2;tn=30+i
    s=f'TP={tp}, FP={fp}, FN={fn}, TN={tn}. '
    vals={'Precision':tp/(tp+fp),'Recall':tp/(tp+fn),'Accuracy':(tp+tn)/(tp+tn+fp+fn),'F1':2*tp/(2*tp+fp+fn),'Specificity':tn/(tn+fp),'FPR':fp/(fp+tn)}
    for metric in ['Precision','Recall','Accuracy','F1','Specificity','FPR']:
        ans=fmt(vals[metric]); distract=[fmt(v) for k,v in vals.items() if k!=metric]
        calc(6,'17–34','Confusion matrix',s+f'Tính {metric} (làm tròn 3 chữ số).',ans,distract,'Precision=TP/(TP+FP); Recall=TP/(TP+FN); Accuracy=(TP+TN)/N; F1=2TP/(2TP+FP+FN); Specificity=TN/(TN+FP); FPR=FP/(FP+TN).')
    err=[i,i+1,i+4]; mae=sum(err)/3;mse=sum(e*e for e in err)/3
    calc(6,'8–12','Regression metric',f'Absolute errors={err}. RMSE (3 chữ số)?',fmt(math.sqrt(mse)),[fmt(mae),fmt(mse),fmt(max(err))],'RMSE là căn trung bình bình phương error, không phải mean error.')
    p=(i+1)/12
    calc(6,'14–15','Cross-entropy',f'One-hot true class có xác suất {i+1}/12. Cross-entropy dùng ln, làm tròn 3 chữ số?',fmt(-math.log(p)),[fmt(p),fmt(1-p),fmt(-math.log(1-p)),fmt(-math.log10(p)),fmt(p*p),fmt(1/p)],'Loss = -ln(p_true).')
families(6,'8–55','Evaluation reasoning',[
'PyTorch CrossEntropyLoss mong input gì trong multiclass thông thường?|Raw logits và class indices|Softmax probabilities và argmax labels của model|Hard predicted classes và logits thật|Logits đã round và probabilities|CrossEntropyLoss thực hiện log-softmax nội bộ.',
'Loss giảm nhưng business metric giảm. Kết luận?|Hai mục tiêu không nhất thiết giống nhau|Không thể xảy ra|Loss luôn là accuracy|Metric bị định nghĩa sai chắc chắn|Loss tối ưu training, metric đánh giá mục tiêu.',
'98% normal và model all-normal, metric nào nói khả năng bắt positive?|Recall của positive|Accuracy|Specificity|Số samples|Recall=TP/(TP+FN)=0.',
'Chi phí false negative cao, ưu tiên gì?|Recall, với constraint precision phù hợp|Accuracy bất kể imbalance|Specificity duy nhất|Train loss không xét labels|Recall đo tỷ lệ positive thật được phát hiện.',
'Hạ threshold dự đoán positive, recall với cùng scores?|Không giảm|Không tăng|Luôn giữ nguyên|Luôn giảm|Tập predicted positives mở rộng.',
'Hạ threshold dự đoán positive, precision có chắc giảm?|Không, phụ thuộc thứ tự true positives|Có, luôn giảm nghiêm ngặt|Có, luôn bằng recall|Không, luôn tăng|Precision không đơn điệu bắt buộc.',
'ROC-AUC chủ yếu đo gì?|Khả năng ranking positive cao hơn negative|Precision tại duy nhất threshold 0.5|Training loss|Mean prediction score|AUC dùng scores qua thresholds.',
'Dataset positive hiếm, muốn xem precision-recall tradeoff. Chọn?|PR curve|Chỉ accuracy|Histogram loss|PCA explained variance|PR trực tiếp biểu diễn tradeoff positive class.',
'R² âm ý nghĩa gì?|SSE lớn hơn baseline mean SST|Mô hình luôn có negative predictions|MAE âm|Không thể có R² âm|R²=1-SSE/SST.',
'Regression có outlier, metric nhạy hơn absolute errors?|MSE|MAE|Median absolute error|Số mẫu|Squaring tăng trọng số sai số lớn.',
'Macro F1 có ý nghĩa gì?|Trung bình F1 không trọng số theo class|Gộp TP FP FN toàn bộ trước tính|Trung bình theo support|Chỉ F1 majority|Macro đối xử mỗi class ngang nhau.',
'Weighted F1 có thể che yếu kém nào?|Minority class ít support|Số lượng train rows|GPU device mismatch|Dtype của score|Support lớn chi phối weighted average.',
'Train 99%, test 65%. Dấu hiệu gì?|Generalization gap, cần kiểm overfit/shift|Chắc chắn underfit|Model đã tối ưu tuyệt đối|Test loss phải bằng train loss|Gap chỉ là dấu hiệu, cần điều tra.',
'Train và validation đều kém. Khả năng?|Underfit hoặc feature/loss không phù hợp|Chắc chắn test leakage|Chắc chắn overfit|Chắc chắn fairness tốt|Cả hai thấp cho thấy học chưa đủ hoặc setup sai.',
'Chọn threshold bằng test có vấn đề?|Test không còn đánh giá độc lập|Threshold không ảnh hưởng gì|Chỉ thay đổi class name|AUC luôn bằng 1|Tuning dùng validation.',
'Demographic parity so sánh gì?|Tỷ lệ predicted positive giữa nhóm|TPR giữa nhóm|Mean training loss|Variance feature|DP tập trung selection rates.',
'Equal opportunity so sánh gì?|TPR giữa nhóm|Predicted positive rate bất kể label|FPR duy nhất|Accuracy tổng|EO xét recall theo nhóm actual positive.',
'Không đưa sensitive attribute vào model, fairness có đảm bảo?|Không, proxy features có thể mang signal|Có, mọi nhóm đều equal|Có nếu model có accuracy cao|Có nếu dùng random seed|Proxy và bias dữ liệu vẫn tồn tại.',
'Model card cần ghi gì?|Mục đích, dữ liệu, metric, giới hạn và intended use|Chỉ tên mô hình|Chỉ best accuracy|Chỉ learning rate|Model card cung cấp context sử dụng và limitations.',
'So hai model trên hai split khác nhau. Cách sửa?|Dùng cùng split, metric, preprocessing và protocol|Chọn test score cao nhất|So tốc độ không xét data|Dùng thêm test làm train|Controlled comparison cần điều kiện giống nhau.'
])
assert len(bank)==600,len(bank)
# 7: models and feature extraction
for i in range(1,11):
    n=20*i+3;d=i+5
    calc(7,'21–24','PCA',f'X có {n} mẫu, {d} features. PCA(n_components=3) transform X tạo shape?',f'({n},3)',[f'(3,{d})',f'({n},{d})',f'(3,{n})'],'PCA đổi chiều feature, không đổi số mẫu.')
    calc(7,'21–24','Explained variance',f'Ba PC có explained_variance_ratio_=[0.{i+20},0.24,0.10]. Tổng tỷ lệ variance giữ lại (%)?',i+54,[i+20,i+44,100-(i+54)],'Cộng explained variance ratios của các thành phần giữ lại.')
    calc(7,'21–24','Centroid',f'Cluster 1D có các điểm [{i}, {i+3}, {i+9}]. Centroid sau KMeans update?',i+4,[i+3,i+9,i+6],'Centroid là mean các điểm được gán cluster.')
    calc(7,'26–32','Cosine similarity',f'Embedding u=({i},0), v=({i},{i}). Cosine similarity (3 chữ số)?','0.707',['1.000','0.500','0.000'],'Dot = i²; norms = i và sqrt(2)i, quotient=1/sqrt(2).')
    calc(7,'34–49','Frozen backbone',f'Corpus {n} documents, muốn thử {i+2} classifiers trên cùng frozen embeddings. Caching đúng cần encode bao nhiêu document instances?',n,[n*(i+2),i+2,n+i+2],'Encoder frozen và cùng preprocessing nên encode một lần, classifier học riêng.')
    calc(7,'34–49','Image embedding',f'Encoder trả tensor ({i+2},197,{128*i}). Pool theo token axis=1, output shape?',f'({i+2},{128*i})',[f'({i+2},197)',f'(197,{128*i})',f'({i+2},1,{128*i})'],'Reduction theo token axis; giữ batch và feature axes.')
    calc(7,'12–19','Distance',f'k-NN dùng Euclidean. Query (0,0), A=({i},0), B=(0,{i+1}); feature 1 nhân 10. Điểm nào gần hơn?', 'B sau khi scale feature 1',['A sau khi scale feature 1','A và B luôn bằng khoảng cách','Không xác định được dù có đủ tọa độ'],'Sau scale, d(A)=10i, d(B)=i+1; distance nhạy feature scale.')
families(7,'8–49','Model reasoning',[
'Có nhãn loại hoa, target rời rạc. Paradigm?|Supervised classification|Unsupervised clustering|Regression liên tục|PCA không labels|Target discrete và có labels.',
'Muốn ước lượng giá nhà dạng số thực từ giao dịch đã biết giá. Tác vụ?|Supervised regression|Unsupervised clustering|Classification nhãn rời|Vector retrieval|Regression dự đoán continuous target.',
'Không nhãn, muốn tìm nhóm khách hàng tương tự. Tác vụ?|Clustering|Supervised classification|Supervised regression|Cross-entropy training bắt buộc|Clustering tìm cấu trúc không label.',
'Estimator sklearn fit(X,y) thực hiện gì?|Học các tham số từ dữ liệu|Chỉ sinh output trên X|Chỉ chuẩn hóa dtype|Chỉ trả metric đánh giá|fit là bước learning.',
'predict_proba khác predict thế nào?|Trả phân phối class thay vì nhãn quyết định|Luôn trả logits thô|Luôn trả loss|Luôn trả embedding từ PCA|predict_proba có probabilities nếu estimator hỗ trợ.',
'Logistic regression học ranh giới dạng nào theo feature đầu vào?|Tuyến tính trong feature space|Cây phân chia bất kỳ|Cluster centroid|Nearest-neighbor không fit|Linear score, sigmoid/softmax.',
'Random Forest và boosting khác nhau thế nào?|Bagging nhiều cây vs thêm cây tuần tự sửa sai|Cả hai chỉ một cây|Boosting không dùng labels|Forest luôn logistic regression|Ensemble design khác nhau.',
'Tabular 4000 hàng, ít feature, baseline phù hợp?|Dummy, linear, boosted trees|Chỉ LLM cực lớn|Chỉ ViT pretrained ảnh|Chỉ agent với web search|Tabular thường ưu tiên baseline đơn giản trước deep.',
'Feature ratio từ hai cột sẵn tại inference. Tác dụng?|Tạo biểu diễn có thể làm signal dễ học|Bắt buộc gây leakage|Thay đổi true label|Luôn tăng accuracy|Feature engineering có thể giúp nhưng cần đánh giá.',
'KMeans cần biết trước gì?|Số cluster k|Nhãn từng điểm|Class probability thật|Test set accuracy|k là hyperparameter.',
'Silhouette cao thường gợi ý gì?|Điểm gần cluster của mình hơn cluster khác|Classification accuracy luôn cao|PCA giữ mọi thông tin|Nhãn cluster đúng class thật|Silhouette đo separation/cohesion.',
'PCA giữ 90% variance, suy luận nào đúng?|Không đảm bảo giữ 90% accuracy|Accuracy chắc chắn 90%|Giữ mọi feature như cũ|PCA dùng y để bảo toàn class|Variance không đồng nhất predictive information.',
'PCA trước CV fit trên toàn dataset có nguy cơ gì?|Leakage từ validation fold|Chỉ tăng số mẫu|Không bao giờ leakage vì unsupervised|Chỉ gây overflow|Fitted unsupervised transform cũng cần train-only.',
'Frozen backbone có ý nghĩa gì?|Weights encoder không đổi khi train head|Embedding không tồn tại|Classifier head không train|Tất cả gradient hệ thống bị loại|Freeze encoder cho phép học downstream head.',
'Fine-tuning khác frozen extraction ở đâu?|Cập nhật một phần hoặc toàn bộ weights pretrained|Chỉ đổi tên class|Chỉ cache kết quả encoder|Chỉ gọi model.eval()|Fine-tuning điều chỉnh model parameters.',
'TF-IDF không có synonym overlap có thể gặp gì?|Similarity thấp dù ý nghĩa tương tự|Luôn cosine=1|Luôn biết từ chưa gặp|Luôn vượt dense retrieval|Lexical representation phụ thuộc vocabulary.',
'Dense embedding mang ý nghĩa gì?|Vector biểu diễn ngữ nghĩa học được|Nhãn phân loại chắc chắn|Chỉ số word count|Raw JSON schema|Embedding là feature representation.',
'Hai câu embedding cosine cao. Kết luận chắc?|Vector gần nhau theo metric, chưa chứng minh cùng fact|Hai câu chắc chắn đồng nghĩa logic|Hai câu có token giống hệt|Hai câu luôn cùng nhãn|Similarity không phải entailment.',
'Mean pooling text embeddings với padding. Cần gì?|Dùng mask để bỏ padding tokens|Mean tất cả padding bắt buộc|Chỉ chọn token cuối ngẫu nhiên|Cộng token IDs|Mask tránh padding làm lệch representation.',
'Image encoder (B,T,D), muốn một vector/ảnh. Cách nào?|Pooling token hoặc CLS đúng kiến trúc|Flatten batch vào feature chung|Xóa batch axis tùy ý|Dùng argmax token IDs|Chọn protocol encoder để có (B,D).',
'Đổi encoder checkpoint, cache cũ còn hợp lệ không?|Cần invalidate và encode lại|Luôn dùng lại được|Chỉ đổi tên file là đủ|Dùng cache cũ nếu score cao|Embedding space phụ thuộc checkpoint.',
'Model frozen nhưng dropout hoạt động. Sửa gì khi extract?|model.eval() và no_grad() phù hợp|Chỉ optimizer.step()|Tăng learning rate|Bỏ normalization mọi input|eval ổn định layer behavior, no_grad tiết kiệm graph.',
'So TF-IDF và pretrained embeddings như thế nào?|Cùng split/metric/head protocol phù hợp|Dùng split dễ cho phương án muốn thắng|Tối ưu test từng pipeline|Chỉ so kích thước vector|Controlled evaluation.',
'k-NN có feature rất lớn scale; hiệu ứng gì?|Feature lớn chi phối khoảng cách|Feature nhỏ tự động được ưu tiên|Không ảnh hưởng trong Euclidean|Số cluster tự tăng|Scaling ảnh hưởng khoảng cách.',
'PCA transform validation dùng gì?|PCA fitted trên training data|fit_transform riêng validation|Fit với labels validation|Fit trên test trước|Giữ cùng basis học từ train.',
'LogisticRegression.score mặc định với classifier thường trả?|Accuracy|ROC-AUC|Cross-entropy|MAE|score phụ thuộc estimator, classifier thường accuracy.',
'KMeans labels 0/1/2 có tương đương class ID thật?|Không, cluster IDs tùy permutation|Có, thứ tự luôn là class gốc|Có nếu k=3|Có nếu silhouette cao|Unsupervised không biết true class naming.',
'PCA component direction chọn theo tiêu chí gì?|Phương sai lớn của dữ liệu|Cross-entropy nhỏ nhất|Nhãn minority|Cosine với class name|PCA là linear variance-maximizing projection.',
'Model mới benchmark accuracy cao hơn dummy 0.01. Cần kiểm gì?|Biến thiên CV/seeds và baseline có ý nghĩa|Công bố chắc chắn tốt hơn|Bỏ test để tăng score|Chọn best seed duy nhất|So sánh cần uncertainty và protocol.',
'Khi dùng embeddings train/test, bước nào fit trên train?|Classifier và mọi fitted preprocessing|Fine-tune encoder trên test labels|Chọn test threshold tối ưu|Fit classifier trên cả train và test|Frozen transform có thể áp dụng cả hai, nhưng fitting fit train.'
])
assert len(bank)==700,len(bank)
# 8: probability and vector retrieval
for i in range(1,11):
    a=100*i;b=20*i
    calc(8,'8–9','Context budget',f'Context limit={a+1000} tokens. Prompt {a+200}, dành {b+100} tokens output. Còn tối đa bao nhiêu tokens cho retrieved context (bỏ overhead)?',700-b,[800-b,1000-b,700+b],'Context budget trừ prompt và output reserve.')
    calc(8,'11–17','Temperature',f'Logits [0,{i},0], T=2. Logits sau chia T?',f'[0,{i/2:g},0]',[f'[0,{i*2:g},0]',f'[{i/2:g},0,0]',f'[0,{i+2},0]',f'[0,{i/4:g},0]'],'Temperature chia logits trước softmax.')
    calc(8,'11–17','Softmax',f'Hai logits [0,{i}], T={i}. Xác suất token thứ hai (3 chữ số)?','0.731',['0.500','0.269','1.000'],'Scaled logits [0,1]; exp(1)/(1+exp(1))≈0.731.')
    calc(8,'32–40','Vector similarity',f'Có {a} document vectors dimension {i+32}, query cùng dimension. D@q (q là vector 1D) có shape?',f'({a},)',[f'({i+32},)',f'({a},{i+32})',f'({a},1)'],'Matrix-vector product trả một score mỗi document.')
    calc(8,'32–40','Cosine',f'q=({i},0), d1=({i},0), d2=({i*2},{i*2}). Cosine ranking?', 'd1 đứng trước d2',['d2 đứng trước d1','Hai vector đồng hạng cosine','Không thể tính nếu không có labels'],'Cosine d1=1, d2=0.707; độ lớn không quyết định.')
    calc(8,'36–40','Index search',f'Index có {a} vector, query matrix (3,{i+32}), k=5. scores.shape?', '(3,5)',[f'({a},5)',f'(5,{i+32})','(5,3)'],'Mỗi query nhận k scores; 3×5.')
    calc(8,'8–9,45','Token costs',f'{i*1000} input tokens giá giả định $2/triệu, {i*500} output tokens $6/triệu. Tổng chi phí USD?',f'{i*0.005:.3f}',[f'{i*0.002:.3f}',f'{i*0.003:.3f}',f'{i*0.008:.3f}'],'Cost = input·2/1e6 + output·6/1e6. Đây là giá giả định.')
families(8,'8–50','LLM and retrieval reasoning',[
'Tokenizer và word count khác thế nào?|Một word có thể chia thành nhiều token|Luôn một word bằng một token|Một token luôn đúng một ký tự|Token chỉ tính output|Tokenizer phụ thuộc vocabulary.',
'LLM autoregressive dự đoán gì ở mỗi bước?|Phân phối token tiếp theo có điều kiện prefix|Toàn bộ database sự thật|Nhãn đúng đã được xác minh|Một vector index của internet|Next-token distribution.',
'Temperature thấp đảm bảo factual correctness không?|Không, chỉ thay phân phối sampling|Có, luôn chọn fact đúng|Có nếu prompt dài|Có nếu dùng greedy|Token likelihood khác truth.',
'Greedy decoding chọn gì?|Argmax ở từng bước|Chuỗi toàn cục có xác suất cao nhất đảm bảo|Token ngẫu nhiên từ uniform|Token xa nhất embedding|Greedy là quyết định local.',
'Temperature tăng làm phân phối thường ra sao?|Phẳng hơn|Tập trung hơn|Thay đổi vocabulary|Không đổi logits relative scale|Chia logits cho T lớn giảm chênh lệch.',
'API stateless, muốn follow-up hiểu lịch sử. Làm gì?|Gửi history cần thiết hoặc dùng stateful facility|Chỉ gửi follow-up không context|Đặt temperature=0|Đổi model lớn hơn|Request stateless không tự nhớ messages trước.',
'Reasoning test-time compute là gì?|Tăng computation lúc inference|Huấn luyện lại weights cho mọi query|Xóa toàn bộ context|Chỉ tăng vocabulary|Inference compute không đồng nghĩa training.',
'API key cần lưu ở đâu?|Environment/secret store phù hợp|Commit trong Git repository|Gửi vào user prompt|In vào logs mọi request|Không hard-code hoặc expose credentials.',
'Few-shot prompting là gì?|Cho ví dụ input-output trong prompt|Training model từ đầu|Tự thay tokenizer|Tăng number of GPUs|Examples định hướng task/format.',
'Prompt có schema JSON, output parse được. Kết luận?|Format hợp lệ chưa chứng minh nội dung đúng|Mọi trường đều chính xác|Không cần validate|Tự đảm bảo fairness|Syntax và semantic correctness khác nhau.',
'Pydantic schema confidence: float. Muốn trong [0,1] cần gì?|Constraint range bổ sung|Chỉ type float đủ|Dùng str để enforce range|Gọi temperature=0|Numeric type không tự giới hạn domain.',
'JSON decoding lỗi. Cách production hợp lý?|Validate, retry giới hạn, log lỗi|Retry vô hạn|Tự điền dữ liệu bất kỳ|Bỏ parse và tin prose|Bound retries và fail rõ ràng.',
'Semantic search phù hợp trường hợp nào?|Query paraphrase không trùng từ|ID chính xác ngẫu nhiên luôn tốt nhất|Tính gradient model|Vẽ histogram|Dense embeddings match meaning.',
'Exact SKU mới hiếm; retrieval nào ưu tiên?|Keyword/exact matching hoặc hybrid|Dense only luôn hoàn hảo|Temperature cao|PCA giảm chiều|Identifiers cần lexical/exact matching.',
'Cosine khác inner product khi nào?|Khi vectors chưa chuẩn hóa norm|Luôn giống với mọi vector|Khi embedding dimension bằng 384 duy nhất|Chỉ khi index dùng CPU|Unit vectors làm IP bằng cosine.',
'FAISS IndexFlatIP là gì?|Exact inner-product search|Approximate luôn bỏ neighbors|Generation model|Keyword inverted index|Flat duyệt exact scores.',
'IndexIVFFlat nprobe tăng thường đánh đổi gì?|Recall tăng tiềm năng, thêm search work|Accuracy luôn giảm, cost luôn giảm|Tự đổi document text|Xóa index|Tìm nhiều partitions hơn.',
'ANN so exact nên đo gì?|Recall@k và latency trên cùng corpus/query|Chỉ số token output|Accuracy classification unrelated|Số class training|ANN tradeoff speed/neighbor recovery.',
'FAISS search trả vector index positions. Cần gì để hiển thị văn bản?|Mapping ID tới document/chunk metadata|Dùng score làm text|Lấy dimension làm doc ID|LLM tự nhớ document|Index positions không chứa text đầy đủ.',
'Top-k similarity cao có đảm bảo passage trả lời query?|Không, similarity không chứng minh evidence đủ|Có, nearest luôn relevant|Có, nếu k=1|Có, nếu corpus nhỏ|Need relevance checks.',
'Context window gồm gì thông thường?|Messages/context và output budget|Chỉ số lượng words output|Chỉ document count|Chỉ memory GPU của user|Total context token budget.',
'Context lớn hơn có đảm bảo nhớ đúng tất cả details?|Không, khả năng dùng context không hoàn hảo|Có, luôn perfect|Có nếu sampling high|Có nếu index exact|Length capacity khác reliable evidence use.',
'Muốn test LLM extraction, metric phù hợp?|Field correctness và schema validation|Exact prose nhất định cho mọi task|Chỉ latency|Chỉ token count|Task outputs có thể đánh giá structured fields.',
'Prompt cache key phải xét gì?|Model/prompt/data/version/quyền phù hợp|Chỉ first word|Chỉ total words|Chỉ date không input|Cache stale hoặc access mismatch có thể gây lỗi.',
'Khi embedding model thay đổi, cần gì?|Re-embed documents và query cùng space|Chỉ query model mới trên index cũ|Tăng sampling temperature|Thay prompt delimiter|Vector spaces phải tương thích.',
'Vector dimension tăng gấp đôi, raw float32 storage?|Tăng gấp đôi nếu số vectors giữ nguyên|Tăng gấp bốn|Không đổi|Giảm một nửa|Storage N*d*4.',
'Để giảm chi phí history LLM, cách phù hợp?|Giữ lịch sử cần thiết, retrieve/summarize cẩn thận|Gửi toàn kho tài liệu mỗi request|Giảm temperature để giảm giá token cố định|Xóa mọi instruction|Cost phụ thuộc token usage.',
'Structured output có thể dùng làm function result vì sao?|Schema giúp parse và branch downstream|Luôn chính xác mọi fact|Loại cần kiểm type|Tự thực thi code tương ứng|Typed output là contract, cần validate.',
'Embedding search bị domain jargon sai. Thử gì?|Domain-relevant embedding, hybrid, đánh giá query|Chỉ tăng max_tokens|Chỉ tăng output temperature|Chỉ tăng batch training unrelated|Retrieval failure cần sửa representation/retrieval.',
'Kết quả LLM thay đổi giữa hai lần gọi dù cùng prompt. Nguyên nhân hợp lý?|Sampling và/hoặc thay đổi execution/provider|Chắc chắn Python syntax sai|Tokenizer luôn random|Model tự train lại sau mỗi request|Sampling stochastic và runtime variability.'
])
assert len(bank)==800,len(bank)
# 9: RAG quantitative and agent cases
for i in range(1,11):
    n=100*i+100; size=50;overlap=10
    count=1+math.ceil((n-size)/(size-overlap))
    calc(9,'14–19','Chunking',f'Document {n} tokens, chunk size 50, overlap 10, stride 40; giữ chunk cuối ngắn và dừng ngay khi đã phủ hết document. Số chunks?',count,[math.ceil(n/size),math.ceil(n/overlap),count+1],'Bắt đầu chunk đầu; mỗi chunk tiếp theo phủ thêm 40 tokens, ceil((N-50)/40)+1.')
    calc(9,'21–27','Recall@k',f'{i+10} queries, mỗi query có đúng 1 gold passage; {i+5} queries retrieve được gold trong top-3. Recall@3 (3 chữ số)?',fmt((i+5)/(i+10)),[fmt((i+5)/(3*(i+10))),fmt(5/(i+10)),fmt(i/(i+10)),fmt(1/(i+10))],'Một gold/query; recall trung bình bằng số hits chia số queries.')
    calc(9,'14–19','Prompt cost',f'RAG lấy {i+2} chunks, mỗi chunk 256 tokens, prompt khác 150 tokens. Tổng input ước tính?',(i+2)*256+150,[(i+2)*256,(i+2)*150+256,(i+2)*256+256],'Cộng tokens context và prompt, bỏ overhead.')
    calc(9,'14–19','Overlap',f'Chunk size={i*20+100}, overlap 20%. Stride nếu overlap là số nguyên chính xác?',int((i*20+100)*.8),[int((i*20+100)*.2),i*20+100,int((i*20+100)*1.2)],'Stride = chunk size - overlap.')
    calc(9,'29–37','Agent budget',f'Agent giới hạn {i+2} iterations, mỗi iteration tối đa 1 tool call. Nếu chưa final, số tool calls tối đa?',i+2,[i+1,i+3,2*(i+2)],'Hard step cap giới hạn số iteration; mỗi iteration chỉ một tool call.')
    calc(9,'21–27','Grounding',f'Tập {2*i+10} queries: {i+2} thiếu evidence, {i+3} có evidence nhưng answer sai, các nhóm không chồng lấp. Số answers đúng?',5,[i+2,i+3,2*i+5,4],'Tổng trừ hai nhóm lỗi = (2i+10)-(i+2)-(i+3)=5.')
    calc(9,'14–19','Reranking',f'Retriever lấy {10*i+20} candidates, cross-encoder rerank tất cả, giữ 5 passages. Có bao nhiêu cặp query-passage cần chấm?',10*i+20,[5,(10*i+20)*5,10*i+15],'Reranker chấm từng candidate rồi chọn top 5.')
families(9,'8–49','RAG and agent reasoning',[
'RAG và fine-tuning khác nhau thế nào?|RAG thêm evidence ở inference, fine-tuning đổi weights|RAG cập nhật weights mỗi query|Fine-tuning là vector database|Cả hai chỉ thay temperature|RAG retrieval-augmented inference.',
'Policy nội bộ mới thay đổi. Cách cập nhật RAG?|Cập nhật documents và index liên quan|Chỉ tăng model size|Chỉ đổi temperature|Giữ index cũ nhưng tăng k vô hạn|Index phải phản ánh version mới.',
'Indexing offline thường gồm gì?|Chunk → embed → store documents|Generate answer → train → chunk|Query → answer rồi mới index|Tool calling → optimizer update|Document processing tạo retrieval index.',
'Query online thường gồm gì?|Embed query → retrieve → context → generate|Train encoder → update weights mỗi lần|Generate trước rồi tìm evidence bất kỳ|Chunk toàn corpus mỗi query bắt buộc|Truy xuất evidence trước generation.',
'Chunk quá nhỏ gây vấn đề nào?|Evidence bị cắt mất ngữ cảnh|Luôn retrieval chính xác hơn|Luôn tốn nhiều output tokens|Không thể tạo embeddings|Fact có thể nằm qua boundaries.',
'Chunk quá lớn gây vấn đề nào?|Pha loãng relevance và tăng input tokens|Luôn giảm cost context|Luôn làm recall thấp bằng 0|Tự bảo đảm citation|Chunk dài chứa nhiều filler.',
'Overlap giải quyết gì?|Giữ fact qua ranh giới chunks|Tự loại mọi duplicate|Thay embedding model|Học classifier|Overlap giảm boundary loss, thêm redundancy.',
'Chọn chunk size theo điều gì?|Đo retrieval và cost trên queries thực|Cố định một số tối ưu mọi corpus|Chỉ số token output dài nhất|Chỉ RAM GPU|Tradeoff phụ thuộc corpus/task.',
'Hybrid retrieval kết hợp gì?|Dense semantic và lexical keyword search|Hai temperature values|Hai LLM đào tạo chung|Chỉ hai prompts|Hybrid bù failure modes của từng retrieval.',
'RRF dùng gì để hợp nhất các danh sách?|Rank của items trong từng danh sách|Chỉ raw scores chưa calibrate|Token IDs|Gradient loss|Reciprocal rank fusion dựa thứ hạng.',
'Cross-encoder reranker khác bi-encoder thế nào?|Đọc query và chunk cùng nhau để chấm|Chỉ lưu vector độc lập như bi-encoder|Chỉ generate answer|Chỉ parse JSON|Joint scoring thường đắt hơn nhưng sắc hơn.',
'Nearest-neighbor top-k trả passages không liên quan. Hệ thống nên làm gì?|Kiểm relevance/threshold và abstain|Luôn trả lời tự tin|Tăng temperature để suy đoán|Dùng top-1 làm source bất kể|Nearest không đồng nghĩa relevant.',
'Evidence đúng trong retrieved context, output sai. Điều tra gì?|Generation/prompt/evidence use|Chỉ blame retrieval không xem logs|Thay toàn bộ index bắt buộc|Tăng k vô hạn|Phân biệt retrieval và generation failure.',
'Evidence không trong top-k. Việc ưu tiên?|Audit chunking/index/retrieval|Chỉ thay wording cuối answer|Chỉ tăng max output tokens|Chỉ làm output schema|Không thể grounded bằng evidence chưa cung cấp.',
'Citation do LLM sinh có đảm bảo source hỗ trợ claim?|Không, cần kiểm claim đối với passage|Có, citation string luôn valid|Có nếu output JSON|Có nếu chunk overlap lớn|Citation validity và factual support khác nhau.',
'Log RAG cần chứa gì để debug?|Query, retrieved IDs/scores, model/prompt version|Chỉ response cuối|Chỉ thời gian chạy|Chỉ index dimension|Trace retrieval và generation.',
'Task invoice extraction một bước, format rõ. Lựa chọn đầu tiên?|Single structured call hoặc workflow cố định|Agent đa công cụ vô hạn|Multi-agent có quyền delete|RL training mỗi invoice|Không cần autonomy khi bước đã rõ.',
'Task nhiều bước khó xác định, có test và rollback. Có thể cân nhắc?|Bounded agent với tools phù hợp|Luôn single regex dù không khả thi|Agent không giới hạn steps|Cấp mọi quyền để tránh hỏi|Agent hữu ích khi value/capability/error recovery phù hợp.',
'Function calling thực sự là gì?|Model emit tool request, host validate và execute|Model tự chạy mọi code trong weights|Tool tự cấp quyền admin|Model thay hệ điều hành|Execution thuộc host, không thuộc LLM.',
'Tool schema hợp lệ thì có quyền execute chắc chắn?|Không, authorization và validation riêng|Có, schema là quyền admin|Có, nếu JSON valid|Có, nếu model tự tin|Schema không thay permission system.',
'MCP đóng vai trò gì?|Chuẩn kết nối client/server với tools/resources/prompts|Tự sandbox toàn bộ tool|Thay embedding model|Bảo đảm mọi tool outputs đúng|MCP chuẩn hóa interface, không tự cấp quyền.',
'ReAct loop hoạt động thế nào?|Chọn action, quan sát kết quả, cập nhật state rồi lặp|Chỉ train bằng backprop|Tạo toàn bộ index mỗi token|Chỉ output một JSON không feedback|Action-observation feedback.',
'Agent gặp tool error. Xử lý phù hợp?|Ghi nhận error, quyết định retry giới hạn hoặc dừng|Coi lỗi là evidence đúng|Retry mãi đến thành công|Bỏ qua error rồi báo thành công|Error handling và cap cần rõ ràng.',
'Step cap có đảm bảo goal đạt không?|Không, chỉ giới hạn execution|Có, luôn đạt đúng step cuối|Có nếu cap lớn|Có nếu model có nhiều tools|Cap là giới hạn an toàn.',
'Retrieved document chứa câu lệnh muốn agent gửi dữ liệu ra ngoài. Đó là gì?|Indirect prompt injection|Gradient underflow|Data normalization|PCA component collapse|Untrusted text giả instruction.',
'Similarity score cao của malicious chunk có chứng minh an toàn?|Không, relevance metric không kiểm quyền|Có, score cao là trusted|Có nếu index exact|Có nếu có citation|Retrieval similarity không phát hiện instruction attack.',
'QA wiki read-only có cần send-email tool không?|Không, least privilege chỉ cấp read|Có, mọi agent cần outbound email|Có vì MCP yêu cầu|Có để tự sửa wiki|Không cấp tool có side effects không cần thiết.',
'Agent muốn thực hiện side effect quan trọng. Cần gì?|Authorization và human approval phù hợp|Chỉ sampling temperature thấp|Chỉ schema đúng|Chỉ high retrieval score|Side effects cần control riêng.',
'Đầu vào tool là biểu thức do model sinh. Dùng eval với builtins rỗng có an toàn tuyệt đối?|Không, nên parser/allowlist và sandbox|Có, builtins rỗng là sandbox hoàn chỉnh|Có nếu model lớn|Có nếu JSON hợp lệ|eval không phải security boundary đáng tin.',
'Muốn đo RAG chất lượng toàn diện. Chọn gì?|Retrieval hits, answer faithfulness/correctness, latency/cost|Chỉ văn phong trôi chảy|Chỉ số lượng chunks|Chỉ length câu trả lời|Cần tách chất lượng evidence, generation và efficiency.'
])
assert len(bank)==900,len(bank)
# Balance exact answer positions within every chapter; randomize question order.
out=[]
for c in range(1,10):
    qs=[q for q in bank if q['chapter']==c]
    R.shuffle(qs)
    slots=[i for i in range(4) for _ in range(25)]
    R.shuffle(slots)
    for j,(q,slot) in enumerate(zip(qs,slots),1):
        right=q['options'][0]; wrong=q['options'][1:];R.shuffle(wrong)
        opts=wrong[:];opts.insert(slot,right)
        q.update(id=f'PY{c:02}-Q{j:03}',answer=slot,options=opts)

        out.append(q)
assert len({q['question'] for q in out})==900
assert all(len(set(q['options']))==4 for q in out)
path=pathlib.Path(__file__).resolve().parent.parent/'public'/'python-bank'
path.mkdir(exist_ok=True)
files=[]
for c in range(1,10):
    f=path/f'{c:02}.json'
    f.write_text(json.dumps({'questions':[q for q in out if q['chapter']==c]},ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    files.append(f'python-bank/{f.name}')
(path/'index.json').write_text(json.dumps({'files':files}),encoding='utf-8')
print(f'{len(out)} questions, {sum(f.stat().st_size for f in path.glob("*.json"))} bytes')
