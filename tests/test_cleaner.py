from attendance_cleaner import clean_rows, normalize_phone
def test_phone(): assert normalize_phone("+92 371 5771716") == "03715771716"
def test_dedupe(): assert len(clean_rows([{"name":" Ali ","email":"A@x.com","whatsapp":"03001234567"},{"name":"Ali","email":"a@x.com","whatsapp":"03001234567"}])) == 1
