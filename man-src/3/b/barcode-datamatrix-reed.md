---
title: "Barcode::DataMatrix::Reed(3)"
name: "barcode-datamatrix-reed"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-datamatrix-reed/"
description: "Barcode::DataMatrix::Reed – Renamed version of Algorithm::DataMatrix::Reed"
---

<p>Barcode::DataMatrix::Reed – Renamed version of Algorithm::DataMatrix::Reed</p> <h2>DESCRIPTION</h2>
<p>This is just a renamed version of Algorithm::DataMatrix::Reed by Mons Anderson from http://code.google.com/p/perl-ex/</p>
<p>For a rough explanation of the structure of this code, see &lt;https://en.wikiversity.org/wiki/Reed%E2%80%93Solomon_codes_for_coders#Reed.E2.80.93Solomon_codes&gt;. Note that the link is not the basis of the implementation (this is unknown), however it helps explain how Reed-Solomon encoding is implemented and hence how the code below works.</p> <h3>DEBUG</h3>
<p>Control whether or not debugging output is printed.</p> <h3>mult (x, y)</h3>
<p>Multiply two Galois field element values and return the result.</p> <h3>encode (ai, j)</h3>
<p>Encode the message array and return it.</p>
