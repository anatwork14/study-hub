/* Study notes derived from CO3135 Session 01–09; examples are original explanatory examples. */
(function(root){const guide=[
  {
    "id": 1,
    "title": "Programming with Python",
    "pages": 78,
    "summary": "Bản chất Python: tên liên kết với đối tượng, không phải ô nhớ chứa giá trị. Thời điểm binding, chia sẻ bộ nhớ, vòng đời đối tượng và tính lười quyết định hành vi.",
    "sections": [
      {
        "slides": "7–15",
        "title": "Object model, identity, equality, mutation",
        "paragraphs": [
          "Python tạo đối tượng có type, identity và value; phép gán chỉ gắn tên với đối tượng. List/dict/set mutable; str/int/tuple immutable (nhưng tuple có thể chứa list mutable). is kiểm tra cùng đối tượng; == so sánh giá trị. Dùng is None, không dùng is để so số hoặc chuỗi. Shallow copy tạo container ngoài mới, vẫn chia sẻ phần tử lồng nhau; deepcopy sao chép đồ thị đối tượng theo cơ chế của nó.",
          "Ví dụ: a=[[1],[2]]; b=a.copy(); b[0].append(9) → a=[[1,9],[2]]. Nhưng b[0]=[8] chỉ thay tham chiếu trong b. f\"{21.456:.1f}\" là '21.5'. [] và 0 falsy, \"0\" truthy; 1 < x < 5 tương đương hai điều kiện với x đánh giá một lần.",
          "Bẫy: b=a không copy; a+=[...] trên list thường mutate nhưng với tuple/int tạo giá trị mới. == không đảm bảo is. Khi gặp object lồng nhau, vẽ mũi tên tham chiếu."
        ]
      },
      {
        "slides": "17–22",
        "title": "Functions, arguments, default",
        "paragraphs": [
          "Hàm không có return giá trị trả None; truyền đối số thực chất bind tên tham số tới object được truyền. *args thu các positional arguments dư thành tuple; **kwargs thu keyword arguments dư thành dict; tham số sau *args là keyword-only. Default expression được tính khi def chạy, không phải lúc gọi hàm.",
          "Ví dụ: def f(x, acc=[]): acc.append(x); return acc. a=f(1); b=f(2) → a và b đều là [1,2]. Sửa bằng acc=None, trong hàm tạo list mới nếu acc is None.",
          "Bẫy: acc = acc or [] thay thế cả list rỗng hợp lệ của caller; None sentinel chính xác hơn. Phân biệt mutation đối số với gán local mới."
        ]
      },
      {
        "slides": "24–30",
        "title": "OOP, dunder, MRO, dataclass",
        "paragraphs": [
          "Class mô tả dữ liệu và hành vi; self là instance được truyền tự động khi gọi bound method. __init__ khởi tạo, __repr__ biểu diễn, __eq__ định nghĩa so sánh, __len__ hỗ trợ len. MRO C3 xác định thứ tự tìm method; super() đi tới lớp tiếp theo trong MRO, không cố định là cha trực tiếp. Dataclass sinh __init__, __repr__, __eq__ theo fields; dùng default_factory cho mutable default.",
          "Ví dụ: A; B(A); C(A); D(B,C) → D.__mro__ là D,B,C,A,object (trường hợp đơn giản). Nếu B định nghĩa who, D().who() tìm B trước C. super() trong B có thể gọi C nếu B đang được dùng trong D.",
          "Bẫy: class attribute mutable dùng chung các instance nếu chưa tạo instance attribute; dataclass không tự động immutable, cần frozen=True nếu muốn hạn chế gán."
        ]
      },
      {
        "slides": "32–40",
        "title": "Comprehensions, higher-order functions, closures",
        "paragraphs": [
          "Comprehension biến đổi/lọc iterable; nested for theo thứ tự vòng lặp bên trái ra ngoài. enumerate tạo index, zip ghép tới iterable ngắn nhất mặc định, sorted trả list mới và key quyết định thứ tự; sort thay list tại chỗ. map/filter lazy; lambda là biểu thức hàm; Counter đếm, defaultdict tạo mặc định, itertools cung cấp tổ hợp/chuỗi iterator. Decorator nhận function và trả function khác; closure giữ binding nên giá trị được đọc lúc gọi.",
          "Ví dụ: [lambda: i for i in range(3)] gọi sau vòng lặp → [2,2,2]; [lambda i=i: i for i in range(3)] → [0,1,2]. sorted([(2,'b'),(1,'a')], key=lambda x:x[0]) → [(1,'a'),(2,'b')].",
          "Bẫy: map/filter không phải list; list.sort() trả None; closure late binding khác mutable default nhưng đều liên quan thời điểm binding."
        ]
      },
      {
        "slides": "43–47",
        "title": "Iterators, generators, streaming",
        "paragraphs": [
          "Iterable có thể cung cấp iterator qua iter(); iterator trả phần tử qua next() và StopIteration khi hết, generator là iterator tạo bởi yield hoặc generator expression. Generator lưu trạng thái thực thi và chỉ tính giá trị khi cần. Streaming giới hạn dữ liệu nằm trong RAM, nhưng không đảm bảo nhanh hơn mọi trường hợp.",
          "Ví dụ: g=(i*i for i in range(3)); list(g) → [0,1,4]; list(g) tiếp theo → []. Dùng generator function hoặc tạo generator mới nếu cần vòng lặp thứ hai.",
          "Bẫy: generator dùng một lần; len(g) không hợp lệ thông thường; list comprehension eager khác generator expression. Với dữ liệu lớn, tránh list toàn bộ trước khi sum."
        ]
      },
      {
        "slides": "49–56",
        "title": "Exceptions, context managers, files, JSON",
        "paragraphs": [
          "try/except bắt lỗi có chủ đích; else chạy khi try không ném lỗi; finally dọn dẹp. raise lan truyền hoặc tạo exception; subclass Exception cho lỗi miền nghiệp vụ. with quản lý vòng đời tài nguyên, đóng file kể cả khi lỗi. CSV là dạng bảng text; JSON serialize cấu trúc; dumps/loads cho chuỗi, dump/load cho file; pathlib ghép đường dẫn portable.",
          "Ví dụ: with open(path) as f: dùng csv.DictReader(f), chuyển float, xử lý ValueError từng dòng, lọc giá trị không hợp lệ; file tự đóng. JSON object không có Python tuple type riêng, serialize tuple thành array.",
          "Bẫy: except Exception quá rộng có thể che lỗi; không bỏ qua dòng thiếu dữ liệu mà không ghi nhận; giữ ranh giới chuyển dtype tại nơi đọc."
        ]
      },
      {
        "slides": "58–60",
        "title": "Performance, GIL, vectorization",
        "paragraphs": [
          "Đo bằng timeit trước tối ưu. CPython build có GIL thông thường giới hạn Python bytecode chạy song song bằng threads; threads vẫn hữu ích với I/O, native kernels có thể nhả GIL, multiprocessing có overhead trao đổi dữ liệu. Vectorization chuyển vòng lặp sang kernel tối ưu thay vì Python object-by-object.",
          "Ví dụ: np.asarray(data)**2 + 2*np.asarray(data)+1 có công thức như loop, thường nhanh hơn ở mảng lớn; đo cả chi phí convert khi so sánh.",
          "Bẫy: threads không mặc định làm CPU-bound nhanh hơn; vectorization không phải luôn ít RAM; benchmark micro không đảm bảo speedup của pipeline."
        ]
      },
      {
        "slides": "62–78",
        "title": "AI coding agents, reproducibility, Git, testing",
        "paragraphs": [
          "Phân biệt completion, chat và agent thực hiện nhiều bước. Quy trình spec→plan→implement→verify→commit, kiểm chứng cả tính đúng phương pháp chứ không chỉ code chạy. Git theo dõi thay đổi; venv cô lập dependency; seed kiểm soát RNG; type hints chỉ hợp đồng, không tự ép type; assert/pytest kiểm tra invariants, edge cases. Tuân thủ quy định môn học về hỗ trợ AI, xác minh và khai báo.",
          "Ví dụ: viết test cho cleaner với dòng rỗng, giá trị không parse được, outlier, output shape; không chấp nhận một pipeline có accuracy đẹp nhưng dùng test data để fit scaler.",
          "Bẫy: package hallucination, sai API, leakage, lộ bí mật, test chỉ kiểm tra syntax. Seed không tự đảm bảo mọi hệ thống deterministic."
        ]
      }
    ]
  },
  {
    "id": 2,
    "title": "Multi-dimensional Data",
    "pages": 66,
    "summary": "Tensor là buffer số cùng dtype với metadata shape, stride và axis. Đọc shape trước mọi phép toán; axis được reduce là axis biến mất.",
    "sections": [
      {
        "slides": "8–16",
        "title": "Rank, shape, dtype, creation",
        "paragraphs": [
          "ndim là số trục, shape là kích thước từng trục, size tích shape. Scalar rank 0 shape (), vector (n,), matrix (m,n). zeros/ones, arange (step, stop exclusive), linspace (số điểm, mặc định có endpoint); default_rng tạo RNG riêng. Một array đồng nhất dtype; promotion và precision ảnh hưởng memory, overflow, numerical error.",
          "Ví dụ: float32 tensor (64,3,224,224) chiếm 64*3*224*224*4 bytes ≈36.75 MiB. np.arange(6).reshape(2,3) có size 6. int array / 2 thường trả float; // là floor division, không truncate về 0 với số âm.",
          "Bẫy: (3,) không phải (3,1); int8 overflow; float32 không phải luôn đủ chính xác; dtype mặc định phụ thuộc cách tạo array."
        ]
      },
      {
        "slides": "18–22",
        "title": "Buffer, stride, reshape, transpose",
        "paragraphs": [
          "Shape/stride quyết định cách index ánh xạ tới buffer. reshape giữ số phần tử; trả view nếu layout cho phép, nếu không có thể copy. Transpose hoán vị các axes, thường view với stride khác. Contiguous là layout phù hợp trật tự lưu trữ. Kiểm chứng bằng np.shares_memory; copy/ascontiguousarray khi cần layout hoặc độc lập.",
          "Ví dụ: a=np.arange(6); b=a.reshape(2,3); b[1,0]=99 → a[3]=99. a.reshape(4,2) không chạy. m.T.shape đổi (3,4) thành (4,3), không có nghĩa dữ liệu được sao chép.",
          "Bẫy: reshape không luôn view; .T không luôn hoán vị đúng các axes của tensor rank>2; dùng transpose(1,2,0) rõ ràng."
        ]
      },
      {
        "slides": "24–29",
        "title": "Indexing, slicing and masking",
        "paragraphs": [
          "Integer indexing loại axis; slicing giữ axis, basic slicing thường view. Fancy integer indexing hoặc boolean indexing trả bản sao khi lấy giá trị; phép gán a[mask]=v cập nhật a qua __setitem__. Mask trên hàng chọn hàng; mask cùng shape có thể flatten các phần tử thỏa. & | ~ là elementwise logic; ngoặc từng điều kiện.",
          "Ví dụ: a=np.arange(12).reshape(3,4); a[1].shape=(4,), a[1:2].shape=(1,4), a[[0,2]].shape=(2,4). a[1:3][0,0]=100 thay a; b=a[[1,2]]; b[0,0]=100 không thay a.",
          "Bẫy: and/or không dùng cho nhiều phần tử ndarray; khác Python list slicing thường copy container."
        ]
      },
      {
        "slides": "31–36",
        "title": "Reductions, keepdims",
        "paragraphs": [
          "sum/mean/max theo axis thu gọn trục đó. Với X=(N,D), mean(axis=0) là D feature means, mean(axis=1) là N sample means. Tensor image NCHW, channel mean reduce (0,2,3), còn C. keepdims=True giữ kích thước 1 ở trục đã reduce để broadcast trở lại.",
          "Ví dụ: [[1,2,3],[4,5,6]] sum(axis=0)=[5,7,9]; sum(axis=1)=[6,15]. X.mean(axis=1,keepdims=True) có shape (N,1).",
          "Bẫy: tưởng axis=0 là mỗi hàng; thực ra trục hàng biến mất. axis=None thu gọn toàn bộ; tuple axes reduce đồng thời."
        ]
      },
      {
        "slides": "38–43",
        "title": "Broadcasting, vectorized standardization",
        "paragraphs": [
          "So shape từ bên phải, mỗi cặp phải bằng nhau hoặc có một bên bằng 1; axis thiếu ở bên trái coi là 1. Result shape nhận kích thước phù hợp của từng cặp. Broadcast không cần thực sự lặp input trong bộ nhớ, nhưng output vẫn có kích thước riêng. Standardize từng feature bằng (X-mu)/sigma.",
          "Ví dụ: (3,4)+(3,) lỗi vì 4 vs 3; (3,4)+(3,1) được (3,4); (2,1,4)+(3,4) được (2,3,4). X[:,None] thêm axis, không biến đổi giá trị.",
          "Bẫy: broadcasting chạy được không nghĩa đúng ngữ nghĩa, nhất là square matrix. Khi sigma=0 phải có xử lý. Trong ML, fit mu/sigma chỉ trên train (Session 5)."
        ]
      },
      {
        "slides": "45–47",
        "title": "Matrix product, concatenate, stack, argmax",
        "paragraphs": [
          "* nhân từng phần tử theo broadcast; @ nhân ma trận, trục trong phải khớp; với rank cao, xử lý batch dimensions theo quy tắc. concatenate ghép trên axis có sẵn, stack thêm axis mới. argmax trả vị trí có giá trị cực đại, không phải giá trị.",
          "Ví dụ: (2,3)@(3,4)→(2,4). concatenate hai (2,3) theo axis=0→(4,3); stack theo axis=0→(2,2,3). scores=[[.1,.7,.2],[.8,.1,.1]]; argmax(axis=1)=[1,0].",
          "Bẫy: argmax toàn mảng trả flat index; unravel_index chuyển index về tọa độ. Matrix multiplication không commutative."
        ]
      },
      {
        "slides": "49–66",
        "title": "Visualization, images, debugging",
        "paragraphs": [
          "Figure là toàn canvas; Axes là một plot. Dùng fig,ax=plt.subplots(); line cho trend, scatter cho quan hệ, histogram cho distribution, imshow cho matrix/image. HWC thường dùng để hiển thị, CHW dùng trong nhiều pipeline PyTorch. BGR/RGB có shape giống nhau nhưng nghĩa khác. Assert shape, dtype, kiểm NaN, seed riêng.",
          "Ví dụ: tensor (3,64,64) đổi thành (64,64,3) với transpose(1,2,0). Với batch (N,C,H,W), chọn ảnh trước khi imshow. np.isnan(X).any() tìm NaN.",
          "Bẫy: đúng shape chưa chắc đúng channel order; plt.plot global dễ vẽ nhầm axes. Histogram không đo tương quan giữa hai biến."
        ]
      }
    ]
  },
  {
    "id": 3,
    "title": "Tensor Libraries and Columnar Data",
    "pages": 62,
    "summary": "Bên cạnh shape/dtype, tensor học sâu còn có device và graph; luồng dữ liệu tốt hạn chế copy, chuyển device, conversion và đọc cột không cần thiết.",
    "sections": [
      {
        "slides": "8–14",
        "title": "NumPy, PyTorch, TensorFlow",
        "paragraphs": [
          "NumPy: ndarray CPU, không autograd tích hợp; PyTorch tensor thêm device và gradient tracking; TensorFlow tensor và GradientTape. Nhiều toán tử tương tự nhưng không trộn libraries tùy tiện; chọn framework rõ tại boundary.",
          "Ví dụ: torch.arange(6).reshape(2,3) có cùng shape logic NumPy. Đổi NumPy sang tensor trước khi chạy nn.Module.",
          "Bẫy: tensor không mặc định GPU; NumPy và PyTorch có API tương tự không đảm bảo dtype hoặc memory semantics giống nhau."
        ]
      },
      {
        "slides": "16–21",
        "title": "Chia sẻ bộ nhớ: from_numpy, as_tensor, tensor",
        "paragraphs": [
          "torch.from_numpy(a) chia sẻ buffer CPU của ndarray phù hợp; torch.as_tensor chia sẻ nếu có thể, copy khi conversion cần; torch.tensor(a) tạo bản sao. t.numpy() chia sẻ memory nếu tensor CPU phù hợp, không grad. clone() tách storage; detach() tách graph nhưng không nhất thiết storage.",
          "Ví dụ: a=np.array([1.,2.]); t=torch.from_numpy(a); t[0]=9 → a[0]=9. u=torch.tensor(a); u[0]=8 → a[0] vẫn 9.",
          "Bẫy: detach không phải clone; t.to(device) trả tensor, phải gán lại khi chuyển. Không coi zero-copy là luôn an toàn."
        ]
      },
      {
        "slides": "23–28",
        "title": "Dtype, device, transfer",
        "paragraphs": [
          "dtype từ NumPy có thể là float64 trong khi layer float32. Model và input cần device phù hợp. GPU transfer tốn bandwidth và thường cấp buffer khác; đặt dtype/device tại boundary, tránh chuyển lặp.",
          "Ví dụ: X=torch.from_numpy(arr).float().to(device); model=model.to(device). Logging tensor GPU có grad: t.detach().cpu().numpy(); loss.item() lấy scalar Python.",
          "Bẫy: .float() và .to() không mặc định in-place. Input float64 và layer float32 có thể báo lỗi; có GPU không có nghĩa model đã nằm trên GPU."
        ]
      },
      {
        "slides": "30–37",
        "title": "Autograd and training",
        "paragraphs": [
          "requires_grad=True ghi graph cho operations có hỗ trợ đạo hàm; backward áp dụng chain rule và cộng gradient vào leaf .grad. Gradient là độ nhạy loss theo tham số, không phải bước update. Optimizer dựa vào gradient để cập nhật. .detach cắt graph; no_grad ngừng recording trong scope; model.eval đổi behavior của dropout/batchnorm.",
          "Ví dụ: x=2 cần grad; y=x**2; y.backward()→grad=4. Tạo y mới và backward lần nữa không zero_grad→8. Mỗi batch: zero_grad, forward, loss, backward, step.",
          "Bẫy: eval() không tắt grad; no_grad không chuyển model sang eval; gọi backward hai lần trên cùng graph mặc định có thể lỗi vì graph đã giải phóng."
        ]
      },
      {
        "slides": "39–41",
        "title": "TensorFlow ở mức đọc hiểu",
        "paragraphs": [
          "TensorFlow dùng tf.constant/tf.Variable; gradient tape ghi operations trong scope và tape.gradient(loss, variable) lấy gradient. Biến trainable khác hằng tensor; dtype/device là vấn đề chung.",
          "Ví dụ: x=tf.Variable(2.0); with tf.GradientTape() as tape: y=x*x; tape.gradient(y,x) → 4.",
          "Bẫy: không thay mọi API PyTorch bằng tên tương tự; TensorFlow và PyTorch có conventions khác."
        ]
      },
      {
        "slides": "43–49",
        "title": "Columnar data, Arrow, Parquet",
        "paragraphs": [
          "Bảng có cột tên, dtype khác nhau và null; tensor số thường đồng nhất dtype. Columnar layout gom values cùng cột, thuận lợi projection, compression và vectorized scan. Arrow là biểu diễn bộ nhớ trao đổi; Parquet là định dạng lưu disk theo cột. Không phải mọi chuyển đổi Arrow đều zero-copy, nhất là string/null/layout khác.",
          "Ví dụ: phân tích avg(temp) chỉ cần cột temp; CSV phải parse text, Parquet có thể chỉ đọc cột ấy, giữ type metadata.",
          "Bẫy: Arrow không đồng nghĩa Parquet, zero-copy phụ thuộc điều kiện; file Parquet vẫn cần decode khi đọc."
        ]
      },
      {
        "slides": "50–62",
        "title": "Pushdown and end-to-end pipeline",
        "paragraphs": [
          "Lazy scan tạo plan; projection pushdown bỏ cột thừa, predicate pushdown tận dụng thống kê row groups khi có thể. collect thực thi. Chuỗi Parquet→cột cần→NumPy→float32 contiguous→tensor CPU→device. Tối ưu ở từng boundary, đo thay vì áp dụng tuyệt đối.",
          "Ví dụ: pl.scan_parquet(path).select([\"id\",\"temp\"]).filter(pl.col(\"temp\")>30).collect() cho phép optimizer giảm công việc. pandas.read_parquet(columns=[...]) đọc narrow.",
          "Bẫy: đọc toàn file rồi filter tốn I/O; không phải mọi predicate đều skip được row groups; .contiguous() có thể cấp bản sao."
        ]
      }
    ]
  },
  {
    "id": 4,
    "title": "Tabular Data",
    "pages": 58,
    "summary": "Table mang ý nghĩa của index và schema, không chỉ giá trị. Các lỗi nguy hiểm nhất vẫn trả DataFrame hợp lệ nhưng đã làm mất hàng, nhân hàng hoặc gán sai.",
    "sections": [
      {
        "slides": "8–17",
        "title": "Series, DataFrame, index, selection",
        "paragraphs": [
          "Series giữ một chiều giá trị và index; DataFrame tổ chức cột có tên và chung index. Kiểm shape, head, info, dtypes, describe, missing trước khi xử lý. df[\"x\"] trả Series, df[[\"x\"]] trả DataFrame; loc theo label, iloc theo position. loc slice bao gồm label cuối nếu phù hợp, iloc stop exclusive. Pandas align theo label khi làm phép toán.",
          "Ví dụ: df có index [10,20,30], df.loc[20] lấy hàng thứ hai, df.iloc[1] cũng vậy; df.loc[1] lỗi. df.loc[mask,\"x\"]=0 sửa frame; sub=df[mask]; sub[\"x\"]=0 không phải cách sửa frame gốc.",
          "Bẫy: chained assignment không đáng tin giữa các version/copy-on-write; warning vắng mặt không có nghĩa sửa thành công. Shape (n,) khác (n,1)."
        ]
      },
      {
        "slides": "19–20",
        "title": "Vectorized expressions, missing values",
        "paragraphs": [
          "Tạo cột bằng biểu thức vectorized, tránh loop từng hàng khi có phép toán cột. Null là thông tin về dữ liệu, không mặc định là 0. isna/notna để nhận diện, dropna loại hàng/cột theo điều kiện, fillna điền giá trị phù hợp. Quantities và category cần xử lý khác nhau.",
          "Ví dụ: df[\"price_per_room\"]=df[\"price\"]/df[\"rooms\"]; kiểm rooms=0. df[\"temp\"].isna().sum() là số thiếu. Dùng median khi muốn ít nhạy outlier, nhưng fit median trên train.",
          "Bẫy: NaN != NaN; df==np.nan không phát hiện missing; dropna thay mẫu phân tích và có thể tạo bias."
        ]
      },
      {
        "slides": "22–26",
        "title": "GroupBy: aggregation vs transform",
        "paragraphs": [
          "Split theo key, apply operation, combine kết quả. agg tạo thống kê một hoặc nhiều cột theo group, thường giảm số hàng; transform trả kết quả align index ban đầu, rất hữu ích khi muốn feature theo nhóm. Group keys có thể nhiều cột, named aggregations đặt tên output.",
          "Ví dụ: df.groupby(\"city\")[\"temp\"].mean() trả mỗi city một mean. df[\"delta\"]=df[\"temp\"]-df.groupby(\"city\")[\"temp\"].transform(\"mean\") cho mỗi hàng lệch so với mean thành phố.",
          "Bẫy: lấy aggregate rồi gán trực tiếp vào frame theo index hàng có thể misalign. GroupBy không mặc định giữ nhóm null."
        ]
      },
      {
        "slides": "28–35",
        "title": "Joins, row cardinality, stacking",
        "paragraphs": [
          "merge kết hợp bằng key, inner chỉ intersection, left giữ mọi key bên trái (có thể nhân rows), right tương tự, outer lấy union. Key trùng hai phía gây many-to-many: m rows * n rows trên key. validate=\"one_to_one\"/\"many_to_one\" và indicator giúp kiểm cardinality/coverage. concat(axis=0) xếp hàng, axis=1 ghép cột theo index; reset_index khi cần.",
          "Ví dụ: trái A,A,B; phải A,A,C. Inner trả 4 hàng A; left trả 5 hàng (4 A + B); outer 6 (thêm C). Không đo chất lượng join chỉ bằng số hàng; kiểm key thiếu và trùng.",
          "Bẫy: left join không đảm bảo số row không tăng. Inner mặc định có thể âm thầm bỏ dữ liệu. concat không phải SQL join theo key."
        ]
      },
      {
        "slides": "37–42",
        "title": "Pandas vs Polars vs DuckDB",
        "paragraphs": [
          "Pandas thuận tiện thao tác bảng in-memory; Polars expression/lazy plan hỗ trợ optimizer và parallelism; DuckDB SQL embedded query dữ liệu kể cả Parquet. Chọn workload, memory, I/O, khả năng express truy vấn; không chọn theo benchmark đơn lẻ.",
          "Ví dụ: pl.scan_parquet(...).filter(...).select(...).collect(); DuckDB SELECT city, avg(temp) FROM read_parquet(...) GROUP BY city.",
          "Bẫy: lazy không có nghĩa không bao giờ đọc; collect kích hoạt execution. Benchmark cần cùng dữ liệu và phép tính."
        ]
      },
      {
        "slides": "44–58",
        "title": "EDA and visualization",
        "paragraphs": [
          "Tidy data: một biến/cột, một quan sát/hàng, một giá trị/ô. Seaborn hỗ trợ hue, distribution và relationships trên DataFrame. Axes-level vẽ lên Axes, figure-level quản lý figure/grid riêng. scatter thấy quan hệ, histogram phân bố, box plot median/quartile/outlier, bar aggregate. Kiểm outlier, imbalance, data quality trước modeling.",
          "Ví dụ: sns.scatterplot(data=df,x=\"humidity\",y=\"temp\",hue=\"city\",ax=ax); xem phân phối từng city trước khi kết luận.",
          "Bẫy: bar plot không phải raw counts mặc định; correlation không chứng minh causation; biểu đồ aggregate có thể che nhóm thiểu số. Assert shape và đọc đúng cột qua mỗi step."
        ]
      }
    ]
  },
  {
    "id": 5,
    "title": "Data Preparation",
    "pages": 53,
    "summary": "Không có mô hình tốt nếu quy trình dữ liệu sai. Tách dữ liệu trước khi mọi bước học thống kê; test phải mô phỏng dữ liệu chưa từng thấy.",
    "sections": [
      {
        "slides": "8–16",
        "title": "Features, labels, missing, encoding",
        "paragraphs": [
          "X là thông tin dùng dự đoán, y là target. Với mỗi feature hỏi: có sẵn lúc inference không? Missing có thể mang signal nhưng không điền tùy tiện. LabelEncoder ánh xạ target class; OneHotEncoder cho nominal, OrdinalEncoder cho category có thứ tự; thiết lập unknown handling cho giá trị mới.",
          "Ví dụ: city={HN,HCM,DN} one-hot để không tạo quan hệ HN<HCM; level={low,medium,high} có thể mã 0,1,2 theo order. OneHotEncoder(handle_unknown=\"ignore\") tạo vector toàn 0 cho unknown ở cột đó.",
          "Bẫy: ordinal code tạo khoảng cách mà model có thể hiểu sai; fit encoder trên toàn bộ dataset làm lộ domain test; target label encoding không đồng nghĩa feature encoding."
        ]
      },
      {
        "slides": "18–25",
        "title": "Split and scaling",
        "paragraphs": [
          "Train học tham số; validation chọn hyperparameter/threshold; test kiểm cuối cùng. stratify giữ tương đối class proportions cho IID classification, group split tránh cùng người xuất hiện nhiều tập, time split bảo toàn thời gian. StandardScaler dùng mean/std train; MinMaxScaler dùng min/max train; transform val/test bằng tham số cũ.",
          "Ví dụ: train [0,2] có mean=1, std=1; test [10] transform thành 9, không fit lại để thành 0. Giá trị test ngoài khoảng [0,1] sau minmax là bình thường.",
          "Bẫy: scale rồi split = leakage; test không dùng chọn best model; stratify không sửa leakage từ group hoặc time. Scaling quan trọng cho distance/regularized model hơn tree."
        ]
      },
      {
        "slides": "27–31",
        "title": "Pipeline and leakage",
        "paragraphs": [
          "Pipeline đóng gói fitted transforms + estimator; CV refit mọi bước trên training fold riêng. ColumnTransformer áp dụng preprocessing khác cho numeric/categorical. Leakage làm mô hình thấy dữ liệu/target không thể biết khi triển khai, kể cả bước feature selection và imputation.",
          "Ví dụ: make_pipeline(StandardScaler(),LogisticRegression()) chạy cross_val_score trực tiếp trên X raw. Nếu chọn top features bằng cả X,y trước CV, kết quả lạc quan dù labels noise.",
          "Bẫy: fitted preprocessing ngoài CV vẫn rò rỉ qua validation fold. Feature hậu nghiệm (kết quả kiểm tra sau thời điểm dự đoán) có thể trực tiếp tiết lộ nhãn."
        ]
      },
      {
        "slides": "33–39",
        "title": "Dataset, DataLoader, batching, training loop",
        "paragraphs": [
          "Dataset định nghĩa length và __getitem__; DataLoader định nghĩa cách lấy batch, shuffle, drop_last, workers. Epoch là một lượt qua dataset theo sampler, batch là nhóm mẫu, optimizer step là lần update (có thể khác batch khi gradient accumulation). Train forward→loss→backward→step, zero_grad trước tích lũy mới.",
          "Ví dụ: N=103,batch_size=32: 4 batch/epoch nếu drop_last=False; 3 nếu True. 5 epochs, một update/batch →20 hoặc 15 updates. X batch shape B×D; y B.",
          "Bẫy: epoch không phải iteration; shuffle train giúp tránh thứ tự bất lợi, eval không cần shuffle; đừng drop_last ở test nếu muốn tính metric đủ mẫu; optimizer.step không tự clear gradient."
        ]
      },
      {
        "slides": "41–53",
        "title": "Reproducibility and pipeline checks",
        "paragraphs": [
          "Seed Python, NumPy, PyTorch, DataLoader generator và splitter; seed worker khi dùng đa tiến trình nếu cần. Không reset seed mỗi batch. Record config, seed, versions, split IDs; deterministic algorithms có thể chậm và không đảm bảo tuyệt đối giữa phần cứng/version. Report nhiều seeds mean/std thay vì chọn best.",
          "Ví dụ: đối chiếu train/test indices không giao nhau; assert X.shape[0]==len(y); kiểm label distribution, NaN, dtype, sample count; kiểm pipeline fitted trên train đúng.",
          "Bẫy: một run may mắn không chứng minh cải tiến; accuracy 0.795 trên noise trong demo là dấu hiệu leakage chứ không là học được signal."
        ]
      }
    ]
  },
  {
    "id": 6,
    "title": "Analyzing Model Results",
    "pages": 55,
    "summary": "Loss điều khiển học; metric trả lời mô hình có đáp ứng mục tiêu nghiệp vụ không. Cần hiểu confusion matrix, threshold, generalization và fairness.",
    "sections": [
      {
        "slides": "8–12",
        "title": "Loss vs metric, regression",
        "paragraphs": [
          "Loss dùng huấn luyện (thường khả vi), metric dùng đánh giá, không nhất thiết giống nhau. MAE trung bình trị tuyệt đối sai số; MSE bình phương; RMSE căn MSE cùng đơn vị target; R²=1-SSE/SST so với baseline mean, có thể âm. MSE/RMSE nhạy outlier hơn MAE. Chọn metric trước khi xem kết quả.",
          "Ví dụ: errors [1,1,4]→MAE=2, MSE=6, RMSE=sqrt(6)≈2.45. Nếu SSE>SST, R²<0.",
          "Bẫy: RMSE khác mean(abs(error)); MSE khác đơn vị target; loss thấp không đảm bảo metric nghiệp vụ tốt."
        ]
      },
      {
        "slides": "14–15",
        "title": "Cross-entropy, logits",
        "paragraphs": [
          "Multiclass softmax đổi logits thành distribution. Cross-entropy cho one-hot true class là -ln(p_true); tự tin sai bị phạt rất lớn. PyTorch CrossEntropyLoss nhận raw logits và class indices thông thường, tính log-softmax nội bộ. Binary BCEWithLogitsLoss dùng logits, gộp sigmoid ổn định.",
          "Ví dụ: p_true=.8 → loss≈.223; p_true=.01→4.605. Logits [2,1,0] argmax class 0, softmax không đổi argmax.",
          "Bẫy: softmax trước CrossEntropyLoss làm loss không đúng mong muốn, không đưa argmax làm input training; nhãn class index thường long."
        ]
      },
      {
        "slides": "17–27",
        "title": "Confusion matrix, accuracy, precision, recall, F1",
        "paragraphs": [
          "Ma trận sklearn theo hàng true, cột predicted: [[TN,FP],[FN,TP]]. Accuracy=(TP+TN)/N; precision=TP/(TP+FP); recall=TP/(TP+FN); specificity=TN/(TN+FP); F1=2PR/(P+R). Chọn positive class rõ ràng. Precision trả lời trong các dự đoán positive có bao nhiêu đúng; recall trong các positive thật bắt được bao nhiêu.",
          "Ví dụ: TP=8 FP=12 FN=2 TN=78 → accuracy=.86, precision=.4, recall=.8, F1≈.533. Nếu 98 normal, 2 fraud và model dự đoán all normal → accuracy=.98 nhưng recall=0.",
          "Bẫy: precision mẫu số predicted positives, recall mẫu số actual positives. Chi phí FN cao ưu tiên recall, FP cao ưu tiên precision; zero denominator cần xử lý rõ."
        ]
      },
      {
        "slides": "30–34",
        "title": "Threshold, ROC and PR",
        "paragraphs": [
          "Score xác suất hoặc độ tin cậy không phải quyết định; y_pred = score>=t. Hạ threshold làm số positive dự đoán tăng, recall không giảm, FP có thể tăng; precision thường giảm nhưng không bắt buộc đơn điệu. ROC vẽ TPR vs FPR, ROC-AUC đo ranking; PR curve trực tiếp cho precision-recall và hữu ích class hiếm. Threshold chọn trên validation.",
          "Ví dụ: score của fraud [.9,.4], normal [.5,.1]; t=.5 → TP=1 FP=1, recall=.5; t=.3 → TP=2 FP=1, recall=1. AUC dùng score, không chỉ hard label.",
          "Bẫy: AUC cao không đảm bảo precision tại threshold triển khai; không dùng test để tối ưu threshold; AP/PR-AUC không luôn cùng định nghĩa tính diện tích."
        ]
      },
      {
        "slides": "35–40",
        "title": "Reports, generalization, honest comparison",
        "paragraphs": [
          "Per-class precision/recall/F1/support; macro cân bằng class, weighted theo support, micro gom counts. Train cao test thấp gợi ý overfit hoặc distribution shift; cả hai thấp gợi ý underfit, feature/loss chưa phù hợp. So sánh same split, same metric, baseline và mean/std CV/seeds.",
          "Ví dụ: model A train .99 test .76, B train .88 test .85 → B tổng quát hóa tốt hơn trên test này. Không khẳng định causal reason chỉ từ gap.",
          "Bẫy: weighted F1 có thể che minority class; test không phải validation; không so kết quả khác splits như cùng benchmark."
        ]
      },
      {
        "slides": "42–55",
        "title": "Responsible AI, privacy and reporting",
        "paragraphs": [
          "Aggregate score có thể che chênh lệch subgroup; xem kết quả theo nhóm, support. Demographic parity so tỷ lệ predicted positive, equal opportunity so TPR giữa các nhóm; phụ thuộc ngữ cảnh và tradeoff, không có một metric chứng minh fairness. Privacy: tối thiểu dữ liệu cá nhân, không log dữ liệu nhạy cảm vô cớ; model card ghi mục đích, dữ liệu, metrics, giới hạn, intended use.",
          "Ví dụ: hai nhóm cùng số mẫu, accuracy .95 và .65 thì tổng .80 che gap 30 điểm %. So cả subgroup confusion matrices, không kết luận chỉ dựa một con số.",
          "Bẫy: không dùng sensitive feature không đảm bảo fairness vì proxy; fairness score không loại bỏ bias; không báo cáo chỉ accuracy mà bỏ dataset/split/threshold/metric."
        ]
      }
    ]
  },
  {
    "id": 7,
    "title": "Machine Learning and Feature Extraction",
    "pages": 49,
    "summary": "Chọn mô hình theo kiểu dữ liệu, dữ liệu nhãn và chi phí. Mô hình tiền huấn luyện có thể làm encoder mạnh, train head nhỏ trên embeddings.",
    "sections": [
      {
        "slides": "8–10",
        "title": "Paradigms and estimator API",
        "paragraphs": [
          "Supervised có labels, classification dự đoán class, regression dự đoán số; unsupervised tìm cấu trúc không labels. sklearn estimator: fit học tham số, predict dự đoán, transform biến đổi, fit_transform học rồi đổi, score metric mặc định tùy estimator, predict_proba trả probabilities nếu hỗ trợ.",
          "Ví dụ: clf.fit(X_train,y_train); p=clf.predict_proba(X_val)[:,1]. PCA.fit(X_train).transform(X_val) khác fit_transform(X_val).",
          "Bẫy: score không luôn accuracy; không fit trên test. Classification và clustering đều phân nhóm nhưng chỉ classification học từ nhãn."
        ]
      },
      {
        "slides": "12–19",
        "title": "Model families, scaling and feature engineering",
        "paragraphs": [
          "Logistic regression học ranh giới tuyến tính theo features; k-NN dựa khoảng cách; trees chia không gian theo thresholds; random forest ensemble bagging giảm variance, boosted trees sửa lỗi dần theo sequence. Với tabular nhỏ/vừa, bắt đầu dummy, linear, tree ensemble; deep learning không mặc định tốt hơn. Feature engineering bổ sung ratio, time, interactions nhưng phải có sẵn khi dự đoán.",
          "Ví dụ: k-NN có feature đo bằng triệu và feature [0,1], khoảng cách bị feature lớn chi phối; scaler giúp cân bằng. Tree split theo thứ tự feature ít nhạy scaling đơn điệu.",
          "Bẫy: logistic is classification dù tên regression; boosted tree thắng trong ví dụ không bảo đảm thắng mọi dataset; dùng cùng CV, pipeline."
        ]
      },
      {
        "slides": "21–24",
        "title": "K-means, silhouette, PCA, modality",
        "paragraphs": [
          "KMeans tối ưu khoảng cách bình phương tới centroid; cần k, nhạy scaling/initialization/outliers, hợp cluster gần compact. Silhouette so khoảng cách trong nhóm và nhóm gần nhất (-1..1). PCA giảm chiều tuyến tính bằng directions variance lớn, cần centering và xem explained_variance_ratio; không dùng nhãn.",
          "Ví dụ: PCA 5 features→2 components shape (N,2); nếu variance ratio [.6,.25] giữ 85% variance, không phải 85% classification accuracy.",
          "Bẫy: cluster ID không phải class label; PCA mất thông tin và có thể bỏ feature phân biệt lớp có variance thấp; k-means không tối ưu hình dạng cluster bất kỳ."
        ]
      },
      {
        "slides": "26–32",
        "title": "Transfer learning, embeddings, TF-IDF",
        "paragraphs": [
          "Backbone pretrained học biểu diễn từ dữ liệu lớn; freeze weights rồi extract embeddings, train classifier nhỏ phù hợp ít labels/compute. TF-IDF biểu diễn theo vocabulary, từ hiếm có trọng số cao, không trực tiếp biết synonym; dense embeddings học semantic geometry, contextual. Cosine sim=dot/(norms); với unit vectors bằng dot; pooling token vectors thành document vector theo model và mask.",
          "Ví dụ: embedding 3 câu shape (3,384); câu 'cat' và 'feline' có thể gần nhau dù vocab khác. CLS/mean pooling phải theo hướng dẫn model; bỏ padding trong mean.",
          "Bẫy: embedding không phải nhãn hay model predict; similarity không đảm bảo factual equivalence; TF-IDF vẫn mạnh cho exact terms."
        ]
      },
      {
        "slides": "34–49",
        "title": "Frozen backbone, image features, caching, fair comparison",
        "paragraphs": [
          "Pipeline: encode train/test với backbone frozen, fit small head chỉ train, predict test. Image encoder có thể trả patch tokens (B,T,D), pool hoặc lấy CLS theo kiến trúc để lấy (B,D). Cache embeddings với id/content version, checkpoint, preprocessing. Frozen không đồng nghĩa bỏ eval/no_grad; fine-tuning thay weights nên cache cũ không còn đúng.",
          "Ví dụ: tensor ảnh embeddings (1,197,192) có 197 tokens, dimension 192; chọn CLS nếu model có CLS hữu ích hoặc pooling có chủ đích. 10k docs, 5 classifier: cache một lần thay vì encode 5 lần.",
          "Bẫy: target leakage qua dataset/pretraining overlaps cần xem xét; so baseline và embeddings với same split, metric. Cache không tự invalidate khi đổi encoder."
        ]
      }
    ]
  },
  {
    "id": 8,
    "title": "Large Language Models and Vector Search",
    "pages": 50,
    "summary": "LLM là mô hình phân phối token tiếp theo, không phải cơ sở dữ liệu sự thật. Muốn biến thành hệ thống reliable cần kiểm soát input/output, chi phí và retrieval.",
    "sections": [
      {
        "slides": "8–9",
        "title": "Tokens, context and cost",
        "paragraphs": [
          "Tokenizer phân text thành token IDs; một word có thể nhiều token, code, tiếng Việt, ký tự đặc biệt có tỷ lệ khác. Context window giới hạn input/history/context và output theo model; cost tính token chứ không chỉ word. Autoregressive generation dự đoán token mới có điều kiện trên prefix.",
          "Ví dụ: 300 words không nhất thiết 300 tokens; cùng ý với ngôn ngữ khác có chi phí khác. Gửi history dài chiếm window và latency.",
          "Bẫy: token ≠ chữ ≠ word; context lớn không bảo đảm nhớ đúng mọi chi tiết."
        ]
      },
      {
        "slides": "11–17",
        "title": "Temperature, sampling, greedy, reasoning",
        "paragraphs": [
          "Với logits z, softmax(z/T) tạo distribution, T>0. T nhỏ tăng tập trung ở token có logit lớn; T cao làm phẳng. Greedy chọn argmax mỗi bước không nhất thiết tạo câu tối ưu; sampling rút theo distribution, seed ảnh hưởng. Reasoning/test-time compute tăng xử lý lúc inference, không retrain.",
          "Ví dụ: logits [2,1,0] với T=.5 biến thành [4,2,0] trước softmax, token đầu chiếm xác suất cao hơn. Extraction: ít variation, schema rõ; brainstorming có thể chọn T cao hơn.",
          "Bẫy: T=0 thường được API xử lý bằng greedy/đường riêng, không chia cho 0; low temperature không đảm bảo factual correctness hay tuyệt đối reproducible trên mọi provider."
        ]
      },
      {
        "slides": "19–25",
        "title": "API, prompt, history and few-shot",
        "paragraphs": [
          "API request thông thường stateless nếu không dùng stateful product; gửi messages cần thiết, system/task/constraints/format rõ. Few-shot đưa example input→desired output. Key đọc từ environment/secret store, không commit; log prompt version, model ID và token counts.",
          "Ví dụ: system định vai trò, user nêu task + input + rubric; classification đưa vài ví dụ biên. Giới hạn history và max output.",
          "Bẫy: model không tự biết cuộc hội thoại trước nếu history không được cung cấp; prompt không phải quyền truy cập; instruction rõ vẫn có thể thất bại."
        ]
      },
      {
        "slides": "27–30",
        "title": "Structured output, validation",
        "paragraphs": [
          "Schema định dạng output máy đọc được, ví dụ Pydantic; schema enforcement tùy SDK, portable fallback yêu cầu JSON rồi parse và validate. Kiểm type, enum, range và business rules; retry có giới hạn, log failures. Format valid khác content đúng.",
          "Ví dụ: object {\"label\":\"POSITIVE\",\"confidence\":0.92}; cần enum POSITIVE/NEGATIVE và float 0..1, không chỉ str/float. Một JSON hợp lệ vẫn có thể gán sai sentiment.",
          "Bẫy: json.loads không validate schema; schema không đảm bảo correctness; không dùng exact match prose làm sole test."
        ]
      },
      {
        "slides": "32–40",
        "title": "Semantic search, similarity, FAISS and hybrid",
        "paragraphs": [
          "Encode query và documents bằng cùng embedding space; L2 normalize nếu muốn cosine bằng inner product. D shape N×d, q d; D@q trả N scores; top-k rank gần nhất. FAISS IndexFlatIP exact inner product, IndexIVFFlat approximate theo partitions, nprobe tradeoff latency/recall. Store vector ID↔text/metadata; Chroma persistence/metadata, pgvector tích hợp SQL.",
          "Ví dụ: D=(1000,384), q=(384,) → scores=(1000,). Với unit vectors, dot .8 gần theo cosine hơn .2. Exact SKU/id dùng keyword/BM25 tốt; paraphrase dùng dense search; hybrid kết hợp.",
          "Bẫy: dot chưa normalize chịu ảnh hưởng magnitude; top-k không có nghĩa relevant, index trả IDs chứ không tự trả document text. ANN nhanh hơn có thể bỏ neighbor thật."
        ]
      },
      {
        "slides": "42–50",
        "title": "From search to RAG, testing and cost",
        "paragraphs": [
          "Retrieve passages liên quan → context → generate answer grounded. Chất lượng retrieval phụ thuộc chunk size, title/metadata, domain encoder, normalization. Kiểm bằng bộ query và expected evidence/fields; test paraphrase và exact ID, log token cost, cap max_tokens, quản lý history và cache theo phiên bản.",
          "Ví dụ: query 'cancel plan' có thể match 'end a subscription' bằng semantic search. Nếu passage không trong context, grounded model không có bằng chứng để trả lời.",
          "Bẫy: model lớn không tự chữa thiếu evidence; cache không phải always safe nếu tài liệu, prompt, permissions đổi; benchmark exact vs ANN phải đo recall và latency."
        ]
      }
    ]
  },
  {
    "id": 9,
    "title": "Retrieval-Augmented Generation and Agents",
    "pages": 49,
    "summary": "RAG bổ sung evidence khi inference; agent thêm quyền chọn công cụ và vòng lặp hành động. Đánh giá cả retrieval, generation, chi phí và hậu quả hành động.",
    "sections": [
      {
        "slides": "8–12",
        "title": "Why RAG, index vs query",
        "paragraphs": [
          "Bare LLM không biết dữ liệu riêng/cập nhật và có thể tạo câu sai thuyết phục. Index offline: docs→chunk→embed→store. Query online: embed query→retrieve top-k→build context→LLM→answer + citations. RAG không cập nhật weights; fine-tuning khác mục đích và không đảm bảo factual retrieval.",
          "Ví dụ: hỏi chính sách hoàn tiền nội bộ; truy xuất đoạn quy định có version/date, đưa vào prompt rồi dẫn nguồn. Nếu chính sách đổi thì cập nhật index.",
          "Bẫy: index once không nghĩa không cần refresh; citation do model viết chưa chắc đúng, kiểm source IDs."
        ]
      },
      {
        "slides": "14–19",
        "title": "Chunking, overlap, hybrid and reranking",
        "paragraphs": [
          "Chunk quá nhỏ mất câu/ngữ cảnh, quá lớn pha loãng signal và tốn prompt. Overlap giữ fact bắc qua boundary nhưng tăng trùng lặp. Slide gợi ý starting point 256–512 tokens, overlap 10–20%, ưu tiên boundary đoạn/câu và đo. Metadata doc_id, section, position phục vụ trace. Hybrid dense + BM25; RRF fuse ranks; cross-encoder rerank candidates dựa joint query-chunk.",
          "Ví dụ: demo 10 words top-3 chỉ 3/6 facts, 25–100 words đạt 6/6; chunk rất lớn cũng có 6/6 nhưng tốn context. Không biến số demo thành universal rule.",
          "Bẫy: retrieval accuracy cao với corpus chia hai chunks có thể tầm thường; tối ưu tính đầy đủ evidence, precision, tokens, latency; nhiều overlap không luôn cải thiện."
        ]
      },
      {
        "slides": "21–27",
        "title": "Grounding, abstention and evaluation",
        "paragraphs": [
          "Prompt giới hạn answer vào context tin cậy đã cung cấp, numbered passages và citations. Nearest-neighbor luôn có kết quả nếu index đủ items; dùng score threshold được calibrate và instruction abstain khi thiếu chứng cứ. Đánh giá retrieval Recall@k (evidence trong top-k), answer correctness/faithfulness, citation support, latency/tokens. Log query, chunk IDs/scores, model, prompt version.",
          "Ví dụ: hỏi policy vắng corpus, dù top-3 trả passages khác, answer đúng phải là không đủ thông tin. Nếu evidence có mặt nhưng answer sai thì xem generation/prompt.",
          "Bẫy: score cao không bảo đảm relevance; không đánh giá RAG chỉ bằng câu trả lời trôi chảy; exact citations không tự chứng minh entailment."
        ]
      },
      {
        "slides": "29–34",
        "title": "Agents vs workflow, function calling and MCP",
        "paragraphs": [
          "Workflow cố định phù hợp tác vụ rõ; agent chọn bước/tool động khi goal đa bước khó định trước, lợi ích bù cost, model đủ năng lực và lỗi có thể phát hiện/rollback. Tool specification gồm name, description, JSON schema; LLM emit request, code validate/authorize/execute rồi trả observation. MCP chuẩn hóa kết nối host-client-server với tools/resources/prompts, không tự cấp quyền.",
          "Ví dụ: extract invoice chỉ cần structured single call; xử lý ticket nhiều bước có thể dùng agent với tools read/test, nhưng các side effects cần approval. Calculator nên là parser hoặc fixed operations, không eval input tùy ý.",
          "Bẫy: function call không nghĩa LLM thực thi code, MCP không phải sandbox; schema hợp lệ không bảo đảm hành động được phép."
        ]
      },
      {
        "slides": "36–37",
        "title": "Reason–act–observe loop",
        "paragraphs": [
          "Agent nhận goal, chọn action/final, thực thi tool đã kiểm tra, thêm kết quả vào history rồi lặp. Step cap, token/cost cap, timeout, error handling và state rõ ràng. ReAct mô tả interleaving giữa reasoning và action/observation.",
          "Ví dụ: cap 4, mỗi iteration kiểm action type; nếu final thì return, nếu tool thì validate và execute; khi hết 4 bước trả stopped/limit. Không tiếp tục vô hạn.",
          "Bẫy: cap không đảm bảo đạt goal; nhiều bước làm tăng history/cost; tool output lỗi phải được xử lý chứ không coi là fact."
        ]
      },
      {
        "slides": "39–49",
        "title": "Safety and prompt injection",
        "paragraphs": [
          "Tài liệu truy hồi và tool outputs là untrusted data, có thể chứa câu lệnh giả. Similarity không phát hiện malicious instruction; phân tách data/instruction, least privilege, allowlist tools, validate args, sandbox, human approval khi có side effects, monitoring và rollback. Read-only design phù hợp QA đơn giản.",
          "Ví dụ: wiki có policy hợp lệ kèm lệnh yêu cầu gửi thông tin ra ngoài; trợ lý chỉ trích policy, không gọi công cụ gửi. Tốt nhất không cấp tool gửi nếu chỉ cần QA.",
          "Bẫy: prompt delimiter chỉ là lớp defense, không thay authorization; không dùng eval chỉ với __builtins__ rỗng như sandbox an toàn; chatbot sai answer và agent thực hiện sai action có mức hậu quả khác nhau."
        ]
      }
    ]
  }
];if(typeof module!=="undefined")module.exports=guide;else root.PY4DSAIGuide=guide})(typeof globalThis!=="undefined"?globalThis:this);
