---
title: "gri_merge(1)"
name: "gri_merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gri_merge/"
description: "gri_merge – merge multiple Gri output files into a single PostScript file."
---

<p>gri_merge – merge multiple Gri output files into a single PostScript file.</p> <h2>USAGE (style 1):</h2>
<dl> 
 
<dd>gri_merge [OPTIONS] CxR a.ps b.ps ... &gt; merged_file.ps</dd>
</dl>
<p>Merges the files onto one page, in 'C' columns and 'R' rows. The CxR files are given in the order of words on a page. The page is presumed to be 8.5x11in in size, as are all the input files, and the input files are sized to fit, and kept in natural scale.</p> <h2>USAGE (style 2):</h2>
<dl> 
 
<dd>gri_merge [OPTIONS] xcm ycm enlarge a.ps [b.ps ...] &gt; merged_file.ps</dd>
</dl>
<p>Where `enlarge' is a scale factor applied after offsetting `xcm' to the right and `ycm' upward.</p> <h3>EXAMPLE (style 2):</h3>
<dl> 
 
<dd>The following</dd>
</dl>
<dl> 
<dt>gri_merge 2 12 .5 a.ps \</dt> 

<dd>12 12 .5 b.ps \</dd> 
 
<dd>2 2 .5 c.ps \</dd> 
 
<dd>12 2 .5 d.ps &gt; all.ps</dd></dl>
<p>produces 4 panels from gri plots done using margins and sizes as specified in the following lines in a gri commandfile</p>
<dl> 
 
<dd>set x margin 2 <p>set x size 15</p> <p>set y margin 2</p> <p>set y size 15</p> </dd>
</dl>
<p>The OPTIONS, available if your 'perl' has 'getopts' library, are:</p>
<p><b>-u</b> graylevel <b>--</b> set graylevel for underlay beneath panels, by default 0.75.</p>
<dl> 
 
<dd>Values range from 0 (black) to 1 (white), although a value of precisely 1 means do NOT draw underlay.</dd>
</dl>
<p><b>-b</b> graylevel <b>--</b> Set value for background under individual panels, again 0</p>
<dl> 
 
<dd>for black to 1 for white, with 1 meaning no drawing.</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd><b>--</b> Print this help message and quit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gri(1), gri_unpage(1)</b></p>
