import os
import json
import time
import threading
from telegram import Update
from telegram import ReplyKeyboardMarkup
from telegram import InlineKeyboardMarkup
from telegram import InlineKeyboardButton
from telegram.ext import Application
from telegram.ext import CommandHandler
from telegram.ext import MessageHandler
from telegram.ext import CallbackQueryHandler
from telegram.ext import filters
from telegram.ext import ContextTypes
TOKEN = "9142273612:AAFmPCIvzHd_WscUCOgfDgLwZQF-MIDzpH0"
ADMIN_ID = 5568211472
CHANNEL_ID = "@Zuwd23"
CHANNEL_LINK = "https://t.me/Zuwd23"
CHANNEL2_ID = "@diskusiZu_23"
CHANNEL2_LINK = "https://t.me/diskusiZu_23"
WD_AKTIF = True
QRIS_NAMA = "Zixcy, Mainan"
QRIS_NMID = "ID1025432465405"
REF_BONUS = 300
users = {}
tugas_list = []
menunggu = {}
angpao_aktif = {}
def save_data():
    try:
        d = {}
        d["users"] = users
        d["tugas"] = tugas_list
        d["angpao"] = angpao_aktif
        d["wd"] = WD_AKTIF
        json.dump(d, open("data.json", "w"))
    except:
        pass
def load_data():
    global WD_AKTIF
    if os.path.exists("data.json"):
        try:
            d = json.load(open("data.json"))
            users.update(d.get("users", {}))
            tugas_list.extend(d.get("tugas", []))
            angpao_aktif.update(d.get("angpao", {}))
            WD_AKTIF = d.get("wd", True)
        except:
            pass
load_data()
def cari_qr():
    for n in ["qr.jpg", "qr.png"]:
        if os.path.exists(n):
            return n
    p = "/storage/emulated/0/Pictures/DANA/qris.jpg"
    if os.path.exists(p):
        return p
    return None
    p = "/storage/emulated/0/Pictures/DANA/qris.jpg"
    if os.path.exists(p):
        return p
    return None
HARGA = {}
HARGA["tiktok"] = []
HARGA["tiktok"].append(("Like - Rp100", 100))
HARGA["tiktok"].append(("Share - Rp100", 100))
HARGA["tiktok"].append(("Favorite - Rp300", 300))
HARGA["tiktok"].append(("Komentar - Rp450", 450))
HARGA["tiktok"].append(("Follow - Rp700", 700))
HARGA["ig"] = []
HARGA["ig"].append(("Like - Rp250", 250))
HARGA["ig"].append(("Share - Rp250", 250))
HARGA["ig"].append(("Posting - Rp450", 450))
HARGA["ig"].append(("Komentar - Rp600", 600))
HARGA["ig"].append(("Follow - Rp950", 950))
HARGA["tele"] = []
HARGA["tele"].append(("Bebas Link - Rp600", 600))
HARGA["tele"].append(("Channel - Rp450", 450))
HARGA["tele"].append(("Group - Rp450", 450))
HARGA["wa"] = []
HARGA["wa"].append(("Bebas Link - Rp650", 650))
HARGA["wa"].append(("Channel - Rp500", 500))
HARGA["wa"].append(("Group - Rp500", 500))
HARGA["wa"].append(("Chat - Rp950", 950))
NAMA_KAT = {}
NAMA_KAT["tiktok"] = "TikTok"
NAMA_KAT["ig"] = "Instagram"
NAMA_KAT["tele"] = "Telegram"
NAMA_KAT["wa"] = "WhatsApp"
def keyboard_utama():
    k = []
    k.append(["⚡ AMBIL TUGAS"])
    k.append(["💎 BUAT TUGAS"])
    k.append(["🎁 REDEEM", "💰 DOMPET"])
    k.append(["💳 DEPOSIT", "🌟 REFERRAL"])
    k.append(["🧾 RIWAYAT", "📁 TUGAS SAYA"])
    k.append(["🧧 ANGPAO", "ℹ️ TENTANG"])
    k.append(["🏆 LEADERBOARD"])
    return ReplyKeyboardMarkup(k, resize_keyboard=True)
def get_user(uid):
    if uid not in users:
        u = {}
        u["saldo"] = 0
        u["total_deposit"] = 0
        u["voucher"] = []
        u["riwayat"] = []
        u["referral"] = 0
        u["selesai"] = 0
        u["dibuat"] = 0
        u["reject"] = 0
        u["blokir"] = 0
        u["tugas_hari"] = 0
        u["sudah_ref"] = False
        users[uid] = u
    return users[uid]
def header(j):
    a = "✦ ╭─「" + j + "」─╮ ✦\n"
    b = "◆━━━━━━━━━━◆\n\n"
    return a + b
def stat(u):
    s = "💰 Saldo: Rp" + str(u["saldo"]) + "\n"
    s += "✅ Selesai: " + str(u["selesai"]) + "\n"
    s += "📩 Dibuat: " + str(u["dibuat"]) + "\n"
    s += "⚠️ Reject: " + str(u["reject"]) + "/5\n\n"
    return s
def cek_blokir(u):
    return time.time() < u["blokir"]
async def cek_ch(bot, uid):
    for ch in [CHANNEL_ID, CHANNEL2_ID]:
        try:
            m = await bot.get_chat_member(ch, uid)
            if m.status in ["left", "kicked"]:
                return False
        except:
            return False
    return True
def tombol_join():
    b = []
    b.append([InlineKeyboardButton("📢 GABUNG CHANNEL", url=CHANNEL_LINK)])
    b.append([InlineKeyboardButton("💬 GABUNG DISKUSI", url=CHANNEL2_LINK)])
    b.append([InlineKeyboardButton("✅ SUDAH GABUNG", callback_data="cek_join")])
    return InlineKeyboardMarkup(b)
TENTANG = "✦ Platform tugas zuXcuan ✦\n"
TENTANG += "🎵 TikTok | 📸 Instagram\n"
TENTANG += "✈️ Telegram | 💬 WhatsApp\n"
TENTANG += "✅ Kerjakan tugas, dapat saldo\n"
TENTANG += "💸 Referral Rp300/teman\n"
TENTANG += "🔥 Deposit bonus 2%\n"
TENTANG += "🎫 Voucher bonus 2%\n"
TENTANG += "🏆 Leaderboard = Tugas terbanyak\n"
TENTANG += "💳 WD min 10k maks 50k\n"
TENTANG += "⚠️ Reject 5x blokir 24 jam"
async def bc_tugas(bot, tugas, cat):
    t = header("📣 TUGAS BARU TERSEDIA")
    t += "├ Kategori: " + tugas["nama"] + "\n"
    t += "├ Bayaran: Rp" + str(tugas["harga"]) + "\n"
    t += "└ Slot: " + str(tugas["slot"]) + "\n\n"
    t += "🔗 Link:\n" + tugas["link"] + "\n"
    t += "📝 Catatan: " + cat + "\n\n"
    t += "👇 Ketuk tombol di bawah!"
    b = []
    cb = "ambil_" + str(tugas["id"])
    b.append([InlineKeyboardButton("⚡ AMBIL TUGAS INI", callback_data=cb)])
    tm = InlineKeyboardMarkup(b)
    for uid_t in list(users.keys()):
        try:
            await bot.send_message(int(uid_t), t, reply_markup=tm)
        except:
            pass
    try:
        await bot.send_message(CHANNEL_ID, t, reply_markup=tm)
    except:
        pass
async def bc_wd(bot, uid, nom, det):
    t = "✅ WD BERHASIL!\n\n"
    t += "👤 ID: " + str(uid) + "\n"
    t += "💰 Jumlah: Rp" + str(nom) + "\n"
    t += "📱 Tujuan: " + det + "\n"
    t += "Terima kasih zuXcuan! 🎉"
    for ch in [CHANNEL_ID, CHANNEL2_ID]:
        try:
            await bot.send_message(ch, t)
        except:
            pass
async def start(update, context):
    uid = update.effective_user.id
    user = get_user(uid)
    menunggu.pop(uid, None)
    context.user_data.clear()
    if context.args:
        if context.args[0].isdigit():
            ref = int(context.args[0])
            if ref != uid and ref in users:
                if not user["sudah_ref"]:
                    user["sudah_ref"] = True
                    users[ref]["referral"] += 1
                    users[ref]["saldo"] += REF_BONUS
                    save_data()
                    msg = "🎉 Teman baru gabung! +Rp300"
                    try:
                        await context.bot.send_message(ref, msg)
                    except:
                        pass
    if cek_blokir(user):
        await update.message.reply_text("🚫 Akun kamu diblokir 24 jam.")
        return
    if not await cek_ch(context.bot, uid):
        t = header("🔒 WAJIB GABUNG 2 CHANNEL")
        t += "Gabung keduanya dulu!\n\n"
        t += "1. 📢 GABUNG @Zuwd23\n"
        t += "2. 💬 GABUNG GB DISKUSI\n"
        t += "3. Tekan ✅ SUDAH GABUNG"
        await update.message.reply_text(t, reply_markup=tombol_join())
        return
    nama = update.effective_user.first_name or "User"
    uname = update.effective_user.username
    if uname:
        uname = "@" + uname
    else:
        uname = "-"
    p = header("👤 AKUN SAYA")
    p += "├ Nama: " + nama + "\n"
    p += "├ ID: " + str(uid) + "\n"
    p += "└ Username: " + uname + "\n\n"
    p += "💰 Saldo: Rp" + str(user["saldo"]) + "\n"
    p += "├ ✅ Tugas Selesai: " + str(user["selesai"]) + "\n"
    p += "├ 📩 Tugas Dibuat: " + str(user["dibuat"]) + "\n"
    p += "├ 💸 Total Earnings: Rp" + str(user["saldo"]) + "\n"
    p += "└ ⚠️ Reject: " + str(user["reject"]) + "/5"
    await update.message.reply_text(p, reply_markup=keyboard_utama())
async def cmd_wd(update, context):
    global WD_AKTIF
    if update.effective_user.id != ADMIN_ID:
        return
    if context.args and context.args[0] == "on":
        WD_AKTIF = True
    elif context.args and context.args[0] == "off":
        WD_AKTIF = False
    else:
        WD_AKTIF = not WD_AKTIF
    save_data()
    if WD_AKTIF:
        await update.message.reply_text("✅ WD DIAKTIFKAN")
    else:
        await update.message.reply_text("🚫 WD DINONAKTIFKAN")
async def cmd_angpao(update, context):
    if update.effective_user.id != ADMIN_ID:
        return
    try:
        total = int(context.args[0])
        orang = int(context.args[1])
    except:
        await update.message.reply_text("Cara: /angpao 50000 10")
        return
    aid = str(int(time.time()))
    angpao_aktif[aid] = {}
    angpao_aktif[aid]["orang"] = orang
    angpao_aktif[aid]["per_orang"] = total // orang
    angpao_aktif[aid]["sudah"] = []
    save_data()
    b = []
    b.append([InlineKeyboardButton("🧧 AMBIL ANGPAO", callback_data="angpao_" + aid)])
    tm = InlineKeyboardMarkup(b)
    t = "🧧 ANGPAO BARU!\n\n"
    t += "💰 Total: Rp" + str(total) + "\n"
    t += "👥 Untuk: " + str(orang) + " orang\n"
    t += "🎁 Per orang: Rp" + str(total // orang)
    for uid_t in list(users.keys()):
        try:
            await context.bot.send_message(int(uid_t), t, reply_markup=tm)
        except:
            pass
    try:
        await context.bot.send_message(CHANNEL_ID, t, reply_markup=tm)
    except:
        pass
    await update.message.reply_text("✅ Angpao disebar!")
async def handle_callback(update, context):
    q = update.callback_query
    await q.answer()
    uid = q.from_user.id
    user = get_user(uid)
    data = q.data
    if data == "cek_join":
        if not await cek_ch(context.bot, uid):
            await q.message.reply_text("❌ Belum gabung!", reply_markup=tombol_join())
            return
        await q.message.reply_text("✅ Sudah gabung! Ketik /start", reply_markup=keyboard_utama())
        return
    if data.startswith("angpao_"):
        aid = data.replace("angpao_", "")
        a = angpao_aktif.get(aid)
        if not a:
            await q.message.reply_text("❌ Angpao habis.")
            return
        if uid in a["sudah"]:
            await q.message.reply_text("❌ Sudah mengambil!")
            return
        if len(a["sudah"]) >= a["orang"]:
            await q.message.reply_text("❌ Angpao habis!")
            return
        dapat = a["per_orang"]
        user["saldo"] += dapat
        user["riwayat"].append("Angpao +" + str(dapat))
        a["sudah"].append(uid)
        save_data()
        t = "🧧 DAPAT ANGPAO! +" + str(dapat)
        await q.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if data == "buat_menu":
        b = []
        b.append([InlineKeyboardButton("🎵 TikTok", callback_data="kat_tiktok")])
        b.append([InlineKeyboardButton("📸 Instagram", callback_data="kat_ig")])
        b.append([InlineKeyboardButton("✈️ Telegram", callback_data="kat_tele")])
        b.append([InlineKeyboardButton("💬 WhatsApp", callback_data="kat_wa")])
        t = header("💬 KATEGORI Tugas")
        t += "👇 Pilih kategori:"
        await q.message.reply_text(t, reply_markup=InlineKeyboardMarkup(b))
        return
    if data.startswith("kat_"):
        kat = data.replace("kat_", "")
        b = []
        for i, item in enumerate(HARGA[kat]):
            nama = item[0]
            cb = "pilih_" + kat + "_" + str(i)
            b.append([InlineKeyboardButton(nama, callback_data=cb)])
        b.append([InlineKeyboardButton("⬅️ Kembali", callback_data="buat_menu")])
        t = header("💬 KATEGORI " + NAMA_KAT[kat])
        t += "👇 Pilih kategori:"
        await q.message.reply_text(t, reply_markup=InlineKeyboardMarkup(b))
        return
    if data.startswith("pilih_"):
        p = data.split("_")
        kat = p[1]
        idx = int(p[2])
        nama = HARGA[kat][idx][0]
        harga = HARGA[kat][idx][1]
        context.user_data["buat_harga"] = harga
        context.user_data["buat_nama"] = nama
        menunggu[uid] = "nunggu_link"
        t = "✅ Memilih: " + nama + "\n"
        t += "⌨️ Kirim LINK tugas kamu."
        await q.message.reply_text(t)
        return
    if data.startswith("ambil_"):
        tid = int(data.replace("ambil_", ""))
        tugas = None
        for t in tugas_list:
            if t["id"] == tid:
                tugas = t
        if not tugas:
            await q.message.reply_text("❌ Tugas habis.")
            return
        if uid in tugas["sudah"]:
            await q.message.reply_text("❌ Sudah mengerjakan!")
            return
        menunggu[uid] = "nunggu_bukti_" + str(tid)
        t = header("⚡ KERJAKAN TUGAS")
        t += tugas["nama"] + "\n"
        t += "Link: " + tugas["link"] + "\n"
        t += "Reward: Rp" + str(tugas["harga"]) + "\n"
        t += "Catatan: " + tugas.get("catatan", "-") + "\n\n"
        t += "Kerjakan, Screenshot, Kirim FOTO di sini"
        await q.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if data.startswith("acc_") or data.startswith("tolak_"):
        if uid != ADMIN_ID:
            await q.message.reply_text("❌ Bukan admin!")
            return
        parts = data.split("_")
        if parts[1] == "bukti":
            tid = int(parts[2])
            target = int(parts[3])
            tugas = None
            for t in tugas_list:
                if t["id"] == tid:
                    tugas = t
            tu = get_user(target)
            if parts[0] == "acc":
                tu["saldo"] += tugas["harga"]
                tu["selesai"] += 1
                tu["tugas_hari"] += 1
                tu["riwayat"].append("Tugas ACC +" + str(tugas["harga"]))
                tugas["sisa"] -= 1
                tugas["sudah"].append(target)
                save_data()
                await context.bot.send_message(target, "✅ DI-ACC! +" + str(tugas["harga"]))
                await q.message.reply_text("✅ ACC")
            else:
                tu["reject"] += 1
                save_data()
                await context.bot.send_message(target, "❌ DITOLAK! Reject: " + str(tu["reject"]))
                await q.message.reply_text("❌ TOLAK")
                if tu["reject"] >= 5:
                    tu["saldo"] = 0
                    tu["blokir"] = time.time() + 24 * 3600
                    tu["reject"] = 0
                    save_data()
                    await context.bot.send_message(target, "🚫 Reject 5x! Blokir 24 jam")
            return
        if parts[1] == "depo":
            target = int(parts[2])
            nominal = int(parts[3])
            tu = get_user(target)
            if parts[0] == "acc":
                bonus = 0
                if nominal >= 10000:
                    bonus = int(nominal * 0.02)
                tu["saldo"] += nominal + bonus
                tu["total_deposit"] += nominal
                info = ""
                if nominal >= 100000:
                    tu["voucher"].append("Voucher Bonus 2%")
                    tu["voucher"].append("Voucher Bonus 2%")
                    tu["voucher"].append("Voucher Bonus 2%")
                    info = "🎫 3x Voucher Bonus 2%!"
                elif nominal >= 10000:
                    tu["voucher"].append("Voucher Bonus 2%")
                    info = "🎫 1x Voucher Bonus 2%!"
                tu["riwayat"].append("Deposit +" + str(nominal))
                save_data()
                msg = "✅ Deposit ACC! Saldo: " + str(tu["saldo"])
                msg += "\n💰 Bonus 2%: Rp" + str(bonus)
                msg += "\n" + info
                await context.bot.send_message(target, msg)
                await q.message.reply_text("✅ Deposit ACC")
            else:
                await context.bot.send_message(target, "❌ Deposit DITOLAK.")
                await q.message.reply_text("❌ Ditolak")
            return
        if parts[1] == "wd":
            target = int(parts[2])
            nominal = int(parts[3])
            tu = get_user(target)
            if parts[0] == "acc":
                save_data()
                await context.bot.send_message(target, "✅ WD ACC! Rp" + str(nominal))
                await bc_wd(context.bot, target, nominal, "WD via zuXcuan")
                await q.message.reply_text("✅ WD ACC + Notif Channel")
            else:
                tu["saldo"] += nominal + 2000
                save_data()
                await context.bot.send_message(target, "❌ WD DITOLAK. Saldo dikembalikan.")
                await q.message.reply_text("❌ WD ditolak")
            return
    if data == "wd_mulai":
        if not WD_AKTIF:
            t = "🚫 Penarikan saldo sedang dinonaktifkan."
            await q.message.reply_text(t, reply_markup=keyboard_utama())
            return
        menunggu[uid] = "nunggu_wd"
        t = header("💰 TARIK SALDO")
        t += "Saldo: Rp" + str(user["saldo"]) + "\n"
        t += "Min 10.000 Maks 50.000 Pajak 2.000\n"
        t += "Ketik: 10000 DANA 08123456789"
        await q.message.reply_text(t, reply_markup=keyboard_utama())
        return
async def handle_teks(update, context):
    uid = update.effective_user.id
    user = get_user(uid)
    teks = (update.message.text or "").strip()
    up = teks.upper()
    if cek_blokir(user):
        await update.message.reply_text("🚫 Diblokir 24 jam.")
        return
    if update.message.photo:
        state = menunggu.get(uid, "")
        if state.startswith("nunggu_bukti_") and state != "nunggu_bukti_depo":
            tid = int(''.join(filter(str.isdigit, state)) or 0)
            tugas = {"nama": "-", "user_id": uid, "bukti": "-", "id": tid}
            for t in tugas_list:
                if t["id"] == tid:
                    tugas = t
            menunggu.pop(uid, None)
            foto = update.message.photo[-1].file_id
            b = []
            cb1 = "acc_bukti_" + str(tid) + "_" + str(uid)
            cb2 = "tolak_bukti_" + str(tid) + "_" + str(uid)
            b.append([InlineKeyboardButton("✅ ACC", callback_data=cb1)])
            b.append([InlineKeyboardButton("❌ TOLAK", callback_data=cb2)])
            cap = "📩 BUKTI\nUser: " + str(uid) + "\nTugas: " + (tugas or {"nama": "-"})["nama"]
            await context.bot.send_photo(ADMIN_ID, foto, caption=cap, reply_markup=InlineKeyboardMarkup(b))
            await update.message.reply_text("✅ Bukti terkirim! Menunggu ACC.", reply_markup=keyboard_utama())
            return
        if state == "nunggu_bukti_depo":
            nominal = context.user_data.get("depo_nominal", 0)
            menunggu.pop(uid, None)
            foto = update.message.photo[-1].file_id
            b = []
            cb1 = "acc_depo_" + str(uid) + "_" + str(nominal)
            cb2 = "tolak_depo_" + str(uid) + "_" + str(nominal)
            b.append([InlineKeyboardButton("✅ ACC DEPOSIT", callback_data=cb1)])
            b.append([InlineKeyboardButton("❌ TOLAK", callback_data=cb2)])
            cap = "💳 DEPOSIT\nUser: " + str(uid) + "\nNominal: " + str(nominal)
            await context.bot.send_photo(ADMIN_ID, foto, caption=cap, reply_markup=InlineKeyboardMarkup(b))
            await update.message.reply_text("✅ Bukti deposit terkirim!", reply_markup=keyboard_utama())
            return
        await update.message.reply_text("Kirim foto di menu yang benar.", reply_markup=keyboard_utama())
        return
    if menunggu.get(uid) == "nunggu_link":
        if "http" in teks:
            context.user_data["buat_link"] = teks
            menunggu[uid] = "nunggu_slot"
            await update.message.reply_text("✅ Link tersimpan. Ketik SLOT, contoh: 10", reply_markup=keyboard_utama())
            return
    if menunggu.get(uid) == "nunggu_slot":
        try:
            slot = int(teks)
        except:
            await update.message.reply_text("❌ Ketik angka.")
            return
        context.user_data["buat_slot"] = slot
        menunggu[uid] = "nunggu_catatan"
        t = "✅ Slot tersimpan.\n"
        t += "📝 Kirim CATATAN, contoh: min wd 5k."
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if menunggu.get(uid) == "nunggu_catatan":
        catatan = teks
        slot = context.user_data["buat_slot"]
        harga = context.user_data["buat_harga"]
        nama = context.user_data["buat_nama"]
        link = context.user_data["buat_link"]
        total = int(harga * slot * 1.05)
        if user["saldo"] < total:
            menunggu.pop(uid, None)
            await update.message.reply_text("❌ Saldo tidak cukup. Butuh Rp" + str(total), reply_markup=keyboard_utama())
            return
        user["saldo"] -= total
        user["dibuat"] += 1
        tid = len(tugas_list) + 1
        tb = {}
        tb["id"] = tid
        tb["pemilik"] = uid
        tb["nama"] = nama
        tb["harga"] = harga
        tb["link"] = link
        tb["slot"] = slot
        tb["sisa"] = slot
        tb["sudah"] = []
        tb["catatan"] = catatan
        tugas_list.append(tb)
        user["riwayat"].append("Buat Tugas -" + str(total))
        menunggu.pop(uid, None)
        save_data()
        t = header("✅ TUGAS DIBUAT")
        t += "Notif sudah dikirim ke semua user!"
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        await bc_tugas(context.bot, tb, catatan)
        return
    if teks == "💎 BUAT TUGAS":
        b = []
        b.append([InlineKeyboardButton("🎵 TikTok", callback_data="kat_tiktok")])
        b.append([InlineKeyboardButton("📸 Instagram", callback_data="kat_ig")])
        b.append([InlineKeyboardButton("✈️ Telegram", callback_data="kat_tele")])
        b.append([InlineKeyboardButton("💬 WhatsApp", callback_data="kat_wa")])
        await update.message.reply_text(stat(user), reply_markup=keyboard_utama())
        t = header("💬 KATEGORI Tugas")
        t += "👇 Pilih kategori:"
        await update.message.reply_text(t, reply_markup=InlineKeyboardMarkup(b))
        return
    if "AMBIL TUGAS" in up:
        tersedia = []
        for t in tugas_list:
            if t["sisa"] > 0 and uid not in t["sudah"]:
                tersedia.append(t)
        if not tersedia:
            t = header("⚡ AMBIL TUGAS")
            t += "Belum ada tugas."
            await update.message.reply_text(t, reply_markup=keyboard_utama())
            return
        b = []
        for t in tersedia[:10]:
            label = t["nama"] + " - Rp" + str(t["harga"])
            cb = "ambil_" + str(t["id"])
            b.append([InlineKeyboardButton(label, callback_data=cb)])
        t = header("⚡ AMBIL TUGAS")
        t += "Pilih tugas:"
        await update.message.reply_text(t, reply_markup=InlineKeyboardMarkup(b))
        return
    if teks == "💳 DEPOSIT":
        menunggu[uid] = "nunggu_nominal_depo"
        t = header("💳 DEPOSIT SALDO")
        t += "💰 Saldo: Rp" + str(user["saldo"]) + "\n\n"
        t += "🏦 QRIS a.n " + QRIS_NAMA + "\n"
        t += "🆔 NMID: " + QRIS_NMID + "\n\n"
        t += "🔥 EVENT Bonus 2%!\n"
        t += "Ketik nominal, contoh: 50000"
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        qr = cari_qr()
        if qr:
            cap = "📷 SCAN QRIS UNTUK BAYAR\n"
            cap += "🏦 a.n Zixcy, Mainan"
            await update.message.reply_photo(open(qr, "rb"), caption=cap)
        else:
            await update.message.reply_text("⚠️ QR belum terpasang. Hubungi admin.")
        return
    if menunggu.get(uid) == "nunggu_nominal_depo":
        try:
            nominal = int(teks)
        except:
            await update.message.reply_text("❌ Ketik angka.")
            return
        context.user_data["depo_nominal"] = nominal
        menunggu[uid] = "nunggu_bukti_depo"
        t = "Nominal: Rp" + str(nominal) + "\n"
        t += "📷 Kirim FOTO bukti transfer."
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if "REDEEM" in up:
        if not user["voucher"]:
            t = header("🎁 REDEEM")
            t += "Belum ada voucher.\n\n"
            t += "Cara dapat Voucher 2%:\n"
            t += "• Deposit 10k = 1x Voucher\n"
            t += "• Deposit 50k = 1x Voucher\n"
            t += "• Deposit 100k = 3x Voucher"
            await update.message.reply_text(t, reply_markup=keyboard_utama())
            return
        menunggu[uid] = "nunggu_redeem"
        daftar = ""
        for i, v in enumerate(user["voucher"]):
            daftar += str(i + 1) + ". " + v + "\n"
        t = header("🎁 REDEEM")
        t += daftar + "\nKetik angka, contoh: 1"
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if menunggu.get(uid) == "nunggu_redeem":
        menunggu.pop(uid, None)
        try:
            v = user["voucher"].pop(int(teks.strip()) - 1)
            bonus_v = int(user["total_deposit"] * 0.02)
            if bonus_v < 200:
                bonus_v = 200
            user["saldo"] += bonus_v
            user["riwayat"].append("Voucher 2% +" + str(bonus_v))
            save_data()
            t = "✅ " + v + " diklaim!\n"
            t += "💰 Bonus Voucher 2%: +" + str(bonus_v)
            await update.message.reply_text(t, reply_markup=keyboard_utama())
        except:
            await update.message.reply_text("❌ Angka salah.", reply_markup=keyboard_utama())
        return
    if teks == "💰 DOMPET":
        st = "✅ WD BUKA (Min 10k)" if WD_AKTIF else "🚫 WD TUTUP"
        b = []
        b.append([InlineKeyboardButton("💸 TARIK SALDO (WD)", callback_data="wd_mulai")])
        t = header("💰 DOMPET")
        t += stat(user)
        t += "Status: " + st + "\n"
        t += "🎫 Voucher: " + str(len(user["voucher"])) + "\n"
        t += "👥 Referral: " + str(user["referral"])
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        await update.message.reply_text("👇 Tekan untuk WD:", reply_markup=InlineKeyboardMarkup(b))
        return
    if menunggu.get(uid) == "nunggu_wd":
        menunggu.pop(uid, None)
        try:
            nominal = int(teks.split()[0])
        except:
            await update.message.reply_text("❌ Format: 10000 DANA 08123456789")
            return
        if user["tugas_hari"] < 15:
            await update.message.reply_text("❌ Tugas hari ini kurang. Minimal 15.", reply_markup=keyboard_utama())
            return
        if user["referral"] < 1:
            await update.message.reply_text("❌ Undang 1 teman dulu.", reply_markup=keyboard_utama())
            return
        if nominal < 10000 or nominal > 50000:
            await update.message.reply_text("❌ Min 10k Maks 50k.", reply_markup=keyboard_utama())
            return
        if nominal + 2000 > user["saldo"]:
            await update.message.reply_text("❌ Saldo tidak cukup.", reply_markup=keyboard_utama())
            return
        user["saldo"] -= nominal + 2000
        user["riwayat"].append("WD -" + str(nominal))
        save_data()
        b = []
        cb1 = "acc_wd_" + str(uid) + "_" + str(nominal)
        cb2 = "tolak_wd_" + str(uid) + "_" + str(nominal)
        b.append([InlineKeyboardButton("✅ ACC WD", callback_data=cb1)])
        b.append([InlineKeyboardButton("❌ TOLAK WD", callback_data=cb2)])
        msg = "💸 WD\nUser: " + str(uid) + "\nNominal: " + str(nominal) + "\nDetail: " + teks
        await context.bot.send_message(ADMIN_ID, msg, reply_markup=InlineKeyboardMarkup(b))
        t = header("✅ WD DIAJUKAN")
        t += "💰 Rp" + str(nominal) + " (Pajak 2.000)\n"
        t += "⏳ Status: MENUNGGU ACC ADMIN"
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if "ANGPAO" in up:
        ada = []
        for aid, a in angpao_aktif.items():
            if len(a["sudah"]) < a["orang"]:
                ada.append((aid, a))
        if not ada:
            t = header("🧧 ANGPAO")
            t += "Belum ada angpao."
            await update.message.reply_text(t, reply_markup=keyboard_utama())
            return
        for aid, a in ada:
            b = []
            b.append([InlineKeyboardButton("🧧 AMBIL ANGPAO", callback_data="angpao_" + aid)])
            t = "🧧 ANGPAO! Rp" + str(a["per_orang"])
            await update.message.reply_text(t, reply_markup=InlineKeyboardMarkup(b))
        return
    if "REFERRAL" in up:
        t = header("🌟 REFERRAL")
        t += "Link kamu:\n"
        t += "https://t.me/zuXcuanbot?start=" + str(uid) + "\n\n"
        t += "💰 Rp300/teman + Komisi 20%\n"
        t += "👥 Total: " + str(user["referral"]) + " teman"
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if "RIWAYAT" in up:
        isi = "\n".join(user["riwayat"][-15:])
        if not isi:
            isi = "Kosong."
        t = header("🧾 RIWAYAT")
        t += isi
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if "TUGAS SAYA" in up:
        punya = []
        for t in tugas_list:
            if t["pemilik"] == uid:
                punya.append(t)
        if not punya:
            t = header("📁 TUGAS SAYA")
            t += "Belum membuat tugas."
            await update.message.reply_text(t, reply_markup=keyboard_utama())
            return
        isi = ""
        for t in punya:
            isi += t["nama"] + " Sisa " + str(t["sisa"]) + "/" + str(t["slot"]) + "\n"
        t = header("📁 TUGAS SAYA")
        t += isi
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if "TENTANG" in up:
        t = header("ℹ️ TENTANG zuXcuan")
        t += TENTANG
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    if "LEADERBOARD" in up:
        rank = sorted(users.items(), key=lambda x: x[1]["selesai"], reverse=True)[:10]
        isi = ""
        for i, item in enumerate(rank):
            isi += str(i + 1) + ". ID " + str(item[0])
            isi += " - " + str(item[1]["selesai"]) + " tugas"
            isi += " - Rp" + str(item[1]["saldo"]) + "\n"
        if not isi:
            isi = "Kosong."
        t = header("🏆 LEADERBOARD")
        t += "Urut Tugas Terbanyak (Otomatis)\n\n"
        t += isi
        t += "\nPosisi kamu: "
        ids = [k for k, v in rank]
        if uid in ids:
            t += "#" + str(ids.index(uid) + 1)
        else:
            t += "-"
        await update.message.reply_text(t, reply_markup=keyboard_utama())
        return
    await update.message.reply_text("Pilih menu:", reply_markup=keyboard_utama())
def main():
    def auto_save():
        while True:
            time.sleep(30)
            save_data()
    threading.Thread(target=auto_save, daemon=True).start()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("wd_on", cmd_wd))
    app.add_handler(CommandHandler("wd_off", cmd_wd))
    app.add_handler(CommandHandler("angpao", cmd_angpao))
    app.add_handler(CallbackQueryHandler(handle_callback))
    app.add_handler(MessageHandler(filters.TEXT | filters.PHOTO, handle_teks))
    print("Bot jalan...")
    app.run_polling()
if __name__ == "__main__":
    main()
