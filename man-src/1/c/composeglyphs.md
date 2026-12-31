---

title: "composeglyphs(1)"
name: "composeglyphs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-composeglyphs/"
description: "composeglyphs – generate an encoding vector or new font for postscript"
---

<p>composeglyphs – generate an encoding vector or new font for postscript</p> <h2>SYNOPSIS</h2>
<p>composeglyphs -e encoding.afm -E encoding.ps</p><p>composeglyphs -i input.afm -o output.ps -c composite.afm -n newname -e base_encoding.afm -t target_encoding.afm -a output.afm</p><h2>DESCRIPTION</h2>
<p><b>composeglyphs</b> is a script to generate either an encoding vector or a new font for postscript. It requires a pre-existing AFM and allows for the use of composite characters that AFM does not already provide.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b> <i>encoding.afm</i></dt> 
<dd>The base encoding AFM to use.</dd> 
<dt><b>-E</b> <i>encoding.ps</i></dt> 
<dd>The encoding vector to output.</dd> 
<dt><b>-i</b> <i>input.afm</i></dt> 
<dd>The AFM of the original font.</dd> 
<dt><b>-o</b> <i>output.ps</i></dt> 
<dd>The font program to generate.</dd> 
<dt><b>-c</b> <i>composite.afm</i></dt> 
<dd>The AFM containing supplementary composite character information.</dd> 
<dt><b>-n</b> <i>newname</i></dt> 
<dd>The name of the new font.</dd> 
<dt><b>-t</b> <i>target_encoding.afm</i></dt> 
<dd>The target encoding.</dd> 
<dt><b>-a</b> <i>output.afm</i></dt> 
<dd>The name of the AFM file to generate.</dd>
</dl> <h2>NOTES</h2>
<p><b>composeglyphs</b> is a part of <b>Ogonkify</b>, which comes with the <b>a2ps</b> distribution.</p>
<p>If you create new AFMs or modify existing ones, the author asks that you kindly send him a copy so that he may include them in the distribution.</p> <h2>AUTHOR</h2>
<p>Juliusz Chroboczek &lt;jec@dcs.ed.ac.uk&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-a2ps/">a2ps</a></b>(1), <b><a href="/docs/linux/man/1-ogonkify/">ogonkify</a></b>(1)</p>
<p>The full documentation for <b>Ogonkify</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>a2ps</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Ogonkify</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
