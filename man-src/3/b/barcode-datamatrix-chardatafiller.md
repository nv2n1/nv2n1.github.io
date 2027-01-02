---
title: "Barcode::DataMatrix::CharDataFiller(3)"
name: "barcode-datamatrix-chardatafiller"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-datamatrix-chardatafiller/"
description: "Barcode::DataMatrix::CharDataFiller – Handle filling character data within the data matrix array."
---

<p>Barcode::DataMatrix::CharDataFiller – Handle filling character data within the data matrix array.</p> <h2>DESCRIPTION</h2>
<p>The documentation for the methods in this class has been adapted from the comments in &lt;https://github.com/itext/itextpdf/blob/master/itext/src/main/java/com/itextpdf/text/pdf/BarcodeDatamatrix.java&gt;.</p> <h3>new</h3>
<p>Construct a &quot;Barcode::DataMatrix::CharDataFiller&quot; object.</p> <h3>module (i, j, k, l)</h3>
<p>Places &quot;chr+bit&quot; with the appropriate wrapping within the array.</p> <h3>utah (i, j, k)</h3>
<p>Places the 8 bits of a utah-shaped symbol character.</p> <h3>corner1 (i)</h3>
<p>Places 8 bits of the first of the four special corner cases.</p> <h3>corner2 (i)</h3>
<p>Places 8 bits of the second of the four special corner cases.</p> <h3>corner3 (i)</h3>
<p>Places 8 bits of the third of the four special corner cases.</p> <h3>corner4 (i)</h3>
<p>Places 8 bits of the fourth of the four special corner cases.</p> <h3>fill</h3>
<p>Fills an nrow x ncol array with appropriate values.</p>
