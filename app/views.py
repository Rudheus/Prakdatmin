from app import app, render_template, request

@app.route("/")
def index():
    return render_template('utama.html')

@app.route('/hitung', methods=['POST'])
def hitung():
    # Mengambil data dari form sesuai struktur baru
    pemesan = request.form['pemesan'] 
    
    # Logika Makanan
    namaMakanan = request.form['namaMakanan']
    hargaMakanan = int(request.form['hargaMakanan'] or 0)
    jumlahMakanan = int(request.form['jumlahMakanan'] or 0)
    
    # Logika Minuman (Tambahan baru)
    namaMinuman = request.form['namaMinuman']
    hargaMinuman = int(request.form['hargaMinuman'] or 0)
    jumlahMinuman = int(request.form['jumlahMinuman'] or 0)

    # Perhitungan Total
    totalMakanan = hargaMakanan * jumlahMakanan
    totalMinuman = hargaMinuman * jumlahMinuman
    totalKeseluruhan = totalMakanan + totalMinuman

    # Melempar ke halaman 'struk.html' (Halaman Berbeda)
    return render_template('struk.html', 
                           pemesan=pemesan, 
                           namaMakanan=namaMakanan, 
                           hargaMakanan=hargaMakanan, 
                           jumlahMakanan=jumlahMakanan,
                           namaMinuman=namaMinuman,
                           hargaMinuman=hargaMinuman,
                           jumlahMinuman=jumlahMinuman,
                           totalHarga=totalKeseluruhan)