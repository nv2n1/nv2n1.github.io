---

title: "pdfbook2(1)"
name: "pdfbook2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfbook2/"
description: "pdfbook2 – transform pdf files into booklets for double-sided printing"
---

<p>pdfbook2 – transform pdf files into booklets for double-sided printing</p>
 <h2>SYNOPSIS</h2>
<pre><code>pdfbook2 [ options ] INPUT [ INPUT, ...]</code></pre><h2>DESCRIPTION</h2>
<p>Create print-ready PDF files from some <i>INPUT</i> PDF files for booklet printing. The resulting files need to be printed in landscape/long edge double sided printing. The default paper format depends on the locale and is choosen by pdfjam. It can be set with the --paper option.</p>
<p>Before the pdf is composed the <i>INPUT</i> file is cropped to the relevant area in order to discard unnecessary white spaces. In this process, all pages are cropped to the same dimensions. Extra margins can be defined at the edges of the booklet and in the middle where the binding occurs.</p>
<p>The <i>OUTPUT</i> is written to <i>INPUT</i>-book.pdf. Existing files will be overwritten. All input files are processed seperatly.</p>
 <h2>EXAMPLE</h2>
<p>To simply <b>create a booklet</b> from input.pdf you can use</p>
 <pre>pdfbook2 input.pdf</pre> 
<p>to create input-book.pdf. To select a special <b>type of paper</b> you can do</p>
 <pre>pdfbook2 --paper=letter input.pdf</pre> 
<p>for letter or</p>
 <pre>pdfbook2 --paper=a4paper input.pdf</pre> 
<p>for standard A4. To increase the <b>inner margin for binding</b> use</p>
 <pre>pdfbook2 --inner-margin=200 input.pdf</pre> 
<p>to increase the default value of 150. You can submit <b>multiple files</b> to the script for processing like</p>
 <pre>pdfbook2 input1.pdf input2.pdf</pre> 
<p>which will result in input1-book.pdf and input2-book.pdf.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit  </dd>
</dl> <h3>GENERAL</h3>
<dl> 
<dt><b>-p</b>, <b>--paper</b>=<b><i>STR</i></b></dt> 
<dd>Format of the output paper dimensions as latex keyword (e.g. a4paper, letterpaper, legalpaper, ...)</dd> 
<dt><b>-s</b>, <b>--short-edge</b></dt> 
<dd>Format the booklet for short-edge double-sided printing</dd> 
<dt><b>-n</b>, <b>--no-crop</b></dt> 
<dd>Prevent the cropping to the content area  </dd>
</dl> <h3>MARGINS</h3>
<dl> 
<dt><b>-o</b>, <b>--outer-margin</b>=<b><i>INT</i></b></dt> 
<dd>Defines the outer margin in the booklet (default: 40)</dd> 
<dt><b>-i</b>, <b>--inner-margin</b>=<b><i>INT</i></b></dt> 
<dd>Defines the inner margin between the pages in the booklet (default: 150)</dd> 
<dt><b>-t</b>, <b>--top-margin</b>=<b><i>INT</i></b></dt> 
<dd>Defines the top margin in the booklet (default: 30)</dd> 
<dt><b>-b</b>, <b>--bottom-margin</b>=<b><i>INT</i></b></dt> 
<dd>Defines the bottom margin in the booklet (default: 30)  </dd>
</dl> <h3>ADVANCED</h3>
<dl> 
<dt><b>--signature</b>=<b><i>INT</i></b></dt> 
<dd>Define the signature for the booklet handed to pdfjam, needs to be multiple of 4 (default: 4)</dd> 
<dt><b>--signature*</b>=<b><i>INT</i></b></dt> 
<dd>Same as --signature</dd> 
<dt><b>--resolution</b>=<b><i>INT</i></b></dt> 
<dd>Resolution used by ghostscript in bp (default: 72)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pdfbook</b>(1), <b><a href="/docs/linux/man/1-pdfjam/">pdfjam</a></b>(1), <b>pdfcrop</b>(1)</p>
 <h2>ABOUT</h2>
<p>pdfbook2 v1.4 (https://github.com/jenom/pdfbook2) <br/> (c) 2015 - 2020 Johannes Neumann (http://www.neumannjo.de) <br/> licensed under GPLv3 (http://www.gnu.org/licenses/gpl-3.0) <br/> based on pdfbook by David Firth with help from Marco Pessotto</p>
 <h2>LICENSE</h2>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details. You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
