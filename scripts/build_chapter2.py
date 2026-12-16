"""Import the supplied Chapter II Markdown, using printed page numbers and
lecture slide positions verified against the supplied textbook and PPTX."""
import json,random,re,sys
from pathlib import Path
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

ROOT=Path(__file__).resolve().parents[1]
BANK=ROOT/'public/bank.json'
SOURCE=ROOT/'public/sources.json'
def read_json(p):return json.loads(p.read_text())
def save_json(p,v):p.write_text(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n')
def clean(t):return t.replace('**','').replace('*','').strip()

# Each entry is a study synthesis, not a claim of literal transcription.
# Pages refer to the physical printed pages in the locally supplied PDF.
topics={}
def add(k,title,pages,section,slides,notes,nums):
 topics[k]={'title':title,'pages':pages,'section':section,'slides':slides,'paragraphs':notes.split('\n\n'),'note':'Diễn giải trọng tâm để ôn thi; đối chiếu số trang in và ảnh slide gốc bên dưới.','kind':'summary','nums':nums}
add('vietnam','Thực tiễn Việt Nam: xâm lược và biến đổi xã hội','33–35','I.1.a',[34,36,38],'''Pháp xâm lược Việt Nam từ năm 1858. Qua các hiệp ước đầu hàng của triều Nguyễn, Việt Nam mất nền độc lập và chuyển thành xã hội thuộc địa nửa phong kiến. Chính sách khai thác thuộc địa giữ lại những quan hệ phong kiến, đồng thời làm biến đổi cơ cấu giai cấp và tầng lớp.

Giáo trình xác định mâu thuẫn nông dân – địa chủ phong kiến và mâu thuẫn giữa nhân dân Việt Nam với đế quốc Pháp; mâu thuẫn dân tộc vừa cơ bản vừa chủ yếu. Slide 38 còn liệt kê thêm mâu thuẫn tư sản – vô sản, nên nếu hỏi theo slide về số mâu thuẫn, đọc đúng phạm vi đề. Không đồng nhất cách trình bày của hai nguồn.''',[101,102,165])
add('movements','Phong trào yêu nước và khủng hoảng đường lối','34–36','I.1.a',[35,40],'''Các phong trào theo khuynh hướng phong kiến và dân chủ tư sản đều cho thấy tinh thần yêu nước song không giải quyết được vấn đề đường lối và lực lượng lãnh đạo trong hoàn cảnh mới. Cần phân biệt tính chất khuynh hướng, chủ trương và kết quả của từng phong trào. Sự thất bại đặt ra yêu cầu tìm kiếm một con đường cứu nước mới.''',[103,151])
add('workers','Giai cấp công nhân và phong trào yêu nước','35–36','I.1.a',[42],'''Công nhân Việt Nam hình thành và phát triển trong quá trình khai thác thuộc địa; phong trào đấu tranh chuyển dần từ tự phát sang những hình thức có tổ chức. Đây là điều kiện xã hội thuận lợi để chủ nghĩa Mác – Lênin được truyền bá vào phong trào công nhân và phong trào yêu nước. Phân biệt tiền đề giai cấp với nhân tố chủ quan và nguồn gốc lý luận.''',[134])
add('world','Thực tiễn thế giới: Cách mạng Tháng Mười và Quốc tế Cộng sản','36–38','I.1.b',[47,49],'''Chủ nghĩa tư bản chuyển sang giai đoạn đế quốc, làm sâu sắc mâu thuẫn với các dân tộc thuộc địa. Cách mạng Tháng Mười Nga năm 1917 mở ra thời đại quá độ lên chủ nghĩa xã hội và nêu khả năng giải phóng cho các dân tộc bị áp bức.

Quốc tế Cộng sản ra đời tháng 3/1919, thúc đẩy truyền bá chủ nghĩa Mác – Lênin và gắn kết phong trào cộng sản, công nhân với phong trào giải phóng dân tộc. Hai mốc 1917 và 1919 có vai trò khác nhau; đây thuộc bối cảnh thực tiễn thế giới.''',[104,152,178])
add('patriotism','Chủ nghĩa yêu nước: nền tảng, điểm xuất phát và động lực','38–40','I.2.a',[51,52],'''Chủ nghĩa yêu nước xuyên suốt các truyền thống của dân tộc Việt Nam và là động lực thúc đẩy Hồ Chí Minh tìm đường cứu nước. Chính từ lòng yêu nước, Người đến với Lênin và Quốc tế Cộng sản. Quá trình nghiên cứu lý luận gắn với hoạt động thực tiễn đã phát triển chủ nghĩa yêu nước lên tầm cao mới.

Phân biệt ba vai trò: yêu nước là điểm xuất phát; chủ nghĩa Mác – Lênin là thế giới quan, phương pháp luận và nguồn lý luận quyết định bước phát triển về chất; nhân tố chủ quan là năng lực tiếp thu và sáng tạo của Hồ Chí Minh.''',[105,143])
add('traditions','Các giá trị văn hóa truyền thống dân tộc','39–40','I.2.a',[53],'''Hồ Chí Minh kế thừa và phát triển tinh thần yêu nước gắn với yêu dân, đoàn kết, nhân nghĩa, khoan dung, nhân ái, cần cù, sáng tạo và ý chí vượt khó. Những phẩm chất này được phát triển phù hợp với mục tiêu cách mạng và hoàn cảnh thời đại, biểu hiện trong đạo đức, đại đoàn kết và niềm tin vào nhân dân.''',[153,166])
add('confucian','Nho giáo: tiếp thu và đổi mới tinh thần trọng đạo đức','40–41','I.2.b',[58],'''Hồ Chí Minh kế thừa có chọn lọc những tư tưởng nhân văn, đạo đức và quản lý xã hội bằng nhân, đức; chú trọng tu dưỡng, rèn luyện đạo đức và xây dựng xã hội tốt đẹp. Tinh thần trọng đạo đức được vận dụng vào xây dựng Đảng về đạo đức. Những nội dung phong kiến lạc hậu, bất bình đẳng và coi nhẹ người lao động không được tiếp nhận nguyên xi.''',[106,136,154,177])
add('buddhist','Phật giáo: từ bi, vị tha và bình đẳng','41–42','I.2.b',[59],'''Hồ Chí Minh kế thừa các giá trị từ bi, vị tha, yêu thương con người, khuyến thiện, chống điều ác, bình đẳng và sống hòa đồng với cộng đồng, đất nước. Phân biệt trọng tâm nhân ái của Phật giáo với trọng đạo đức, tu dưỡng của Nho giáo và hòa hợp với thiên nhiên của Lão giáo.''',[107])
add('tao','Lão giáo: gắn bó với thiên nhiên và thoát vòng danh lợi','42–43','I.2.b',[60],'''Các yếu tố được tiếp thu gồm lối sống gắn bó, hòa đồng với thiên nhiên, bảo vệ môi trường, không bị ràng buộc bởi danh lợi. Việc tổ chức Tết trồng cây minh họa sự vận dụng vào thực tiễn. Không hiểu việc hòa hợp tự nhiên là từ bỏ trách nhiệm cải tạo xã hội.''',[108])
add('sun','Tinh hoa phương Đông cận hiện đại: chủ nghĩa Tam dân','43','I.2.b',[62],'''Hồ Chí Minh tìm hiểu các tư tưởng tiến bộ phương Đông, trong đó có chủ nghĩa Tam dân của Tôn Trung Sơn. Ba nội dung dân tộc, dân quyền, dân sinh được phát triển sáng tạo thành mục tiêu độc lập, tự do, hạnh phúc của dân tộc và con người Việt Nam theo con đường cách mạng vô sản. Không đồng nhất hai hệ tư tưởng hoặc coi Tam dân là thế giới quan thay thế chủ nghĩa Mác – Lênin.''',[109,193])
add('west','Tinh hoa phương Tây: dân chủ, quyền con người và quyền dân tộc','43–44','I.2.b',[63],'''Hồ Chí Minh nghiên cứu các tư tưởng nhân văn, dân chủ và pháp quyền của các nhà Khai sáng, kinh nghiệm cách mạng Anh, Mỹ, Pháp. Người kế thừa quyền sống, tự do, mưu cầu hạnh phúc từ Tuyên ngôn Độc lập Mỹ và quyền tự do, bình đẳng từ Tuyên ngôn Nhân quyền và Dân quyền Pháp. Giáo trình dẫn mốc 1791 cho bản tuyên ngôn Pháp được nhắc trong Tuyên ngôn Độc lập Việt Nam; văn kiện Pháp lần đầu được thông qua năm 1789.

Người đồng thời nhận thức giới hạn của các cuộc cách mạng tư sản trong việc giải phóng người lao động, từ đó tìm một con đường cách mạng triệt để hơn. Công xã Pari (1871) là kinh nghiệm lịch sử được nghiên cứu, không phải sự kiện Hồ Chí Minh trực tiếp tham gia.''',[110,144,155,167,183])
add('marx','Chủ nghĩa Mác – Lênin: thế giới quan và phương pháp luận','44–47','I.2.c',[64,67],'''Chủ nghĩa Mác – Lênin cung cấp thế giới quan và phương pháp luận khoa học, tạo sự phát triển về chất trong tư tưởng Hồ Chí Minh. Người tiếp thu bản chất của học thuyết bằng phương pháp nhận thức mácxít, đặt lý luận trong quan hệ với thực tiễn Việt Nam và phát triển sáng tạo.

Chủ nghĩa Mác – Lênin giúp Người tìm được con đường cứu nước và có cơ sở kế thừa có chọn lọc văn hóa dân tộc, nhân loại. Không biến học thuyết thành công thức sao chép; không nhầm vai trò lý luận với năng lực chủ quan của Người.''',[111,112,168])
add('qualities','Nhân tố chủ quan: phẩm chất Hồ Chí Minh','47–48','I.3.a',[69,71],'''Lý tưởng cứu nước, cứu dân; tư duy độc lập, tự chủ, sáng tạo, giàu tính phê phán; tầm nhìn chiến lược, nỗ lực học tập và tình thương yêu nhân dân là những phẩm chất chủ quan nổi bật. Các phẩm chất này giải thích vì sao Người có thể phân tích, chọn lọc và vận dụng tri thức phù hợp với thực tiễn thay vì tiếp thu giáo điều.''',[145,185])
add('practice','Nhân tố chủ quan: tài năng hoạt động, tổng kết thực tiễn','48–49','I.3.b',[73,77],'''Hoạt động thực tiễn phong phú ở nhiều quốc gia giúp Hồ Chí Minh hiểu chủ nghĩa đế quốc, tình cảnh thuộc địa và phong trào cách mạng. Người vừa vận dụng lý luận, vừa tổng kết kinh nghiệm hoạt động để bổ sung và phát triển lý luận, chuyển tư tưởng thành hiện thực.

Hai mặt của nhân tố chủ quan là phẩm chất và năng lực hoạt động, tổng kết thực tiễn. Phân biệt những đặc điểm của chủ thể với các điều kiện khách quan của đất nước và thế giới.''',[113,156])
add('basis','Phân biệt ba nhóm cơ sở hình thành','33–49','I',[64,77],'''Thực tiễn Việt Nam và thế giới đặt ra yêu cầu lịch sử, tạo điều kiện khách quan cho việc tìm đường cứu nước. Cơ sở lý luận bao gồm truyền thống dân tộc, tinh hoa văn hóa nhân loại và chủ nghĩa Mác – Lênin. Nhân tố chủ quan bao gồm phẩm chất và tài năng hoạt động, tổng kết thực tiễn của Hồ Chí Minh.

Yêu nước là điểm xuất phát, Mác – Lênin quyết định bước phát triển về chất, nhân tố chủ quan giữ vai trò trực tiếp trong quá trình tiếp thu, tổng hợp và sáng tạo. Không hoán đổi ba vai trò hoặc tuyệt đối hóa một điều kiện khách quan.''',[131,142,148,179,198])
add('early','Thời kỳ trước 1911: yêu nước và chí hướng tìm đường mới','50–52','II.1',[80,82,83],'''Hồ Chí Minh tiếp thu truyền thống gia đình, quê hương Nghệ An và dân tộc, học tập và tham gia hoạt động xã hội, từng dạy ở Trường Dục Thanh. Người khâm phục lòng yêu nước của các bậc tiền bối nhưng nhận thấy hạn chế trong khuynh hướng và phương pháp cứu nước của họ.

Mốc 5/6/1911 đánh dấu việc Nguyễn Tất Thành ra đi tìm đường cứu nước. Mục tiêu của thời kỳ này là chí hướng tìm con đường mới; chưa phải thời kỳ đã xác lập con đường cách mạng vô sản.''',[114,115,116,157,169,191,192])
add('journey','1911–1920: khảo sát thực tiễn và nhận thức mới','52–54','II.2',[84,85,86],'''Trong quá trình sống, lao động, nghiên cứu và đấu tranh ở nhiều nước, Hồ Chí Minh nhận rõ bản chất chủ nghĩa thực dân và điểm tương đồng giữa những người lao động bị áp bức. Năm 1919 Người gia nhập Đảng Xã hội Pháp, một tổ chức theo đuổi lý tưởng cách mạng Pháp. Thực tiễn giúp Người vượt qua giới hạn của con đường cứu nước cũ.''',[137,158])
add('demands','Yêu sách của nhân dân An Nam năm 1919','53','II.2',[87],'''Ngày 18/6/1919, Nguyễn Ái Quốc gửi Yêu sách của nhân dân An Nam tới Hội nghị Vécxây, đòi quyền tự do, dân chủ cho nhân dân Việt Nam. Văn kiện cho thấy bước phát triển trong nhận thức về quyền của nhân dân và tác động tới phong trào yêu nước, dù yêu sách không được chấp nhận.''',[138])
add('theses','Luận cương của Lênin và Đại hội Tua năm 1920','53–54','II.2',[88,89],'''Tháng 7/1920, Nguyễn Ái Quốc nghiên cứu Luận cương về vấn đề dân tộc và thuộc địa của Lênin và tìm thấy phương hướng giải phóng dân tộc theo con đường cách mạng vô sản. Tháng 12/1920, tại Đại hội Tua của Đảng Xã hội Pháp, Người bỏ phiếu tán thành Quốc tế Cộng sản, tham gia sáng lập Đảng Cộng sản Pháp và trở thành người cộng sản Việt Nam đầu tiên.

Hai sự kiện cùng thuộc bước ngoặt năm 1920 nhưng không đồng nhất: tháng 7 là tìm thấy phương hướng; tháng 12 là chuyển biến về lập trường và hành động chính trị. Chưa thể nói toàn bộ hệ tư tưởng đã hình thành đầy đủ năm 1920.''',[117,118,159,197])
add('preparation','1920–1930: chuẩn bị chính trị, tư tưởng, tổ chức','54–56','II.3',[90,91],'''Hồ Chí Minh đẩy mạnh hoạt động lý luận, chính trị, báo chí và tổ chức để chuẩn bị thành lập Đảng. Hội Liên hiệp thuộc địa (1921), Người cùng khổ (1922), Bản án chế độ thực dân Pháp (1925), Hội Việt Nam Cách mạng Thanh niên (1925), báo Thanh niên và Đường Kách mệnh (1927) là những mốc cần phân biệt.

Nội dung tư tưởng về cách mạng Việt Nam được hình thành qua hoạt động lý luận và thực tiễn: con đường cách mạng vô sản, vai trò lãnh đạo của Đảng, liên minh công nông và quan hệ với cách mạng thế giới. Vai trò của cách mạng thuộc địa được khẳng định trong mối quan hệ với cách mạng chính quốc.''',[119,120,132,133,139,160,170,171,180])
add('platform','Cương lĩnh chính trị đầu tiên và thành lập Đảng 1930','56–57','II.3',[93,94,95],'''Hội nghị hợp nhất các tổ chức cộng sản thông qua các văn kiện do Nguyễn Ái Quốc soạn thảo. Cương lĩnh xác định đường hướng chiến lược tiến tới xã hội cộng sản, nhiệm vụ chống đế quốc và phong kiến, vai trò lãnh đạo của Đảng và tập hợp lực lượng cách mạng. Sự ra đời của Đảng với Cương lĩnh đúng đắn chấm dứt khủng hoảng đường lối và tổ chức lãnh đạo.

Hội nghị ban đầu hợp nhất Đông Dương Cộng sản Đảng và An Nam Cộng sản Đảng; Đông Dương Cộng sản Liên đoàn gia nhập sau, ngày 24/2/1930. Ngày 3/2 là ngày kỷ niệm thành lập Đảng. Không nhầm Cương lĩnh tháng 2 với Luận cương tháng 10/1930.''',[121,135,161,176,194])
add('challenges','1930–1941: vượt qua thử thách và giữ vững đường lối','57–59','II.4',[96],'''Sau Hội nghị thành lập Đảng, quan điểm của Hồ Chí Minh chịu phê phán do ảnh hưởng khuynh hướng tả trong phong trào cộng sản quốc tế. Người kiên trì lập trường về vấn đề dân tộc, đoàn kết các lực lượng yêu nước, vượt qua những khó khăn về hoạt động thực tiễn và tiếp tục nghiên cứu lý luận. Những chuyển biến trong thực tiễn cách mạng và Quốc tế Cộng sản dần khẳng định tính đúng đắn của đường lối.''',[122,140,172,186])
add('return','Trở về Tổ quốc và Hội nghị Trung ương 8','59–61','II.4',[98,99],'''Ngày 28/1/1941, Nguyễn Ái Quốc trở về Tổ quốc. Hội nghị Trung ương lần thứ tám tháng 5/1941 hoàn chỉnh chuyển hướng chiến lược, đặt giải phóng dân tộc lên hàng đầu, tạm gác khẩu hiệu cách mạng điền địa và chủ trương thành lập Mặt trận Việt Minh. Phân biệt mốc trở về nước tháng 1 và hội nghị tháng 5; chuyển hướng được chuẩn bị từ các hội nghị trước đó.''',[123,162,187])
add('stages','Năm thời kỳ hình thành và phát triển tư tưởng','50–65','II',[80,84,90,96,100],'''Trước 1911: tư tưởng yêu nước và chí hướng tìm con đường mới. 1911–1920: tìm thấy con đường cách mạng vô sản, chuyển biến về lập trường. 1920–1930: hình thành về cơ bản tư tưởng cách mạng Việt Nam, kết tinh trong Cương lĩnh đầu tiên.

1930–1941: vượt thử thách và kiên trì đường lối đúng đắn. 1941–1969: tiếp tục phát triển, hoàn thiện và soi đường cho cách mạng. Bài giảng ghi mốc chi tiết: đến 5/6/1911; 6/6/1911–30/12/1920; 31/12/1920–3/2/1930; 4/2/1930–28/1/1941. Giáo trình dùng tên thời kỳ theo năm; cần phân biệt ngày sự kiện thực tế với ranh giới quy ước của slide.''',[141,150,184])
add('state','1941–1969: cách mạng, chính quyền và bảo vệ độc lập','61–63','II.5',[100,101],'''Thắng lợi Cách mạng Tháng Tám và Tuyên ngôn Độc lập ngày 2/9/1945 mở ra thời đại mới. Chính quyền cách mạng đối mặt tình thế khó khăn, phải xử lý linh hoạt các quan hệ trong và ngoài nước, đồng thời xây dựng nền tảng nhà nước mới. Tổng tuyển cử ngày 6/1/1946 và Hiến pháp 1946 là mốc tổ chức nhà nước dân chủ. Phương châm giữ nguyên tắc, linh hoạt sách lược cần được hiểu trong mục tiêu bảo vệ độc lập và chính quyền.''',[124,149,173,181])
add('resistance','1946–1954: tư tưởng kháng chiến và kiến quốc','62–63','II.5',[101],'''Đường lối kháng chiến chống Pháp được khái quát theo nguyên tắc toàn dân, toàn diện, lâu dài, dựa vào sức mình là chính và tranh thủ sự ủng hộ quốc tế. Kháng chiến gắn với kiến quốc. Đại hội II năm 1951 và các tác phẩm thời kỳ kháng chiến thể hiện sự phát triển tư tưởng về Đảng, đạo đức, phương pháp lãnh đạo và tổ chức cách mạng.''',[125,163,174,199])
add('socialism','1954–1969: hai nhiệm vụ chiến lược và sự phát triển tư tưởng','63–65','II.5',[101],'''Sau năm 1954, miền Bắc bước vào thời kỳ quá độ lên chủ nghĩa xã hội, miền Nam tiếp tục cách mạng dân tộc dân chủ nhân dân. Hai nhiệm vụ chiến lược có quan hệ mật thiết, cùng hướng tới thống nhất đất nước. Thực tiễn này thúc đẩy sự phát triển tư tưởng về chủ nghĩa xã hội, Nhà nước, Đảng, đoàn kết và đạo đức.

Di chúc được viết, bổ sung trong các năm 1965–1969, kết tinh những lời căn dặn về Đảng, nhân dân và tương lai đất nước. Cần phân biệt các tác phẩm đạo đức năm 1958 và 1969 với các tác phẩm thời kỳ chuẩn bị thành lập Đảng.''',[126,127,188,189,195])
add('valuevn','Giá trị đối với cách mạng Việt Nam','65–67','III.1',[104,106],'''Giá trị đối với Việt Nam gồm hai mặt: tư tưởng Hồ Chí Minh đưa cách mạng giải phóng dân tộc tới thắng lợi và bắt đầu xây dựng xã hội mới; đồng thời là nền tảng tư tưởng và kim chỉ nam cho cách mạng Việt Nam trong thời đại mới. Thực tiễn thắng lợi và đổi mới khẳng định vai trò định hướng lâu dài. Không giới hạn giá trị vào riêng giai đoạn trước 1945 hoặc trước 1975.''',[129,164,175,190])
add('valueworld','Giá trị đối với sự tiến bộ của nhân loại','67–71','III.2',[107,109,110],'''Tư tưởng Hồ Chí Minh góp phần mở ra con đường giải phóng dân tộc gắn với tiến bộ xã hội; cách mạng thuộc địa có vai trò chủ động và quan hệ với cách mạng thế giới. Người đề cao độc lập, dân chủ, hòa bình, hữu nghị và hợp tác phát triển giữa các dân tộc trên cơ sở tôn trọng độc lập chủ quyền và bình đẳng cùng có lợi.

Cần phân biệt ý nghĩa mở đường cho giải phóng các dân tộc thuộc địa với đóng góp cho hòa bình, đối thoại và hợp tác quốc tế. Hai phương diện cùng cấu thành giá trị đối với nhân loại.''',[130,146,147,182,196])
add('valueall','Hai bình diện giá trị của tư tưởng Hồ Chí Minh','65–71','III',[104,106,107,109],'''Đối với cách mạng Việt Nam: dẫn dắt thắng lợi của cách mạng giải phóng dân tộc, khởi đầu xây dựng xã hội mới, tiếp tục là nền tảng tư tưởng và kim chỉ nam. Đối với nhân loại: mở đường giải phóng dân tộc gắn với tiến bộ xã hội, đóng góp cho độc lập, dân chủ, hòa bình, hợp tác và phát triển. Các giá trị gắn với cơ sở và quá trình hình thành, phát triển của tư tưởng.''',[128,200])

# Explicit corrections to ambiguous, misleading, or anachronistic stems.
fix={
108:{'explanation':'Hồ Chí Minh kế thừa lối sống gắn bó với thiên nhiên, bảo vệ môi trường và vượt khỏi sự ràng buộc của danh lợi. Không nên gán trực tiếp phương châm “Dĩ bất biến, ứng vạn biến” cho Lão giáo khi câu hỏi yêu cầu nội dung giáo trình.'},
110:{'explanation':'Tuyên ngôn Độc lập Việt Nam dẫn Tuyên ngôn Độc lập Mỹ (1776) và văn kiện Nhân quyền và Dân quyền Pháp (được Hồ Chí Minh dẫn với mốc 1791). Văn kiện Pháp lần đầu được thông qua năm 1789; cần phân biệt mốc lịch sử với cách dẫn trong văn bản bài học.'},
112:{'explanation':'Hồ Chí Minh tiếp thu chủ nghĩa Mác – Lênin theo phương pháp nhận thức mácxít, chú trọng tinh thần và bản chất, vận dụng sáng tạo vào thực tiễn Việt Nam thay vì sao chép máy móc.'},
157:{'question':'Nguyễn Tất Thành rời Bến Nhà Rồng ngày 5/6/1911 trên con tàu mang tên gì?'},
176:{'question':'Hai tổ chức cộng sản trực tiếp hợp nhất tại Hội nghị thành lập Đảng đầu năm 1930 là những tổ chức nào?','options':['Đông Dương Cộng sản Đảng và An Nam Cộng sản Đảng.','An Nam Cộng sản Đảng và Đông Dương Cộng sản Liên đoàn.','Đông Dương Cộng sản Liên đoàn và Việt Nam Quốc dân Đảng.','Đông Dương Cộng sản Đảng và Hội Việt Nam Cách mạng Thanh niên.'],'explanation':'Hội nghị ban đầu hợp nhất Đông Dương Cộng sản Đảng và An Nam Cộng sản Đảng. Đông Dương Cộng sản Liên đoàn gia nhập sau ngày 24/2/1930. Phân biệt hai tổ chức trực tiếp dự hợp nhất với ba tổ chức cuối cùng thống nhất vào Đảng.'},
183:{'question':'Khi nghiên cứu kinh nghiệm Công xã Pari (1871) và các cuộc cách mạng tư sản Mỹ (1776), Pháp (1789), Hồ Chí Minh rút ra nhận thức nào về lực lượng cách mạng?','explanation':'Hồ Chí Minh sinh năm 1890, nên không thể trực tiếp tham gia Công xã Pari năm 1871. Qua nghiên cứu kinh nghiệm lịch sử, Người thấy nhân dân lao động chưa được hưởng thành quả trọn vẹn từ cách mạng tư sản, từ đó tìm con đường giải phóng triệt để hơn.'},
186:{'question':'Những chuyển biến trong phong trào cộng sản quốc tế từ giữa thập niên 1930 có ý nghĩa gì đối với đường lối của Nguyễn Ái Quốc?','options':['Từng bước góp phần khẳng định sự đúng đắn của chủ trương tập hợp rộng rãi lực lượng chống đế quốc.','Chấm dứt tổ chức Đảng Cộng sản Đông Dương để sáp nhập vào Đảng Xã hội Pháp.','Chỉ đạo tiến hành tổng khởi nghĩa trên cả nước ngay cuối năm 1934.','Phê phán việc thành lập Mặt trận Việt Minh ngay năm 1934.'],'explanation':'Những thay đổi từ giữa thập niên 1930, đặc biệt Đại hội VII Quốc tế Cộng sản (1935) và thực tiễn cách mạng, góp phần khẳng định sự đúng đắn của đường lối tập hợp lực lượng. Không gán cho bức thư ngày 27/10/1934 một nội dung xác nhận trực tiếp chưa được chứng minh.'},
}
# For claims that reference an option letter, replace it with its final letter.
groups={n:k for k,t in topics.items() for n in t['nums']}
assert sorted(groups)==list(range(101,201)) and sum(len(t['nums']) for t in topics.values())==100
more={
131:['marx','practice'],142:['patriotism','marx'],148:['vietnam','marx','practice'],
154:['confucian'],155:['confucian','buddhist','tao','sun'],156:['qualities'],
141:['theses','preparation','platform'],157:['early'],139:['valueworld'],
149:['valuevn'],162:['challenges'],179:['practice'],183:['journey'],184:['theses','platform'],
192:['movements','theses'],198:['patriotism','marx','practice']
}
traps={
'vietnam':'Giáo trình nhấn mạnh hai mâu thuẫn cơ bản, slide 38 liệt kê ba mâu thuẫn; chú ý điều kiện “chủ yếu”.',
'basis':'Tách rõ điểm xuất phát, vai trò quyết định bản chất/bước phát triển về chất và nhân tố trực tiếp.',
'theses':'Tháng 7/1920: tìm được con đường; tháng 12/1920: chuyển lập trường; năm 1930: hình thành cơ bản.',
'platform':'Phân biệt Cương lĩnh đầu tiên, Luận cương tháng 10 và Hội nghị Trung ương 8.',
'stages':'Ghép chính xác thời kỳ, nội dung và mốc sự kiện. Đừng đánh đồng tìm đường với hoàn thiện hệ tư tưởng.',
'confucian':'Phân biệt yếu tố tích cực được tiếp thu với hạn chế bị phê phán.',
'west':'Phân biệt kế thừa giá trị nhân quyền và phê phán giới hạn của cách mạng tư sản.',
'valueworld':'Giá trị với nhân loại: giải phóng dân tộc, tiến bộ xã hội, hòa bình và hợp tác.',
'valuevn':'Giá trị ở Việt Nam vừa có chiều lịch sử, vừa có vai trò chỉ đạo lâu dài.',
'early':'Thời kỳ trước 1911 có chí hướng, chưa xác định con đường vô sản.',
'preparation':'Phân biệt mốc thành lập tổ chức, xuất bản báo chí, tác phẩm và thành lập Đảng.',
}
hard={131,139,142,144,146,148,150,151,155,156,159,160,161,162,164,168,171,175,178,179,182,183,184,186,192,194,196,198,199,200}
recall={101,104,106,107,108,109,110,114,116,117,118,119,120,121,123,125,126,127,128,130,132,133,135,138,143,147,152,154,157,163,167,170,173,174,176,177,180,181,187,189,191,193,195,197}
def extract(raw):
 parts=re.split(r'(?m)^### Câu (\d+)\s*$',raw)[1:]
 result=[]
 for i in range(0,len(parts),2):
  n=int(parts[i]); body=parts[i+1].strip()
  s=re.split(r'(?m)^([A-D])\. ',body,maxsplit=4)
  assert s[1::2]==list('ABCD'),(n,s[1::2])
  stem=clean(s[0])
  opts=[clean(s[j]) for j in [2,4,6]]+[clean(s[8].split('\n\n* **Đáp án đúng:')[0])]
  ans=re.search(r'Đáp án đúng:\*\*\s*\*\*([A-D])',body)
  assert ans and ans.group(1)=='A',n
  exp=clean(re.split(r'\* \*\*Kiến thức gốc trích xuất:',body.split('**Giải thích chi tiết:**',1)[1],maxsplit=1)[0])
  result.append((n,stem,opts,exp))
 return result

def walk(shapes):
 for sh in shapes:
  if sh.shape_type==MSO_SHAPE_TYPE.GROUP:yield from walk(sh.shapes)
  elif sh.has_text_frame and sh.text.strip():yield sh.text.strip()

def run(md,ppt):
 bank=read_json(BANK); src=read_json(SOURCE)
 bank['questions']=[q for q in bank['questions'] if q['chapter']!=2]
 src['passages']={k:v for k,v in src['passages'].items() if not k.startswith('c2-')}
 src['questions']={k:v for k,v in src['questions'].items() if not k.startswith('C2-')}
 for k,t in topics.items():src['passages']['c2-'+k]={a:b for a,b in t.items() if a not in ('nums','section')}
 deck=Presentation(ppt)
 all_slides=set(n for t in topics.values() for n in t['slides'])
 for n in all_slides:
  src['slides'][str(n)]='\n\n'.join(walk(deck.slides[n-1].shapes)) or 'Xem ảnh slide gốc để đọc nội dung.'
 rng=random.Random(202612162)
 target=[0,1,2,3]*25;rng.shuffle(target)
 for n,stem,opts,e in extract(Path(md).read_text()):
  tweak=fix.get(n,{})
  stem=tweak.get('question',stem);opts=tweak.get('options',opts);e=tweak.get('explanation',e)
  k=groups[n];t=topics[k]; keys=list(dict.fromkeys([k]+more.get(n,[])))
  sidx=target[n-101];wrong=[1,2,3];rng.shuffle(wrong);wrong.insert(sidx,0)
  letter={chr(65+a):chr(65+wrong.index(a)) for a in range(4)}
  e=re.sub(r'(?i)(phương án |đáp án |lựa chọn )([A-D])\b',lambda m:m.group(1)+letter[m.group(2)],e)
  # Specific references to original option letters in supplied explanations.
  if n==106:e='Nho giáo đề cao tu dưỡng, đạo đức, văn hóa, hiếu học và xã hội bình trị. Phật giáo nhấn mạnh từ bi, vị tha, bình đẳng; Lão giáo đề cao hòa hợp thiên nhiên, thoát vòng danh lợi.'
  if n==116:e='Ngày 5/6/1911 Nguyễn Tất Thành, tên Văn Ba, rời Bến Nhà Rồng trên tàu Amiral Latouche-Tréville. Yêu sách An Nam thuộc năm 1919, Hội Thanh niên năm 1925 và trở về nước năm 1941.'
  if n==156:e='Sống và hoạt động ở nhiều nơi để tổng kết, phát triển lý luận là năng lực chủ quan. Gia đình, quê hương là môi trường hình thành; Cần Vương và Quốc tế Cộng sản thuộc cơ sở thực tiễn.'
  sections='; '.join('Mục '+topics[a]['section']+', tr. '+topics[a]['pages'] for a in keys)
  ns=sorted(set(n for a in keys for n in topics[a]['slides']))
  id=f'C2-Q{n:03}'
  source=f'Giáo trình Tư tưởng Hồ Chí Minh (2021), Chương 2, {sections} (trang in trong bản PDF cung cấp). Bài giảng: slide '+', '.join(map(str,ns))+' (tính từ trang bìa).'
  if n==157:source+=' Ảnh con tàu có ở slide 21; nội dung Chương II thuộc mốc trước và sau 1911.'
  q={'id':id,'chapter':2,'question':stem,'options':[opts[i] for i in wrong],'answer':chr(65+sidx),'difficulty':4 if n in hard else 1 if n in recall else 2,'topic':t['title'],'explanation':e,'analysis':['' if j!=0 else 'Phù hợp nội dung '+t['title'].lower()+'.' for j in wrong],'trap':traps.get(k,'Đối chiếu đúng phạm vi, mốc lịch sử và vai trò của khái niệm đang hỏi.'),'takeaway':opts[0],'source':source,'knowledgeIds':['c2-'+a for a in keys],'published':True,'demo':False}
  bank['questions'].append(q);src['questions'][id]=q['knowledgeIds']
  if n==157:src['extraSlides'][id]=[21]
 assert len([q for q in bank['questions'] if q['chapter']==2])==100
 save_json(BANK,bank);save_json(SOURCE,src)
 print('Questions:',len(bank['questions']),'Chapter II slide refs:',sorted(all_slides))
if __name__=='__main__':run(*sys.argv[1:])
