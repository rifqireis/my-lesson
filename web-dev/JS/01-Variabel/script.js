// ==========================================
// MATERI: Variabel JavaScript (let, var, const)
// ==========================================
// JavaScript punya tiga cara mendeklarasikan variabel:
// - let   : block-scoped (hanya hidup dalam blok {} tempat ia dideklarasikan)
// - var   : function-scoped (hidup di seluruh fungsi, bisa re-declare → hindari!)
// - const : seperti let tapi nilainya tidak bisa diubah setelah ditetapkan


// --- let: scope terbatas pada blok {} ---
let angkaSpesial = 3;
console.log(angkaSpesial);  // Output: 3

{
    let angkaSpesial = 7;   // ini BERBEDA dengan angkaSpesial di atas (scope beda)
    console.log(angkaSpesial);  // Output: 7
}
console.log(angkaSpesial);  // Output: 3 (tidak berubah, scope di luar blok)


// --- var: scope lebih luas, bisa terjadi bug tersembunyi ---
var university = "UNIB";

{
    var university = "UNIHAZ";  // var MENIMPA variabel di luar blok!
    console.log(university);    // Output: UNIHAZ
}
console.log(university);        // Output: UNIHAZ (var tidak hormat batas blok)


// --- tanpa keyword: otomatis menjadi var global (hindari!) ---
myWife = "Hinata";  // implicit global → rawan bug, hindari penggunaan ini
console.log(myWife);  // Output: Hinata


// ==========================================
// KESIMPULAN
// ==========================================
// - let   : RECOMMENDED. Block-scoped, tidak bisa re-declare di scope yang sama.
// - const : RECOMMENDED untuk nilai yang tidak berubah. Block-scoped.
// - var   : HINDARI. Function-scoped dan bisa di-redeclare → rawan bug.
// - Tanpa keyword (implicit): JANGAN. Menciptakan variabel global → berbahaya.
//
// Aturan praktis:
// * Pakai const jika nilai tidak akan diubah.
// * Pakai let jika nilai perlu diubah.
// * Jangan pakai var.