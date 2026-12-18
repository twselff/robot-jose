# Panduan Praktikum: robot-jose (akun twselff)

Laptop ini sudah dipakai untuk akun GitHub orang lain. Kunci utamanya: **jangan pakai `--global`**
untuk identitas. Pakai `--local` (khusus repo ini) supaya identitas orang lain tidak tertimpa.

## 0. Cek kondisi sekarang

```bash
git --version
git config --global --list        # lihat identitas lama (JANGAN diubah)
ls ~/.ssh                         # lihat apakah sudah ada kunci SSH akun lama
```

## 1. Salin folder proyek

Ekstrak `robot-jose.zip` ke folder yang kamu mau, lalu:

```bash
cd ~/robot-jose
```

## 2. Inisialisasi repo + identitas LOKAL (tugas 1-2)

```bash
git init -b main
git config --local user.name  "Jose"
git config --local user.email "josemnuelsnrt@gmail.com"
git config --local --list | grep user     # pastikan benar
```

Catatan: kalau commit nanti terhitung di profil GitHub kamu, email di atas harus terdaftar
di akun twselff (GitHub > Settings > Emails). Nama boleh nama lengkapmu.

## 3. Login ke GitHub tanpa menabrak akun lama

Pilih SATU cara.

### Cara A: SSH dengan kunci terpisah (paling rapi)

```bash
ssh-keygen -t ed25519 -C "josemnuelsnrt@gmail.com" -f ~/.ssh/id_ed25519_twselff
cat ~/.ssh/id_ed25519_twselff.pub     # salin, tempel di GitHub > Settings > SSH and GPG keys
```

Tambahkan ke `~/.ssh/config` (jangan hapus isi lama, tambahkan di bawahnya):

```
Host github-twselff
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_twselff
  IdentitiesOnly yes
```

Tes: `ssh -T git@github-twselff` (harus menyapa "Hi twselff!").

Remote nanti memakai host alias `github-twselff`, bukan `github.com`.

### Cara B: HTTPS + Personal Access Token

Buat token di GitHub > Settings > Developer settings > Personal access tokens (centang `repo`
dan `workflow`). Saat `git push`, username `twselff`, password = token. Kalau laptop menyimpan
kredensial akun lama, hapus dulu entri github.com dari credential manager, atau pakai
`git config --local credential.username twselff`.

## 4. Buat repo di GitHub

Di github.com (login twselff): New repository, nama `robot-jose`, kosong (tanpa README).

## 5. Commit pertama, minimal 5 dengan Conventional Commits (tugas 2-3)

Struktur dan file sudah ada. Pecah menjadi beberapa commit yang bermakna:

```bash
git add .gitignore .gitattributes
git commit -m "chore: tambah .gitignore dan .gitattributes (Git LFS)"

git add README.md hardware ros2_ws docker docs
git commit -m "docs: struktur monorepo robot jose"

git add firmware/pid.py
git commit -m "feat(fw): tambah kendali PID dasar"

git add firmware/test_pid.py
git commit -m "test(fw): unit test respon proporsional dan saturasi PID"

git add .github
git commit -m "ci: tambah workflow GitHub Actions untuk unit test"

git log --oneline --graph
```

Hubungkan ke remote lalu push:

```bash
# Cara A (SSH):
git remote add origin git@github-twselff:twselff/robot-jose.git
# Cara B (HTTPS):
# git remote add origin https://github.com/twselff/robot-jose.git

git push -u origin main
```

Buka tab Actions di GitHub, workflow `robot-ci` harus hijau.

## 6. Branch anti-windup + Pull Request (tugas 4)

```bash
git switch -c feature/anti-windup
```

Edit `firmware/pid.py`: batasi `_integral` agar tidak membengkak, misalnya tambahkan parameter
`integral_limit=50.0` dan setelah `self._integral += error * dt` tambahkan:

```python
self._integral = max(-self.integral_limit, min(self.integral_limit, self._integral))
```

Tambah test di `firmware/test_pid.py`, jalankan `cd firmware && python -m pytest`, lalu:

```bash
git add firmware
git commit -m "feat(fw): tambah anti-windup pada integrator PID"
git push -u origin feature/anti-windup
```

Di GitHub: klik "Compare & pull request" ke `main`. Isi deskripsi (masalah, solusi, hasil test).
Minta temanmu jadi reviewer (Settings > Collaborators, atau repo dibuat publik), lalu ia
memberi Approve. Tunggu CI hijau, lalu Merge.

Opsional sesuai modul: Settings > Branches > Branch protection rule untuk `main`
(wajib PR, minimal 1 approval, wajib CI lulus).

## 7. Tag v0.1.0 dan release notes (tugas 6)

```bash
git switch main
git pull
git tag -a v0.1.0 -m "Rilis pertama: PID dengan anti-windup"
git push origin v0.1.0
```

Di GitHub: Releases > Draft a new release, pilih tag `v0.1.0`, tulis release notes singkat:

```
## v0.1.0
- feat: kendali PID dasar dengan saturasi keluaran
- feat: anti-windup pada integrator
- test: unit test PID
- ci: workflow GitHub Actions
```

## Checklist pengumpulan

- [ ] git terpasang, identitas `--local` benar
- [ ] repo `robot-jose` dengan struktur monorepo + .gitignore + .gitattributes
- [ ] minimal 5 commit Conventional Commits
- [ ] branch `feature/anti-windup`, PR, review teman
- [ ] workflow CI dengan unit test, status hijau di PR
- [ ] tag `v0.1.0` + release notes

## Masalah umum

- **Push ditolak (permission denied)**: akun lama yang dipakai. Cek `git remote -v` dan pastikan
  host alias / token milik twselff.
- **Commit tidak muncul di profil**: email commit belum terdaftar di akun twselff.
- **Identitas salah di commit**: `git commit --amend --reset-author` untuk commit terakhir.
