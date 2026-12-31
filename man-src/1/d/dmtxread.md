---

title: "dmtxread(1)"
name: "dmtxread"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmtxread/"
description: "dmtxread – scan Data Matrix barcodes"
---

<p>dmtxread – scan Data Matrix barcodes</p> <h2>SYNOPSIS</h2>
<pre><code>dmtxread [options] [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>dmtxread</b> searches the named input FILEs (or standard input if no files are named or the filename &quot;-&quot; is given) for ECC200 Data Matrix barcodes, reads their contents, and writes the decoded messages to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--codewords</b></dt> 
<dd>Only print the codewords extracted from a Data Matrix, and not the actual decoded message.</dd> 
<dt><b>-e</b>, <b>--minimum-edge=</b><i>N</i><b></b><i></i></dt> 
<dd>Pixel length of smallest expected edge in image.</dd> 
<dt><b>-E</b>, <b>--maximum-edge=</b><i>N</i><b></b><i></i></dt> 
<dd>Pixel length of largest expected edge in image.</dd> 
<dt><b>-g</b>, <b>--gap</b>=<i>N</i></dt> 
<dd>Use scan grid with gap of <i>N</i> pixels (or less) between lines.</dd> 
<dt><b>-l</b>, <b>--list-formats</b></dt> 
<dd>List the supported input image formats.</dd> 
<dt><b>-m</b>, <b>--milliseconds</b>=<i>N</i></dt> 
<dd>Stop scan after N milliseconds (per image).</dd> 
<dt><b>-n</b>, <b>--newline</b></dt> 
<dd>Print a newline character at the end of decoded data.</dd> 
<dt><b>-p</b>, <b>--page</b>=<i>N</i></dt> 
<dd>Only scan Nth page of images.</dd> 
<dt><b>-q</b>, <b>--square-deviation</b>=<i>N</i></dt> 
<dd>Maximum deviation (degrees) from squareness between adjacent barcode sides. Default value is N=40, but N=10 is recommended for flat applications like faxes and other scanned documents. Barcode regions found with corners &lt;(90-N) or &gt;(90+N) will be ignored by the decoder.</dd> 
<dt><b>-r</b>, <b>--resolution</b>=<i>N</i></dt> 
<dd>Decoding resolution in dots per inch (DPI). Only used for vectorial input images such as SVG, PDF, etc... This option accepts a single argument (eg: 300) as well as horizontal and vertical resolutions (eg: 300x150). The default resolution is 72dpi.</dd> 
<dt><b>-s</b>, <b>--symbol-size</b>=<i>[asr|RxC]</i></dt> 
<dd>Only consider barcodes of specific size or shape. <br/> a = All sizes [default] <br/> s = Only squares <br/> r = Only rectangles <br/> RxC = Exactly this many rows and columns (10x10, 8x18, etc...)</dd> 
<dt><b>-t</b>, <b>--threshold</b>=<i>N</i></dt> 
<dd>Set the minimum edge threshold as a percentage of maximum. For example, an edge between a pure white and pure black pixel would have an intensity of 100. Edges with intensities below the indicated threshold will be ignored by the decoding process. Lowering the threshold will increase the amount of work to be done, but may be necessary for low contrast or blurry images.</dd> 
<dt><b>-x</b>, <b>--x-range-min</b>=<i>N[%]</i></dt> 
<dd>Do not scan pixels to the left of pixel column N (or N%).</dd> 
<dt><b>-X</b>, <b>--x-range-max</b>=<i>N[%]</i></dt> 
<dd>Do not scan pixels to the right of pixel column N (or N%).</dd> 
<dt><b>-y</b>, <b>--y-range-min</b>=<i>N[%]</i></dt> 
<dd>Do not scan pixels below pixel row N (or N%).</dd> 
<dt><b>-Y</b>, <b>--y-range-max</b>=<i>N[%]</i></dt> 
<dd>Do not scan pixels above pixel row N (or N%).</dd> 
<dt><b>-C</b>, <b>--corrections-max</b>=<i>N</i></dt> 
<dd>Correct at most N errors per image (0 = correction disabled).</dd> 
<dt><b>-D</b>, <b>--diagnose</b></dt> 
<dd>Make copy of image with additional diagnostic data.</dd> 
<dt><b>-M</b>, <b>--mosaic</b> (experimental)</dt> 
<dd>Interpret detected regions as Data Mosaic barcodes.</dd> 
<dt><b>-N</b>, <b>--stop-after</b>=<i>N</i></dt> 
<dd>Stop scanning after Nth barcode is returned.</dd> 
<dt><b>-P</b>, <b>--page-numbers</b></dt> 
<dd>Print each decoded message with its fax/tiff page number.</dd> 
<dt><b>-R</b>, <b>--corners</b></dt> 
<dd>Prefix the decoded message with the barcode's corner locations.</dd> 
<dt><b>-S</b>, <b>--shrink</b>=<i>N</i></dt> 
<dd>Internally shrink image by factor of N. Shrinking is accomplished by skipping N-1 pixels at a time, often producing significantly faster scan times. It also improves scan success rate for images taken with poor camera focus provided the image is sufficiently large.</dd> 
<dt><b>-U</b>, <b>--unicode</b></dt> 
<dd>Print Extended ASCII characters in UTF-8 Unicode.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Use verbose messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version information.</dd> 
<dt><b>--help</b></dt> 
<dd>Display this help message and quit.</dd>
</dl> <h2>STANDARDS</h2>
<p>ISO/IEC 16022:2000</p>
<p>ANSI/AIM BC11 ISS</p> <h2>DIAGNOSTICS</h2>
<p>Exit status has following possible meanings: <br/> 0 At least one barcode was found and decoded <br/> 1 No barcodes were found <br/> &gt;1 Error occurred that prevented command from executing normally</p> <h2>BUGS</h2>
<p>Email bug reports to <i>mike@dragonflylogic.com</i></p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008, 2009 Mike Laughton</p>
