from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# =========================
# KONEKSI MONGODB
# =========================
client = MongoClient("mongodb://localhost:27017/")

# DATABASE
db = client["akademik"]

# COLLECTION
mahasiswa_collection = db["mahasiswa"]
dosen_collection = db["dosen"]
matakuliah_collection = db["matakuliah"]
kelas_collection = db["kelas"]
jadwal_collection = db["jadwal"]

# =========================
# HALAMAN UTAMA
# =========================
@app.route('/')
def index():

    mahasiswa = mahasiswa_collection.find()
    dosen = dosen_collection.find()
    matakuliah = matakuliah_collection.find()
    kelas = kelas_collection.find()
    jadwal = jadwal_collection.find()

    return render_template(
        'index.html',
        mahasiswa=mahasiswa,
        dosen=dosen,
        matakuliah=matakuliah,
        kelas=kelas,
        jadwal=jadwal
    )

# =========================
# TAMBAH MAHASISWA
# =========================
@app.route('/tambah_mahasiswa', methods=['POST'])
def tambah_mahasiswa():

    mahasiswa_collection.insert_one({
        'nim': request.form['nim'],
        'nama': request.form['nama'],
        'jurusan': request.form['jurusan'],
        'semester': request.form['semester']
    })

    return redirect('/')

# =========================
# HAPUS MAHASISWA
# =========================
@app.route('/hapus_mahasiswa/<id>')
def hapus_mahasiswa(id):

    mahasiswa_collection.delete_one({
        '_id': ObjectId(id)
    })

    return redirect('/')

# =========================
# TAMBAH DOSEN
# =========================
@app.route('/tambah_dosen', methods=['POST'])
def tambah_dosen():

    dosen_collection.insert_one({
        'nidn': request.form['nidn'],
        'nama': request.form['nama'],
        'matakuliah': request.form['matakuliah']
    })

    return redirect('/')

# =========================
# HAPUS DOSEN
# =========================
@app.route('/hapus_dosen/<id>')
def hapus_dosen(id):

    dosen_collection.delete_one({
        '_id': ObjectId(id)
    })

    return redirect('/')

# =========================
# TAMBAH MATAKULIAH
# =========================
@app.route('/tambah_matakuliah', methods=['POST'])
def tambah_matakuliah():

    matakuliah_collection.insert_one({
        'kode_matkul': request.form['kode_matkul'],
        'nama_matkul': request.form['nama_matkul'],
        'sks': request.form['sks']
    })

    return redirect('/')

# =========================
# HAPUS MATAKULIAH
# =========================
@app.route('/hapus_matakuliah/<id>')
def hapus_matakuliah(id):

    matakuliah_collection.delete_one({
        '_id': ObjectId(id)
    })

    return redirect('/')

# =========================
# TAMBAH KELAS
# =========================
@app.route('/tambah_kelas', methods=['POST'])
def tambah_kelas():

    kelas_collection.insert_one({
        'kode_kelas': request.form['kode_kelas'],
        'nama_kelas': request.form['nama_kelas']
    })

    return redirect('/')

# =========================
# HAPUS KELAS
# =========================
@app.route('/hapus_kelas/<id>')
def hapus_kelas(id):

    kelas_collection.delete_one({
        '_id': ObjectId(id)
    })

    return redirect('/')

# =========================
# TAMBAH JADWAL
# =========================
@app.route('/tambah_jadwal', methods=['POST'])
def tambah_jadwal():

    jadwal_collection.insert_one({
        'hari': request.form['hari'],
        'matakuliah': request.form['matakuliah'],
        'jam': request.form['jam']
    })

    return redirect('/')

# =========================
# HAPUS JADWAL
# =========================
@app.route('/hapus_jadwal/<id>')
def hapus_jadwal(id):

    jadwal_collection.delete_one({
        '_id': ObjectId(id)
    })

    return redirect('/')

# =========================
# RUN FLASK
# =========================
if __name__ == '__main__':
    app.run(debug=True)