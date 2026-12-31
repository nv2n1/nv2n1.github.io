---

title: "dmtxwrite(1)"
name: "dmtxwrite"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmtxwrite/"
description: "dmtxwrite – create Data Matrix barcodes"
---

<p>dmtxwrite – create Data Matrix barcodes</p> <h2>SYNOPSIS</h2>
<pre><code>dmtxwrite [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>dmtxwrite</b> encodes data from a file or standard input, and writes the resulting ECC200 Data Matrix barcode as an image.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--codewords</b></dt> 
<dd>Print codeword listing instead of creating barcode.</dd> 
<dt><b>-d</b>, <b>--module</b>=<i>N</i></dt> 
<dd>Module size in pixels.</dd> 
<dt><b>-m</b>, <b>--margin</b>=<i>N</i></dt> 
<dd>Margin size in pixels.</dd> 
<dt><b>-e</b>, <b>--encoding</b>=[bfactxe8]</dt> 
<dd>Encodation scheme. <br/> b = Best optimized best possible optimization (beta) <br/> f = Fast optimized basic optimization (not implemented) <br/> a = ASCII [default] ASCII standard &amp; extended <br/> c = C40 digits and uppercase <br/> t = Text digits and lowercase <br/> x = X12 ANSI X12 EDI <br/> e = EDIFACT ASCII values 32-94 <br/> 8 = Base 256 all byte values 0-255</dd> 
<dt><b>-f</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>Output image format (PNG [default], TIF, GIF, PDF, etc...).</dd> 
<dt><b>-l</b>, <b>--list-formats</b></dt> 
<dd>List available image formats.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>Barcode output filename. Default is standard output.</dd> 
<dt><b>-p</b>, <b>--preview</b></dt> 
<dd>Print ASCII art preview to standard output.</dd> 
<dt><b>-r</b>, <b>--resolution</b>=<i>N</i></dt> 
<dd>Set image print resolution (dpi).</dd> 
<dt><b>-s</b>, <b>--symbol-size</b>=[sr|RxC] (default &quot;s&quot;)</dt> 
<dd>Automatic symbol size options: <br/> s = Auto square r = Auto rectangle <br/> Manual symbol size options for square symbols: <br/> 10x10 12x12 14x14 16x16 18x18 20x20 <br/> 22x22 24x24 26x26 32x32 36x36 40x40 <br/> 44x44 48x48 52x52 64x64 72x72 80x80 <br/> 88x88 96x96 104x104 120x120 132x132 144x144 <br/> Manually symbol size options for rectangle symbols: <br/> 8x18 8x32 12x26 12x36 16x36 16x48</dd> 
<dt><b>-C</b>, <b>--color</b>=<i>COLOR</i></dt> 
<dd>Barcode color (not implemented).</dd> 
<dt><b>-B</b>, <b>--bg-color</b>=<i>COLOR</i></dt> 
<dd>Background color (not implemented).</dd> 
<dt><b>-M</b>, <b>--mosaic</b></dt> 
<dd>Create non-standard Data Mosaic barcode.</dd> 
<dt><b>-R</b>, <b>--rotate</b>=<i>DEGREES</i></dt> 
<dd>Rotation angle in degrees (not implemented).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Use verbose messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version information.</dd> 
<dt><b>--help</b></dt> 
<dd>Display this help message and quit.</dd>
</dl> <h2>STANDARDS</h2>
<p>ISO/IEC 16022:2000</p>
<p>ANSI/AIM BC11 ISS</p> <h2>BUGS</h2>
<p>Email bug reports to <i>mike@dragonflylogic.com</i></p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008, 2009 Mike Laughton</p>
