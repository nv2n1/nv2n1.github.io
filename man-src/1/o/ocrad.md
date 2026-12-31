---

title: "ocrad(1)"
name: "ocrad"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocrad/"
description: "ocrad – optical text recognition tool"
---

<p>ocrad – optical text recognition tool</p> <h2>SYNOPSIS</h2>
<pre><code>ocrad [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>GNU Ocrad is an OCR (Optical Character Recognition) program based on a feature extraction method. It reads images in png or pnm formats and produces text in byte (8-bit) or UTF-8 formats. The formats pbm (bitmap), pgm (greyscale), and ppm (color) are collectively known as pnm.</p>
<p>Ocrad includes a layout analyser able to separate the columns or blocks of text normally found on printed pages.</p>
<p>For best results the characters should be at least 20 pixels high. If they are smaller, try the option <b>--scale</b>. Scanning the image at 300 dpi usually produces a character size good enough for ocrad. Merged, very bold, or very light (broken) characters are normally not recognized correctly. Try to avoid them.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-a</b>, <b>--append</b></dt> 
<dd>append text to output file</dd> 
<dt><b>-c</b>, <b>--charset=</b>&lt;name&gt;</dt> 
<dd>try '--charset=help' for a list of names</dd> 
<dt><b>-e</b>, <b>--filter=</b>&lt;name&gt;</dt> 
<dd>try '--filter=help' for a list of names</dd> 
<dt><b>-E</b>, <b>--user-filter=</b>&lt;file&gt;</dt> 
<dd>user-defined filter, see manual for format</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force overwrite of output file</dd> 
<dt><b>-F</b>, <b>--format=</b>&lt;fmt&gt;</dt> 
<dd>output format (byte, utf8)</dd> 
<dt><b>-i</b>, <b>--invert</b></dt> 
<dd>invert image levels (white on black)</dd> 
<dt><b>-l</b>, <b>--layout</b></dt> 
<dd>perform layout analysis</dd> 
<dt><b>-o</b>, <b>--output=</b>&lt;file&gt;</dt> 
<dd>place the output into &lt;file&gt;</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress all messages</dd> 
<dt><b>-s</b>, <b>--scale</b>=<i>[-]</i>&lt;n&gt;</dt> 
<dd>scale input image by [1/]&lt;n&gt;</dd> 
<dt><b>-t</b>, <b>--transform=</b>&lt;name&gt;</dt> 
<dd>try '--transform=help' for a list of names</dd> 
<dt><b>-T</b>, <b>--threshold=</b>&lt;n&gt;</dt> 
<dd>threshold for binarization (0.0-1.0)</dd> 
<dt><b>-u</b>, <b>--cut=</b>&lt;l,t,w,h&gt;</dt> 
<dd>cut the input image by the rectangle given</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>-x</b>, <b>--export=</b>&lt;file&gt;</dt> 
<dd>export results in ORF format to &lt;file&gt;</dd>
</dl>
<p>If no files are specified, or if a file is '-', ocrad reads the image from standard input. If the option <b>-o</b> is not specified, ocrad sends text to standard output.</p>
<p>Exit status: 0 for a normal exit, 1 for environmental problems (file not found, invalid command-line options, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (e.g., bug) which caused ocrad to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-ocrad@gnu.org <br/> Ocrad home page: http://www.gnu.org/software/ocrad/ocrad.html <br/> General help using GNU software: http://www.gnu.org/gethelp</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ocrad</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ocrad</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ocrad</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
