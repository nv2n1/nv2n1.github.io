---

title: "dmtxwrite(1)"
name: "dmtxwrite"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmtxwrite/"
description: "dmtxwrite – create Data Matrix barcodes"
---

<p> dmtxwrite &#8211; create Data Matrix barcodes</p>
<h2>SYNOPSIS</h2>
<p> <code>dmtxwrite</code> [<i>OPTION</i>]&#8230; [FILE]</p>
<h2>DESCRIPTION</h2>
<p> <code>dmtxwrite</code> encodes data from a file or standard input, and writes the resulting ECC200 Data Matrix barcode as an image.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-c</code>, <code>--codewords</code></dt>
<dd> Print codeword listing instead of creating barcode.</dd>
<dt><code>-d</code>, <code>--module</code>=<i>N</i></dt>
<dd> Module size in pixels.</dd>
<dt><code>-m</code>, <code>--margin</code>=<i>N</i></dt>
<dd> Margin size in pixels.</dd>
<dt><code>-e</code>, <code>--encoding</code>=[bfactxe8]</dt>
<dd> Encodation scheme.<br/>
b&nbsp;=&nbsp;Best optimized&nbsp;&nbsp;&nbsp;best possible optimization&nbsp;(beta)<br/>
f&nbsp;=&nbsp;Fast optimized&nbsp;&nbsp;&nbsp;basic optimization&nbsp;(not implemented)<br/>
a&nbsp;=&nbsp;ASCII&nbsp;&nbsp;[default]&nbsp;ASCII standard&nbsp;&amp;&nbsp;extended<br/>
c&nbsp;=&nbsp;C40&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;digits and uppercase<br/>
t&nbsp;=&nbsp;Text&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;digits and lowercase<br/>
x&nbsp;=&nbsp;X12&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ANSI X12 EDI<br/>
e&nbsp;=&nbsp;EDIFACT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ASCII values 32-94<br/>
8&nbsp;=&nbsp;Base 256&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;all byte values 0-255</dd>
<dt><code>-f</code>, <code>--format</code>=<i>FORMAT</i></dt>
<dd> Output image format (PNG [default], TIF, GIF, PDF, etc&#8230;).</dd>
<dt><code>-l</code>, <code>--list-formats</code></dt>
<dd> List available image formats.</dd>
<dt><code>-o</code>, <code>--output</code>=<i>FILE</i></dt>
<dd> Barcode output filename. Default is standard output.</dd>
<dt><code>-p</code>, <code>--preview</code></dt>
<dd> Print ASCII art preview to standard output.</dd>
<dt><code>-r</code>, <code>--resolution</code>=<i>N</i></dt>
<dd> Set image print resolution (dpi).</dd>
<dt><code>-s</code>, <code>--symbol-size</code>=[sr|RxC] (default &quot;s&quot;)</dt>
<dd>
&nbsp;&nbsp;Automatic symbol size options:<br/>
&nbsp;s&nbsp;=&nbsp;Auto square&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;r&nbsp;=&nbsp;Auto rectangle<br/>
&nbsp;&nbsp;Manual symbol size options for square symbols:<br/>
&nbsp;10&#215;10&nbsp;&nbsp;&nbsp;12&#215;12&nbsp;&nbsp;&nbsp;14&#215;14&nbsp;&nbsp;&nbsp;16&#215;16&nbsp;&nbsp;&nbsp;18&#215;18&nbsp;&nbsp;&nbsp;20&#215;20<br/>
&nbsp;22&#215;22&nbsp;&nbsp;&nbsp;24&#215;24&nbsp;&nbsp;&nbsp;26&#215;26&nbsp;&nbsp;&nbsp;32&#215;32&nbsp;&nbsp;&nbsp;36&#215;36&nbsp;&nbsp;&nbsp;40&#215;40<br/>
&nbsp;44&#215;44&nbsp;&nbsp;&nbsp;48&#215;48&nbsp;&nbsp;&nbsp;52&#215;52&nbsp;&nbsp;&nbsp;64&#215;64&nbsp;&nbsp;&nbsp;72&#215;72&nbsp;&nbsp;&nbsp;80&#215;80<br/>
&nbsp;88&#215;88&nbsp;&nbsp;&nbsp;96&#215;96 104&#215;104 120&#215;120 132&#215;132 144&#215;144<br/>
&nbsp;&nbsp;Manually symbol size options for rectangle symbols:<br/>
&nbsp;&nbsp;8&#215;18&nbsp;&nbsp;&nbsp;&nbsp;8&#215;32&nbsp;&nbsp;&nbsp;12&#215;26&nbsp;&nbsp;&nbsp;12&#215;36&nbsp;&nbsp;&nbsp;16&#215;36&nbsp;&nbsp;&nbsp;16&#215;48</dd>
<dt><code>-C</code>, <code>--color</code>=<i>COLOR</i></dt>
<dd> Barcode color (not implemented).</dd>
<dt><code>-B</code>, <code>--bg-color</code>=<i>COLOR</i></dt>
<dd> Background color (not implemented).</dd>
<dt><code>-M</code>, <code>--mosaic</code></dt>
<dd> Create non-standard Data Mosaic barcode.</dd>
<dt><code>-R</code>, <code>--rotate</code>=<i>DEGREES</i></dt>
<dd> Rotation angle in degrees (not implemented).</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> Use verbose messages.</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Print program version information.</dd>
<dt><code>--help</code></dt>
<dd> Display this help message and quit.</dd></dl>
<h2>STANDARDS</h2>
<p> ISO/IEC 16022:2000 </p>
<p> ANSI/AIM BC11 ISS</p>
<h2>BUGS</h2>
<p> Email bug reports to <i>mike [at] dragonflylogic.com</i></p>
<h2>AUTHOR</h2>
<p> Copyright (C) 2008, 2009 Mike Laughton </p>
