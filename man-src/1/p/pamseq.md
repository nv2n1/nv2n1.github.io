---

title: "pamseq(1)"
name: "pamseq"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamseq/"
description: "pamseq – generate PAM image of a numerical sequence of tuple values"
---

<p>pamseq – generate PAM image of a numerical sequence of tuple values</p>
 <h2>SYNOPSIS</h2>
<p>pamseq [-tupletype=tupletype] depth maxval [-min=n,n,...] [-max=n,n,...] [-step=n,n,...]</p><p>All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one to designate an option. You may use either white space or an equals sign between an option name and its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamseq</b> generates a PAM image of a specified depth and specified <br/> maxval that consists of a single row. The row consists of tuples <br/> containing sample values in a numerical sequence.</p>
<p>For example</p>

<pre>    pamseq 1 4

</pre>
<p> <br/> generates a 5 pixel wide image of 1 row with depth 1 tuples containing these <br/> samples, in order from left to right:</p>

<pre>    0 1 2 3 4
</pre>
<p> <br/> The following example uses depth 2:</p>

<pre>    pamseq 2 2

</pre>
<p> <br/> The resulting image is a 9 pixel wide image of 1 row with depth 2 containing <br/> these samples, in order from left to right;</p>

<pre>    (0,0) (0,1) (0,2) (1,0) (1,1) (1,2) (2,0) (2,1) 2,2)
</pre>
<p> <br/> You can choose the starting and ending sample values and the step for each <br/> plane: Here is an example of that:</p>

<pre>    pamseq 1 255 -min=4 -max=8 -step=2

</pre>
<p>This generates</p>

<pre>    4 6 8
</pre>
<p>In two dimensions:</p>

<pre>    pamseq 2 255 -min=0,4 -max=2,8 -step=1,2

</pre>

<pre>    (0,4) (0,6) (0,8) (1,4) (1,6) (1,8) (2,4) (2,6) (2,8)
</pre>
<p> <br/> <b>pamseq</b> varies first the highest numbered plane, then the next lower <br/> numbered plane, etc. Within each plane, the program varies from low sample <br/> value to high.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamseq</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-tupletype</b></dt> 
<dd>This is the value of the &quot;tuple_type&quot; attribute of the created PAM image. It can be any string up to 255 characters.  </dd> 
<dt><b>-min=</b><i>n</i><b>,</b><i>n</i><b>,</b>...</dt> 
<dd>This gives the starting value for the sequence in each plane. The number <br/> of comma-separated numbers must be equal to the number of planes in the <br/> image (its depth). Each number must be a whole number no greater than <br/> the maxval of the image. The first number is for Plane 0, the second for <br/> Plane 1, etc. <p>The default is 0 in every plane.</p> <p>This option was new in Netpbm 10.99 (June 2022).</p>  </dd> 
<dt><b>-max=</b><i>n</i><b>,</b><i>n</i><b>,</b>...</dt> 
<dd> <p>This is analogous to <b>-min</b>, giving the stopping value for the <br/> sequence. The sequence will have no value higher than this.</p> <p>Each value must be at least as great as the corresponding <b>-min</b> <br/> value.</p> <p>The default is the maxval in every plane.</p> <p>This option was new in Netpbm 10.99 (June 2022).</p>  </dd> 
<dt><b>-step=</b><i>n</i><b>,</b><i>n</i><b>,</b>...</dt> 
<dd> <p>This is analogous to <b>-min</b>, giving the step value for the <br/> sequence (difference between two consecutive numbers).</p> <p>Each value must be positive and no greater than the maxval.</p> <p>Where the starting (<b>-min</b>) and stopping (<b>-max</b>) values are <br/> the same, the step value has no effect, but still must be valid.</p> <p>The default is 1 in every plane.</p> <p>This option was new in Netpbm 10.99 (June 2022).</p>    </dd>
</dl> <h2>USAGE</h2>
<p>To create a simple ramp of the values 0..255, for input to various matrix calculations, try</p>
<pre>  pamseq 1 255 

</pre>
<p>(Before <b>pamseq</b> existed, <b>pgmramp</b> was often pressed into service for this).</p>
<p>To create a PPM color map of all the possible colors representable with a maxval of 5, do</p>
<pre>  pamseq 3 5 -tupletype=RGB | pamtopnm

</pre>
<p>Again, with a modern program based on the Netpbm library, you don't need the <b>pamtopnm</b> because a PAM RGB image is equivalent to a PPM image.</p>
<p>You can use such a color map with <b><a href="/docs/linux/man/1-pnmremap/">pnmremap</a></b>(1) to quantize the colors in an image. With the maxval of 5 given in the example, you get a color map of the set of &quot;web safe&quot; colors as defined by Netscape. Most web browsers guarantee that they can produce at least these 216 colors (215 plus black).</p>
<p><b>pamrestack</b> can often produce a useful two-dimensional image from <b>pamseq</b>'s single row.</p>

<pre>    pamseq 2 255 -min=0,4 -max=2,8 -step=1,2 | pamrestack -width=3

</pre>

<pre>    (0,4) (0,6) (0,8)
    (1,4) (1,6) (1,8)
    (2,4) (2,6) (2,8)
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pnmremap/">pnmremap</a></b>(1), <b><a href="/docs/linux/man/1-pamtopnm/">pamtopnm</a></b>(1), <b>pamrestack</b>(1), <b>pam</b>(1)</p>
 <h2>HISTORY</h2>
<p><b>pamseq</b> was added to Netpbm in June 2002.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamseq.html</b></dd>
</dl>
