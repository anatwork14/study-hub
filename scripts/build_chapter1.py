"""Convert the supplied Gemini Chapter I Markdown into the Study Hub schema.

Source locations were reviewed against the supplied lecture slides (1-based)
and the 2021 textbook (printed pages, not PDF spread numbers).
"""
import collections, json, random, re, sys
from pathlib import Path

def clean(s):
    return re.sub(r'\*{1,2}', '', s).strip()

# Key concepts, verified source sections, and learning cues. A slide is given
# only where its contents support the topic; textbook references are section
# locations, not assertions that every sentence is a verbatim quotation.
topics = {
    'definition': ('Khái niệm và ba nội hàm', 'I, tr. 12–13', '8', 'Phân biệt nội dung, cơ sở hình thành và giá trị; một phát biểu đúng chưa chắc thuộc nội hàm đang hỏi.'),
    'history': ('Quá trình nhận thức của Đảng', 'I, tr. 14–18', '9–11', 'Ghép đúng văn kiện, năm và nội dung; tránh hoán đổi các giai đoạn.'),
    'unesco': ('Ghi nhận quốc tế', 'I, tr. 18–19', '12', 'Phân biệt nội dung nghị quyết UNESCO với lời tôn vinh trong điếu văn.'),
    'object': ('Đối tượng nghiên cứu', 'II, tr. 19–20', '14', 'Phân biệt hệ thống quan điểm với sự hiện thực hóa trong thực tiễn.'),
    'foundation': ('Cơ sở phương pháp luận', 'III.1, tr. 20–21', '16, 18', 'Phân biệt nền tảng phương pháp luận với nguyên tắc và công cụ nghiên cứu.'),
    'party': ('Tính đảng và tính khoa học', 'III.1.a, tr. 21', '17–18', 'Tính đảng là lập trường và định hướng; tính khoa học là tính khách quan của luận đề.'),
    'practice': ('Lý luận và thực tiễn', 'III.1.b, tr. 21–23', '19', 'Thực tiễn khái quát thành lý luận; lý luận chỉ đạo và được kiểm nghiệm trong thực tiễn.'),
    'context': ('Lịch sử – cụ thể', 'III.1.c, tr. 23', '20–21', 'Đặt luận điểm vào hoàn cảnh hình thành và quá trình phát triển; phân biệt với phương pháp lịch sử.'),
    'system': ('Toàn diện và hệ thống', 'III.1.d, tr. 23–24', '22–24', 'Không cô lập một luận điểm khỏi hệ thống; chú ý cả liên hệ và trọng điểm.'),
    'development': ('Kế thừa và phát triển', 'III.1.e, tr. 25', '25', 'Kế thừa, vận dụng và phát triển sáng tạo trong điều kiện mới.'),
    'methods': ('Phương pháp nghiên cứu cụ thể', 'III.2, tr. 25–28', '26', 'Lôgíc tìm bản chất; lịch sử tái hiện diễn biến; văn bản cần đi cùng hoạt động thực tiễn; liên ngành phục vụ nội dung nghiên cứu.'),
    'meaning': ('Ý nghĩa của môn học', 'IV, tr. 28–31', '28', 'Tách ba phương diện: tư duy lý luận; đạo đức và niềm tin; phương pháp và phong cách.'),
    'thinking': ('Nâng cao năng lực tư duy lý luận', 'IV.1, tr. 28–29', '28', 'Nhận diện lập trường, tri thức khoa học và vận dụng lý luận trong cuộc sống.'),
    'ethics': ('Giáo dục và thực hành đạo đức', 'IV.2, tr. 29–30', '28', 'Phân biệt rèn luyện phẩm chất đạo đức, niềm tin với xây dựng phong cách công tác.'),
    'style': ('Phương pháp và phong cách công tác', 'IV.3, tr. 30–31', '28', 'Vận dụng kiến thức để xây dựng phương pháp và phong cách phù hợp hoàn cảnh.'),
    'goal': ('Mục tiêu môn học', 'A, tr. 11', None, 'Phân biệt mục tiêu kiến thức, kỹ năng và tư tưởng với ba ý nghĩa học tập.'),
    'synthesis': ('Tổng hợp Chương I', 'A–IV, tr. 11–31', '6–28', 'Kết nối khái niệm, đối tượng, phương pháp và ý nghĩa theo đúng chức năng của từng mục.')
}
groups = {
'definition':[1,2,3,4,35,41,42,56,59,65,66,76,89],
'history':[5,6,7,8,9,10,12,34,36,40,43,55,57,63,72,77,82,90,94,97],
'unesco':[11],
'object':[13,14,15,44,45,58,73,81,96],
'foundation':[16,17,86],
'party':[18,19,37,46,67,84,98],
'practice':[20,47,68,78,91],
'context':[21,22,48,49,64],
'system':[23,24,38,50,69,83],
'development':[25,51,74],
'methods':[26,27,28,29,30,60,71,79,85,87,92,93],
'meaning':[31,80],
'thinking':[32,70,88],
'ethics':[52,62,75],
'style':[33,39,53,54,95],
'goal':[61],
'synthesis':[99,100]
}
topic_for={n:k for k,nums in groups.items() for n in nums}
assert set(topic_for)==set(range(1,101)) and sum(map(len,groups.values()))==100
# Skill tags reflect the question as written, not an artificial target quota.
levels = {}
for k,nums in {
1:[1,3,5,6,9,10,11,12,16,17,18,23,26,27,29,31,34,43,53,54,63,71,72,86,87,90],
2:[4,8,13,19,20,21,25,28,30,32,33,36,39,40,42,44,46,47,52,58,61,65,66,68,69,70,75,76,77,78,79,82,83,88,91,94,95,97],
3:[2,7,14,15,35,37,45,49,55,56,57,60,67,74,81,85,89],
4:[22,24,48,50,51,62,64,84,92,93,98],
5:[38,59,96],
6:[41,73,80,99,100]
}.items():
 for n in nums: levels[n]=k
assert set(levels)==set(range(1,101))
# Explicit corrections based on the supplied materials. Original IDs retained.
fix = {
1: {'explanation':'Đại hội XI (2011) nêu khái niệm với cụm từ “toàn diện và sâu sắc”. Cụm từ này đã xuất hiện trong định nghĩa Đại hội IX (2001); điểm bổ sung nổi bật của XI là vế khẳng định giá trị và ý nghĩa. Các cách diễn đạt còn lại thu hẹp phạm vi hệ thống tư tưởng.'},
10: {'question':'Trong Điếu văn của Ban Chấp hành Trung ương Đảng tại lễ truy điệu Chủ tịch Hồ Chí Minh năm 1969, Người được tôn vinh với danh hiệu nào?','explanation':'Điếu văn tôn vinh Người là anh hùng dân tộc vĩ đại. Ngày 2/9/1969 là ngày Người qua đời được ghi tại tr. 15, không phải ngày của lễ truy điệu. Nghị quyết UNESCO năm 1987 dùng cách ghi nhận anh hùng giải phóng dân tộc và nhà văn hóa kiệt xuất của Việt Nam.'},
15: {'question':'Theo giáo trình 2021, môn học Tư tưởng Hồ Chí Minh là một nội dung của chuyên ngành nào?','options':['Hồ Chí Minh học, thuộc ngành Khoa học chính trị.','Lịch sử Đảng, thuộc ngành Khoa học lịch sử.','Triết học Mác – Lênin, thuộc ngành Triết học.','Chủ nghĩa xã hội khoa học, thuộc ngành Khoa học chính trị.'],'explanation':'Trang 19 xác định môn học là một nội dung của chuyên ngành Hồ Chí Minh học trong ngành Khoa học chính trị. Cần phân biệt vị trí chuyên ngành với các môn lý luận chính trị có liên quan.'},
17: {'question':'Theo slide 18, mục tiêu cuối cùng dùng làm thước đo hiệu quả tư duy và hoạt động của người cách mạng là gì?','options':['Giải phóng con người.','Giải phóng dân tộc.','Giải phóng giai cấp.','Giải phóng xã hội.'],'explanation':'Slide 18 xác định giải phóng con người là thước đo. Giáo trình tr. 20 trình bày giải phóng dân tộc, xã hội và giai cấp, cuối cùng đi đến giải phóng con người. Ba mục tiêu còn lại có liên hệ mật thiết nhưng câu hỏi yêu cầu mục tiêu cuối cùng.'},
19: {'question':'Theo giáo trình, sự thống nhất giữa tính đảng và tính khoa học tạo điều kiện trực tiếp nào cho người nghiên cứu?','options':['Hiểu đúng và sâu sắc tư tưởng Hồ Chí Minh.','Xác định trình tự hình thành từng luận điểm lịch sử.','Tìm ra trọng điểm giữa các bộ phận của hệ thống.','Phát triển sáng tạo tư tưởng trong điều kiện mới.'],'explanation':'Trang 21 nhấn mạnh chỉ trên cơ sở thống nhất tính đảng và tính khoa học, người nghiên cứu mới hiểu ra và hiểu sâu sắc tư tưởng Hồ Chí Minh. Các lựa chọn khác tương ứng với lịch sử – cụ thể, toàn diện – hệ thống và kế thừa – phát triển.'},
34: {'question':'Cương lĩnh chính trị đầu tiên được nhắc đến ở Chương I phản ánh đường hướng chiến lược nào được trình bày tại slide 94?','explanation':'Slide 94 nêu đường hướng làm tư sản dân quyền cách mạng và thổ địa cách mạng để đi tới xã hội cộng sản. Giáo trình tr. 14 xác nhận Cương lĩnh đầu tiên thể hiện những nội dung cơ bản của tư tưởng Hồ Chí Minh; trích dẫn cụ thể nằm trong bài giảng Chương II.','options':['Đi tới xã hội cộng sản.','Đi tới chế độ dân chủ tư sản.','Đi tới chế độ quân chủ lập hiến.','Đi tới nền cộng hòa tư sản.']},
45: {'explanation':'Giáo trình tr. 13 và 16 trình bày tư tưởng Hồ Chí Minh cùng chủ nghĩa Mác – Lênin làm nền tảng tư tưởng, kim chỉ nam của Đảng và cách mạng Việt Nam. Đối tượng nghiên cứu của môn học được trình bày ở tr. 19–20, khác với việc mô tả toàn bộ lịch sử Đảng.'},
47: {'question':'Quan điểm lý luận phải được đưa vào thực hành, còn thực hành cần được lý luận định hướng, minh họa trực tiếp nguyên tắc phương pháp luận nào?','explanation':'Giáo trình tr. 21–23 giải thích thực tiễn khái quát thành lý luận và chính lý luận chỉ đạo thực tiễn. Slide 19 trình bày sự thống nhất chặt chẽ giữa hai mặt. Đây là nội dung thống nhất lý luận và thực tiễn.'},
56: {'question':'So với định nghĩa được trích tại Đại hội IX (2001), Đại hội XI (2011) bổ sung rõ nội dung nào ở vế cuối?','options':['Khẳng định giá trị tài sản tinh thần và vai trò soi đường lâu dài.','Khẳng định hệ thống quan điểm toàn diện và sâu sắc về cách mạng.','Khẳng định vận dụng và phát triển sáng tạo chủ nghĩa Mác – Lênin.','Khẳng định kế thừa truyền thống và tiếp thu tinh hoa văn hóa.'],'explanation':'Đối chiếu tr. 17 (Đại hội IX) với tr. 12 (Đại hội XI): IX đã nêu tính toàn diện, sâu sắc, cơ sở Mác – Lênin, truyền thống dân tộc và tinh hoa văn hóa. XI bổ sung cả vế khẳng định giá trị tài sản tinh thần và vai trò soi đường lâu dài.'},
60: {'options':['Quan điểm toàn diện và hệ thống.','Phương pháp lôgíc kết hợp với lịch sử.','Phân tích văn bản kết hợp nghiên cứu thực tiễn.','Phương pháp chuyên ngành và liên ngành.'],'explanation':'Mục III.2 nêu ba nhóm phương pháp cụ thể trên slide 26. Quan điểm toàn diện và hệ thống thuộc nguyên tắc phương pháp luận ở Mục III.1.d. Giáo trình tr. 28 còn nhắc các kỹ thuật phân tích, tổng hợp, so sánh, điều tra xã hội học.'},
61: {'explanation':'Mục A, tr. 11 chia mục tiêu thành kiến thức (những vấn đề chung), kỹ năng (tư duy và phân tích lý luận, thực tiễn), tư tưởng (nhận thức vai trò Hồ Chí Minh, củng cố niềm tin và ý chí hành động). Câu này hỏi phương diện tư tưởng.'},
62: {'question':'Một sinh viên thực hành tiết kiệm, thường xuyên tự rèn luyện để chống chủ nghĩa cá nhân và sống có ích. Việc này thể hiện trực tiếp ý nghĩa học tập nào?','options':['Giáo dục và thực hành đạo đức cách mạng.','Nâng cao năng lực tư duy lý luận.','Xây dựng phương pháp và phong cách công tác.','Nắm vững cơ sở phương pháp luận nghiên cứu.'],'explanation':'Mục IV.2, tr. 29–30 đề cập trực tiếp thực hành đạo đức, chống chủ nghĩa cá nhân và sống có ích. Phân biệt với Mục IV.1 về tư duy lý luận, IV.3 về phương pháp và phong cách.'},
63: {'question':'Đại hội XIII của Đảng (2021) được giáo trình Chương I dẫn lại với quan điểm chỉ đạo nào liên quan đến tư tưởng Hồ Chí Minh?','options':['Kiên định và vận dụng, phát triển sáng tạo chủ nghĩa Mác – Lênin và tư tưởng Hồ Chí Minh.','Lần đầu tiên xác định tư tưởng Hồ Chí Minh là nền tảng tư tưởng, kim chỉ nam cho hành động.','Tổ chức học tập một cách có hệ thống tư tưởng, đạo đức và tác phong Hồ Chí Minh trong toàn Đảng.','Kế thừa di sản quý báu về tư tưởng và lý luận của Người trong đường lối đổi mới toàn diện.'],'explanation':'Trang 18 nêu quan điểm chỉ đạo Đại hội XIII: kiên định và vận dụng, phát triển sáng tạo chủ nghĩa Mác – Lênin, tư tưởng Hồ Chí Minh. Các lựa chọn khác gắn với Đại hội VII (1991), V (1982) và VI (1986).'},
64: {'explanation':'Slide 21 dẫn lời kể của Hồ Chí Minh về lần đầu nghe ba chữ Tự do, Bình đẳng, Bác ái và mong muốn tìm hiểu điều ẩn sau chúng. Ví dụ minh họa cách xem xét nhận thức trong đúng quá trình phát triển lịch sử, tránh suy diễn tư tưởng đã hoàn thiện từ tuổi thiếu niên.'},
78: {'question':'Vì sao khi nghiên cứu tư tưởng Hồ Chí Minh, người học cần khảo sát cả các bài nói, bài viết và hoạt động thực tế của Người?','explanation':'Trang 26–27 nêu rõ tư tưởng Hồ Chí Minh còn phản ánh trong toàn bộ cuộc đời hoạt động, trong chỉ đạo thực tiễn và hoạt động của các đồng chí, học trò. Nghiên cứu văn bản cần gắn với thực tiễn.'},
79: {'question':'Ngoài ba nhóm phương pháp nghiên cứu cụ thể được liệt kê, giáo trình còn đề xuất nhóm kỹ thuật nào để đáp ứng yêu cầu nghiên cứu từng nội dung?','options':['Phân tích, tổng hợp, so sánh và điều tra xã hội học.','Lập trường công nhân, tính đảng và tính khoa học.','Lịch sử – cụ thể, toàn diện và kế thừa phát triển.','Tư duy lý luận, tu dưỡng đạo đức và phong cách.'],'explanation':'Trang 28 nói rõ ngoài các phương pháp đã nêu, cần sử dụng phân tích, tổng hợp, so sánh, điều tra xã hội học tùy yêu cầu nghiên cứu. Các lựa chọn nhiễu là nguyên tắc phương pháp luận hoặc ý nghĩa môn học.'},
82: {'question':'Sự kiện nào được giáo trình 2021 đánh giá là mốc lớn khi nêu cao tư tưởng Hồ Chí Minh, khẳng định cùng chủ nghĩa Mác – Lênin làm nền tảng tư tưởng của Đảng?'},
84: {'question':'Nếu người nghiên cứu bỏ qua yêu cầu khách quan của luận đề, hệ quả nào có thể suy ra từ nguyên tắc thống nhất tính đảng và tính khoa học?','explanation':'Trang 21 yêu cầu đồng thời giữ lập trường và bảo đảm tính khách quan, khoa học. Thiếu tính khách quan dẫn đến nguy cơ áp đặt hoặc cường điệu chủ quan; đây là suy luận từ nguyên tắc, không phải một trích dẫn nguyên văn của giáo trình.'},
87: {'explanation':'Năm nguyên tắc được trình bày ở tr. 21–25 và các slide 17–25 gồm tính đảng – tính khoa học, lý luận – thực tiễn, lịch sử – cụ thể, toàn diện – hệ thống, kế thừa – phát triển. Cần phân biệt với các phương pháp nghiên cứu cụ thể ở mục tiếp theo.'}
}
# Contextualize source refs for specific questions rather than attach generic
# slides to unsupported historical details.
source_overrides={
5:('I, tr. 16','11'),6:('I, tr. 14',None),7:('I, tr. 16–17',None),8:('I, tr. 14',None),9:('I, tr. 15',None),10:('I, tr. 15','9'),11:('I, tr. 18–19','12'),12:('I, tr. 16–17',None),
15:('II, tr. 19',None),34:('I, tr. 14','94 (Ch. II), 162 (Ch. III)'),40:('I, tr. 16','11'),43:('I, tr. 17–18',None),45:('I, tr. 13, 16; II, tr. 19–20','11, 14'),
49:('III.1.c, tr. 23; III.2, tr. 25–26','20, 26'),55:('I, tr. 16–17',None),56:('I, tr. 12, 17','8'),57:('I, tr. 16','11'),59:('I, tr. 12–13; III.1.a, tr. 21','8, 17'),63:('I, tr. 18',None),64:('III.1.c, tr. 23','20–21'),72:('I, tr. 15',None),77:('I, tr. 12, 16–17',None),78:('III.2, tr. 26–27','26'),79:('III.2, tr. 28',None),80:('A, tr. 11; IV, tr. 28–31','28'),82:('I, tr. 16','11'),87:('III.1, tr. 21–25','17–25'),90:('I, tr. 16','11'),94:('I, tr. 16–17',None),97:('I, tr. 14',None),99:('A–IV, tr. 11–31','6–28'),100:('I, tr. 12–13; IV, tr. 28–31','8, 28')
}
# More plausible options for questions whose original distractors were
# conspicuously unrelated. Correct answer and concept remain unchanged.
distractors={
4:['Ý nghĩa và giá trị của tư tưởng Hồ Chí Minh.','Cơ sở hình thành tư tưởng Hồ Chí Minh.','Bản chất và nội dung tư tưởng Hồ Chí Minh.','Đối tượng nghiên cứu tư tưởng Hồ Chí Minh.'],
26:['Phương pháp lôgíc.','Phương pháp lịch sử.','Phương pháp phân tích văn bản.','Phương pháp điều tra xã hội học.'],
27:['Phương pháp lịch sử.','Phương pháp lôgíc.','Phương pháp tổng hợp.','Phương pháp so sánh.'],
31:['Ba phương diện.','Hai phương diện.','Bốn phương diện.','Năm phương diện.'],
54:['Những chiến sĩ tiên phong trong xây dựng và bảo vệ Tổ quốc Việt Nam xã hội chủ nghĩa.','Những người nghiên cứu hệ thống luận điểm về cách mạng Việt Nam trong lịch sử.','Những người vận dụng phương pháp lịch sử và lôgíc vào nghiên cứu tư tưởng.','Những người chuyên khảo sát, hệ thống hóa các văn kiện của Đảng qua từng thời kỳ.'],
67:['Đứng trên lập trường giai cấp công nhân.','Quán triệt cương lĩnh và đường lối của Đảng.','Bảo đảm tính khách quan, khoa học của luận đề.','Xem xét luận điểm theo trình tự phát triển lịch sử.'],
81:['Quá trình nghiên cứu phương pháp luận duy vật biện chứng với tư cách một nội dung riêng.','Hệ thống quan điểm trong các bài nói, bài viết và hoạt động của Người.','Quá trình vận dụng hệ thống quan điểm trong thực tiễn cách mạng Việt Nam.','Quá trình hiện thực hóa hệ thống quan điểm trong sự phát triển dân tộc.'],
89:['Các giai đoạn hình thành và phát triển tư tưởng Hồ Chí Minh.','Bản chất cách mạng, khoa học và nội dung của tư tưởng.','Cơ sở lý luận và văn hóa hình thành hệ thống tư tưởng.','Giá trị, vai trò định hướng của hệ thống tư tưởng.'],
95:['Xây dựng, rèn luyện phương pháp và phong cách công tác.','Nâng cao năng lực tư duy lý luận và lập trường cách mạng.','Giáo dục và thực hành đạo đức, củng cố niềm tin khoa học.','Nắm vững hệ thống phương pháp nghiên cứu tư tưởng Hồ Chí Minh.'],
}
# Explicit analyses for close distractors, indexed by the original letters.
analysis_specific = {
1:['Cụm từ đúng theo định nghĩa năm 2011.','Thu hẹp phạm vi vào cách mạng thuộc địa.','Thu hẹp hệ thống vào giải phóng giai cấp vô sản.','Chỉ đề cập công cuộc xây dựng chủ nghĩa xã hội.'],
2:['Nêu bản chất và nội dung cơ bản.','Nêu cơ sở Mác – Lênin.','Nêu cơ sở truyền thống và văn hóa.','Nêu giá trị, ý nghĩa.'],
4:['Vế thứ ba của định nghĩa.','Thuộc vế thứ hai, nói về nguồn gốc.','Thuộc vế thứ nhất, nói về hệ thống quan điểm.','Đối tượng nghiên cứu là mục riêng của chương.'],
6:['Nội dung Đại hội II, 1951.','Nội dung Đại hội V, 1982.','Nội dung Đại hội VII, 1991.','Nội dung Đại hội VI, 1986.'],
10:['Điếu văn của Ban Chấp hành Trung ương.','Một phần nội dung ghi nhận của UNESCO 1987.','Không phải cụm từ được dùng trong điếu văn.','Không phải danh hiệu được hỏi trong điếu văn.'],
17:['Mục tiêu cuối cùng được nhấn mạnh ở slide 18.','Một mục tiêu trong tiến trình giải phóng.','Một mục tiêu trong tiến trình giải phóng.','Một mục tiêu trong tiến trình giải phóng.'],
19:['Kết quả trực tiếp của nguyên tắc tại trang 21.','Gắn với lịch sử – cụ thể.','Gắn với toàn diện và hệ thống.','Gắn với kế thừa và phát triển.'],
56:['Vế giá trị và vai trò soi đường được thể hiện ở XI.','Đã có ở IX.','Đã có ở IX.','Đã có ở IX.'],
60:['Là nguyên tắc phương pháp luận ở III.1.d, không phải nhóm phương pháp ở III.2.','Nhóm phương pháp cụ thể thứ nhất.','Nhóm phương pháp cụ thể thứ hai.','Nhóm phương pháp cụ thể thứ ba.'],
62:['Ý nghĩa IV.2; chi tiết quyết định là chống chủ nghĩa cá nhân.','Ý nghĩa IV.1 tập trung năng lực tư duy.','Ý nghĩa IV.3 tập trung phương pháp và phong cách.','Thuộc nội dung phương pháp luận, không phải ý nghĩa trực tiếp.'],
63:['Đại hội XIII, 2021.','Đại hội VII, 1991.','Đại hội V, 1982.','Đại hội VI, 1986.'],
67:['Thuộc tính đảng.','Thuộc tính đảng.','Thuộc tính khoa học.','Thuộc quan điểm lịch sử – cụ thể và phương pháp lịch sử.'],
79:['Các kỹ thuật bổ sung được nêu tại tr. 28.','Thuộc lập trường và nguyên tắc phương pháp luận.','Thuộc các quan điểm phương pháp luận.','Thuộc ý nghĩa học tập.'],
95:['Gắn trực tiếp với xây dựng phương pháp phù hợp điều kiện cá nhân.','Thuộc ý nghĩa IV.1.','Thuộc ý nghĩa IV.2.','Thuộc nội dung phương pháp nghiên cứu, không phải ý nghĩa trực tiếp.'],
}
# Rewrite explanations that referred to the original option labels. This is
# essential because both the stored bank and individual sessions shuffle.
label_free={
2:'Ba nội hàm gồm bản chất và nội dung (hệ thống quan điểm), cơ sở hình thành (Mác – Lênin, truyền thống dân tộc và tinh hoa văn hóa), và ý nghĩa, giá trị (tài sản tinh thần, soi đường). Câu hỏi yêu cầu nội hàm thứ nhất.',
6:'Đại hội II năm 1951 yêu cầu học tập đường lối chính trị, tác phong và đạo đức cách mạng. Đại hội V năm 1982 nhấn mạnh học tập có hệ thống; VII năm 1991 xác lập nền tảng tư tưởng; VI năm 1986 nhấn mạnh kế thừa di sản lý luận.',
13:'Hai mặt thống nhất là hệ thống quan điểm trong di sản và sự vận động, hiện thực hóa của hệ thống ấy trong thực tiễn. Tiểu sử và lịch sử là nguồn tư liệu nhưng không thay thế hai mặt này.',
16:'Cơ sở phương pháp luận là duy vật biện chứng và duy vật lịch sử. Lôgíc, lịch sử và phân tích văn bản là phương pháp cụ thể; không đồng nhất với nền tảng phương pháp luận.',
32:'Nâng cao tư duy lý luận gắn với củng cố lập trường, kiên định mục tiêu và đấu tranh phản bác quan điểm sai trái. Xây dựng phong cách công tác thuộc IV.3; giáo dục đạo đức thuộc IV.2.',
37:'Tính khoa học yêu cầu khách quan và căn cứ xác thực. Lập trường công nhân, quán triệt đường lối Đảng là tính đảng; vận dụng thực tế liên hệ nguyên tắc lý luận – thực tiễn.',
55:'Hiệp định Giơnevơ không phải văn kiện xác lập nền tảng tư tưởng của Đảng. Trang 16–17 dẫn Cương lĩnh 1991 (bổ sung năm 2011) và Hiến pháp 1992, sửa đổi năm 2013.',
67:'Ba nội dung thuộc nguyên tắc là lập trường công nhân, đường lối của Đảng và khách quan khoa học. Xem xét theo trình tự phát triển thuộc nhóm phương pháp và quan điểm lịch sử.',
71:'Lôgíc nghiên cứu tổng quát, tìm bản chất và khái quát thành lý luận. Lịch sử khảo sát quá trình diễn biến; phân tích văn bản và liên ngành có chức năng nghiên cứu khác.',
75:'Lòng tự hào dân tộc, tự lực tự cường, hướng thiện và tránh cái xấu thuộc IV.2. Phong cách diễn đạt thuộc IV.3 và phương pháp nghiên cứu thuộc III.',
81:'Hai mặt của đối tượng là hệ thống quan điểm và sự hiện thực hóa của nó. Cơ sở phương pháp luận được trình bày riêng trong Mục III.1, không phải một mặt của đối tượng nghiên cứu.',
89:'Ba nội hàm là bản chất và nội dung, cơ sở hình thành, ý nghĩa và giá trị. Quá trình hình thành và phát triển là nội dung Chương II, không phải một trong ba nội hàm.'
}
def load(md):
    chunks=re.split(r'^### Câu (\d+)\s*$',md,flags=re.M)
    assert [int(n) for n in chunks[1::2]]==list(range(1,101))
    questions=[]
    rng=random.Random(20261216)
    desired=[a for a in range(4) for _ in range(25)]
    rng.shuffle(desired)
    for raw,block in zip(chunks[1::2],chunks[2::2]):
        n=int(raw)
        block=block.strip()
        prefix=re.split(r'^\* \*\*Đáp án đúng:',block,maxsplit=1,flags=re.M)[0]
        opts=re.findall(r'^([A-D])\.\s*(.+)$',prefix,flags=re.M)
        assert [a for a,_ in opts]==list('ABCD'),n
        options=[clean(o) for _,o in opts]
        q=clean(re.split(r'^A\.\s*',prefix,maxsplit=1,flags=re.M)[0])
        answer=ord(re.search(r'Đáp án đúng:\*\*\s*\*\*([A-D])',block).group(1))-65
        ex=clean(re.search(r'\*\*Giải thích chi tiết:\*\*\s*(.*)',block).group(1))
        k=topic_for[n]
        title,section,slides,trap=topics[k]
        patch=fix.get(n,{})
        q=patch.get('question',q);options=patch.get('options',distractors.get(n,options));ex=patch.get('explanation',label_free.get(n,ex))
        section,slides=source_overrides.get(n,(section,slides))
        # The lecture's history slides only cover the farewell speech, VII and UNESCO.
        if k=='history' and n not in source_overrides:slides=None
        source='Giáo trình Tư tưởng Hồ Chí Minh (2021), Chương 1, Mục '+section+' (số trang in trên sách).'
        if slides: source+=' Bài giảng PowerPoint: slide '+slides+' (đánh số từ trang bìa).'
        analysis=analysis_specific.get(n, ['']*4)
        # For others the source's detailed explanation is retained. Do not invent per-option evidence.
        order=[i for i in range(4) if i!=answer];rng.shuffle(order);order.insert(desired[n-1],answer)
        assert len(set(options))==4,(n,options)
        questions.append(dict(id=f'C1-Q{n:03}',chapter=1,question=q,options=[options[i] for i in order],answer='ABCD'[desired[n-1]],difficulty=levels[n],topic=title,explanation=ex,analysis=[analysis[i] for i in order],source=source,trap=trap,takeaway=trap,knowledgeIds=['C1-'+k],published=True))
    return questions

if __name__=='__main__':
    questions=load(Path(sys.argv[1]).read_text())
    output=Path(sys.argv[2]);output.write_text(json.dumps({'questions':questions},ensure_ascii=False,indent=2)+'\n')
    print('Question count:',len(questions))
    print('Answer balance:',collections.Counter(q['answer'] for q in questions))
    print('Levels:',collections.Counter(q['difficulty'] for q in questions))
    print('Topics:',collections.Counter(q['topic'] for q in questions))
