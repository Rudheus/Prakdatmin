from app import app, render_template, request
import json

@app.route("/")
def index():
    return render_template('utama.html')

@app.route('/hitung', methods=['POST'])
def hitung():
    # Mengambil data pemesan dan data keranjang dalam format JSON
    pemesan = request.form.get('pemesan')
    cart_data = request.form.get('cartData')
    
    # Mengubah string JSON dari frontend menjadi list Python
    daftar_pesanan = json.loads(cart_data)
    
    total_keseluruhan = 0
    for item in daftar_pesanan:
        total_keseluruhan += int(item['subtotal'])
    
    # Mengirim data ke halaman struk yang berbeda
    return render_template('struk.html', 
                           pemesan=pemesan, 
                           pesanan=daftar_pesanan, 
                           total=total_keseluruhan)