---

title: "ltximg(1)"
name: "ltximg"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ltximg/"
description: "ltximg – LaTeX environments to image and standalone files"
---

<p>ltximg – LaTeX environments to image and standalone files</p> <h2>SYNOPSIS</h2>
<pre><code>ltximg [&lt;options&gt;] [--] &lt;filename&gt;.&lt;tex|ltx&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>ltximg</b> automates the process of extracting and converting environments from LaTeX file to image formats and <i>standalone</i> files using <i>ghostscript</i> and <i>poppler-utils</i>. Generates a one file with only extracted environments and other with all extracted environments converted to &quot;\includegraphics&quot;.</p>
<p>By default the extracted environments are:</p>
<p><b>preview</b> <b>pspicture</b> <b>tikzpicture</b> <b>pgfpicture</b> <b>psgraph</b> <b>postscript</b> <b>PSTexample</b></p> <h2>OPTIONS</h2>
<p>Options that accept a value require either a blank space or &quot;=&quot; between the option and the value. Multiple short options can be bundling and if the last option takes a comma separated list you need &quot;--&quot; at the end. Relative or absolute paths for directories and files is not supported.</p>
<p>If used without [&lt;<i>options</i>&gt;] the extracted environments are converted to <i>pdf</i> image format and saved in &quot;./images&quot; directory using &quot;pdflatex&quot; and <i>preview</i> package for process.</p>
<p>General script options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command line help and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display current version and exit.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Verbose printing information.</dd> 
<dt><b>-l</b>, <b>--log</b></dt> 
<dd>Write &quot;.log&quot; file with debug information.</dd> 
<dt><b>-t</b>, <b>--tif</b></dt> 
<dd>Create &quot;.tif&quot; files using <i>ghostscript</i>.</dd> 
<dt><b>-b</b>, <b>--bmp</b></dt> 
<dd>Create &quot;.bmp&quot; files using <i>ghostscript</i>.</dd> 
<dt><b>-j</b>, <b>--jpg</b></dt> 
<dd>Create &quot;.jpg&quot; files using <i>ghostscript</i>.</dd> 
<dt><b>-p</b>, <b>--png</b></dt> 
<dd>Create &quot;.png&quot; files using <i>ghostscript</i>.</dd> 
<dt><b>-e</b>, <b>--eps</b></dt> 
<dd>Create &quot;.eps&quot; files using <i>pdftops</i>.</dd> 
<dt><b>-s</b>, <b>--svg</b></dt> 
<dd>Create &quot;.svg&quot; files using <i>pdftocairo</i>.</dd> 
<dt><b>-P</b>, <b>--ppm</b></dt> 
<dd>Create &quot;.ppm&quot; files using <i>pdftoppm</i>.</dd> 
<dt><b>-g</b>, <b>--gray</b></dt> 
<dd>Gray scale for images using <i>ghostscript</i>.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Capture &quot;\psset&quot; and &quot;\tikzset&quot; to extract.</dd> 
<dt><b>-n</b>, <b>--noprew</b></dt> 
<dd>Create images files without <i>preview</i> package.</dd> 
<dt><b>-r</b> <i>integer</i>, <b>--runs</b>=<i>integer</i></dt> 
<dd>Set the number of times the compiler will run on the <i>input</i> file for environment extraction (default: 1).</dd> 
<dt><b>-d</b> <i>integer</i>, <b>--dpi</b>=<i>integer</i></dt> 
<dd>Dots per inch resolution for images (default: 150).</dd> 
<dt><b>-m</b> <i>integer</i>, <b>--margins</b>=<i>integer</i></dt> 
<dd>Set margins in bp for <i>pdfcrop</i> (default: 0).</dd> 
<dt><b>-o</b> <i>filename</i>, <b>--output</b>=<i>filename</i></dt> 
<dd>Create <i>output</i> file.</dd> 
<dt><b>--imgdir</b>=<i>dirname</i></dt> 
<dd>Set name of directory to save images and files (default: images).</dd> 
<dt><b>--prefix</b>=<i>string</i></dt> 
<dd>Set <i>prefix</i> append to each generated files (default: fig).</dd> 
<dt><b>--myverb</b>=<i>macroname</i></dt> 
<dd>Add &quot;\macroname&quot; to verbatim inline search (default: myverb).</dd> 
<dt><b>--clean</b>=<i>doc</i>|<i>pst</i>|<i>tkz</i>|<i>all</i>|<i>off</i></dt> 
<dd>Removes specific block text in <i>output</i> file (default: doc).</dd> 
<dt><b>--zip</b></dt> 
<dd>Compress files generated in &quot;.zip&quot; format.</dd> 
<dt><b>--tar</b></dt> 
<dd>Compress files generated in &quot;.tar.gz&quot; format.</dd> 
<dt><b>--srcenv</b></dt> 
<dd>Create files with only code of environments.</dd> 
<dt><b>--subenv</b></dt> 
<dd>Create standalone files for environments.</dd> 
<dt><b>--shell</b></dt> 
<dd>Enable &quot;\write18{SHELL COMMAND}&quot;.</dd> 
<dt><b>--latex</b></dt> 
<dd>Using &quot;latex&gt;dvips&gt;ps2pdf&quot; for compiler <i>input</i> and &quot;pdflatex&quot; for compiler <i>output</i>.</dd> 
<dt><b>--dvips</b></dt> 
<dd>Using &quot;latex&gt;dvips&gt;ps2pdf&quot; for compiler <i>input</i> and &quot;latex&gt;dvips&gt;ps2pdf&quot; for compiler <i>output</i>.</dd> 
<dt><b>--dvilua</b></dt> 
<dd>Using &quot;dvilualatex&gt;dvips&gt;ps2pdf&quot; for compiler <i>input</i> and &quot;lualatex&quot; for compiler <i>output</i>.</dd> 
<dt><b>--dvipdf</b></dt> 
<dd>Using &quot;latex&gt;dvipdfmx&quot; for compiler <i>input</i> and &quot;latex&gt;dvipdfmx&quot; for compiler <i>output</i>.</dd> 
<dt><b>--xetex</b></dt> 
<dd>Using &quot;xelatex&quot; for compiler <i>input</i> and <i>output</i>.</dd> 
<dt><b>--luatex</b></dt> 
<dd>Using &quot;lualatex&quot; for compiler <i>input</i> and <i>output</i>.</dd> 
<dt><b>--arara</b></dt> 
<dd>Use &quot;arara&quot; for compiler <i>input</i> and <i>output</i>.</dd> 
<dt><b>--latexmk</b></dt> 
<dd>Using &quot;latexmk&quot; for compiler <i>output</i> file.</dd> 
<dt><b>--norun</b></dt> 
<dd>Run script, but no create images files.</dd> 
<dt><b>--nopdf</b></dt> 
<dd>Don't create a &quot;.pdf&quot; image files.</dd> 
<dt><b>--nocrop</b></dt> 
<dd>Don't run <i>pdfcrop</i>.</dd> 
<dt><b>--extrenv</b>=<i>env1,env2,...</i></dt> 
<dd>Add new environments to extract.</dd> 
<dt><b>--skipenv</b>=<i>env1,env2,...</i></dt> 
<dd>Skip some default environments to extract.</dd> 
<dt><b>--verbenv</b>=<i>env1,env2,...</i></dt> 
<dd>Add new verbatim environments.</dd> 
<dt><b>--writenv</b>=<i>env1,env2,...</i></dt> 
<dd>Add new verbatim write environments.</dd> 
<dt><b>--deltenv</b>=<i>env1,env2,...</i></dt> 
<dd>Delete environments in <i>output</i> file.</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>ltximg</b> --latex -e -p --subenv -o test-out.ltx test-in.ltx</p>
<p>Create a &quot;./images&quot; directory (if it doesn't exist) with all extracted environments converted to &quot;.pdf&quot;, &quot;.eps&quot;, &quot;.png&quot; and <i>standalone</i> files, a file <i>test-in-fig-all.ltx</i> with all extracted environments and the file <i>test-out.ltx</i> with all environments converted to &quot;\includegraphics&quot; using &quot;latex&gt;dvips&gt;ps2pdf&quot; and <i>preview</i> package for <i>test-in.ltx</i> and &quot;pdflatex&quot; for <i>test-out.ltx</i>.</p> <h2>DOCUMENTATION</h2>
<p>For full documentation use:</p>
<p>texdoc <b>ltximg</b></p> <h2>ISSUES AND REPORTS</h2>
<p><b>Repository</b> : &lt;https://github.com/pablgonz/ltximg&gt;</p>
<p><b>Bug tracker</b>: &lt;https://github.com/pablgonz/ltximg/issues&gt;</p> <h2>AUTHOR</h2>
<p>Pablo González Luengo, <i>pablgonz@yahoo.com</i>.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013-2021 Pablo González, <i>pablgonz@yahoo.com</i>.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></b>(1), <b>pdfcrop</b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1)</p>
