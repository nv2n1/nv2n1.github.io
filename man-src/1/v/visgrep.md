---
title: "visgrep(1)"
name: "visgrep"
section: "1"
letter: "v"
url: "/docs/linux/man/1-visgrep/"
description: "visgrep – Visual grep, greps for images in another image"
---

<p>visgrep – Visual grep, greps for images in another image</p> <h2>SYNOPSIS</h2>
<pre><code>visgrep [options] image.png detect.png match.png ...</code></pre><h2>DESCRIPTION</h2>
<p><b>visgrep</b> is a program that greps for image in another image.</p>
<p>The detect.png and match.png files can also be .pat files.</p>
<p>All .pat files are created using <b>png2pat(1)</b> or <b>rgb2pat(1)</b>. The image.png is scanned for detect.pat starting from X,Y given in parameters. When detect.pat is found, then all the match.pat files are scanned at an offset of x,y given in parameters. If a match is found, then <b>visgrep</b> prints the x,y and index of the item.</p>
<p>For example, image.png is a screenshot and match1.pat .. match5.pat are images of letters a to e. Each of these letters is enclosed in a blue box, so detect.pat is an image of the upper left corner of the box. This box is not included in the match*.pat files, so they are actually offset 5 pixels down and 4 pixels to the left. You might run it like this then:</p>
<dl> 
<dt> <br/> visgrep -x-4 -y5 image.png match_corner.pat match_a.pat match_b.bat ...</dt> 

</dl>
<p>Etc, with all matches listed. Now suppose the screen showed ace so visgrep might output:</p>
<p> <br/> 10,10 0 <br/> 50,10 2 <br/> 90,10 4</p>
<p>Showing that match_a.pat (index 0) is at 10,10 on the screen. If no match is found even though the detection image is found, the index will be -1.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-x</b></dt> 
<dd>Set x offset for detection matching.</dd> 
<dt><b>-y</b></dt> 
<dd>Set y offset for detection matching.</dd> 
<dt><b>-X</b></dt> 
<dd>Start scanning at X.</dd> 
<dt><b>-Y</b></dt> 
<dd>Start scanning at Y.</dd> 
<dt><b>-t</b></dt> 
<dd>Set tolerance for 'fuzzy' matches, higher numbers are more tolerant.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>at least one match was made.</dd> 
<dt><b>1</b></dt> 
<dd>no matches were made.</dd> 
<dt><b>2</b></dt> 
<dd>an error occurred.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pat2ppm</b>(1), <b>patextract</b>(1), <b>png2pat</b>(1), <b>rgb2pat</b>(1), <b>xte</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>visgrep</b> was written by Steve Slaven &lt;bpk@hoopajoo.net&gt;.</p>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian project (but may be used by others).</p>
