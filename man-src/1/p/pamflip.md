---

title: "pamflip(1)"
name: "pamflip"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamflip/"
description: "pamflip – flip or rotate a PAM or PNM image"
---

<p>pamflip – flip or rotate a PAM or PNM image</p>
 <h2>SYNOPSIS</h2>
<p>pamflip { -leftright | -lr | -topbottom | -tb | -transpose | -xy | -reflect | -rotate90 | -r90 | -cw | -rotate270 | -r270 | -ccw | -rotate180 | -r180 | -null | -xform=xform1,xform2... } [-inverse] [-memsize=mebibytes] [-pagesize=bytes] [pamfile]</p><p>All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one to designate an option. You may use either white space or an equals sign between an option name and its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamflip</b> flips a PAM or PNM image top for bottom or left for right, or transposes it horizontal for vertical, or rotates it 1, 2, or 3 quarter turns.</p>
<p>To rotate at other angles, use <b>pnmrotate</b>. It is much slower, though.</p>
<p>The input image is <i>pamfile</i>, or Standard Input if <i>pamfile</i> is not specified.</p>
<p>To flip/rotate a JFIF (JPEG) image losslessly, use <b>jpegtran</b>. <b>jpegtran</b> is part of the Independent Jpeg Group's compression library package, not part of Netpbm. The normal Netpbm way to flip a JFIF file would be to convert it to PNM, use <b>pamflip</b>, and convert back to JFIF. But since JPEG compression is lossy, the resulting image would have less quality than the original. <b>jpegtran</b>, on the other hand, can do this particular transformation directly on the compressed data without loss.</p>
<p>You can flip an image in chunks, by using <b>pamdice</b> and <b>pamundice</b> with <b>pamflip</b>. This might be useful for improved parallelism or resource usage. The index image feature of <b>pamdice</b> and <b>pamundice</b> is especially useful in this task, because you can use <b>pamflip</b> on the index image. There is an example of flipping an image in chunks, using an index image, in the <b>pamundice</b> manual.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamflip</b> recognizes the following command line options:</p>
 <h3>Specifying the Transformation</h3>
<p>You must supply exactly one of the following options:</p>
<p><b>pamflip</b>'s predecessor (before Netpbm 10.7 - August 2002) <b>pnmflip</b> did not have the <b>-xform</b> option and instead allowed you to specify any number of the other options, including zero. It applied all the indicated transformations, in the order given, just like with <b>pamflip</b>'s <b>-xform</b> option. (Reason for the change: this kind of interpretation of options is inconsistent with the rest of Netpbm and most of the Unix world, and thus hard to understand and to implement).</p>

<dl> 
<dt><b>-leftright</b></dt> 
 
<dt><b>-lr</b></dt> 
<dd>Flip left for right.  </dd> 
<dt><b>-topbottom</b></dt> 
 
<dt><b>-tb</b></dt> 
<dd>Flip top for bottom.  </dd> 
<dt><b>-transpose</b></dt> 
 
<dt><b>-xy</b></dt> 
<dd>Transpose rows for columns. I.e. make the pixel at row X column Y be at row Y, column X. (Note that these are not Cartesian coordinate X and Y; the Cartesian Y coordinate increases going up, whereas row numbers increase going down).  </dd> 
<dt><b>-reflect</b></dt> 
<dd>Reflect the image in (rotate it about) a diagonal line that slopes up and to the right. This is complementary to <b>-transpose</b>, which effectively reflects the image in a line that slopes down and to the right. This option was new in Netpbm 11.11 (June 2025). Before that, you can use <b>-xform</b> to achieve this flip.  </dd> 
<dt><b>-rotate90</b></dt> 
 
<dt><b>-r90</b></dt> 
 
<dt><b>-ccw</b></dt> 
<dd>Rotate counterclockwise 90 degrees.  </dd> 
<dt><b>-rotate180</b></dt> 
 
<dt><b>-r180</b></dt> 
<dd>Rotate 180 degrees.  </dd> 
<dt><b>-rotate270</b></dt> 
 
<dt><b>-r270</b></dt> 
 
<dt><b>-cw</b></dt> 
<dd>Rotate counterclockwise 270 degrees (clockwise 90 degrees)  </dd> 
<dt><b>-null</b></dt> 
<dd>No change. (The purpose of this option is the convenience of programs that invoke <b>pamflip</b> after computing the kind of transformation desired, including none at all). <p>This option was new in Netpbm 10.13 (December 2002).</p>  </dd> 
<dt><b>-xform=</b><i>xform1</i><b>,</b><i>xform2</i>...</dt> 
<dd>Apply all the transforms listed, in order. The valid values for the transforms are as follows and have the same meanings as the identically named options above.  </dd>
</dl>
<ul> <li>leftright</li> <li>topbottom</li> <li>transpose  <p>This option was new in Netpbm 10.13 (December 2002).</p>  </li>
</ul>
<dl> 
<dt><b>-inverse=</b></dt> 
<dd>This causes the transform to be the inverse of whatever is specified by the other options. This means if you run <b>pamflip</b> on an image, then run it again on the output using the same options plus <b>-inverse</b>, you get back the original image. <p>This option was new in Netpbm 11.11 (June 2025).</p>    </dd>
</dl> <h3>Memory Management</h3>
<p>The following options help <b>pamflip</b> use memory efficiently. Some flipping operations on very large images can cause <b>pamflip</b> to have a very large working set, which means if you don't have enough real memory, the program can page thrash, which means it takes a ridiculous amount time to run. If your entire image fits in real memory, you don't have a problem. If you're just flipping top for bottom or left for right, you don't have a problem. Otherwise, pay attention. If you're interested in the details of the thrashing problem and how <b>pamflip</b> approaches it, you're invited to read a complete explanation in comments in the source code.</p>

<dl> 
<dt><b>-memsize=</b><i>mebibytes</i></dt> 
<dd><i>mebibytes</i> is the size in mebibytes (aka megabytes) of memory available for <b>pamflip</b>. It is the lesser of the amount of real or virtual memory available. <p><b>pamflip</b> does nothing special to allocate real memory or control its allocation -- it gets whatever it gets just by referencing virtual memory normally. The real memory figure in question is the maximum amount that <b>pamflip</b> can be expected to end up with by doing that. This is just about impossible for you to know, of course, but you can estimate. The total real memory in your system should be a major factor in your estimate.</p> <p>If <b>pamflip</b> cannot fit the entire image in the amount of memory you specify, it does the transformation in chunks, using temporary files for intermediate results.</p> <p>In strict horizontal transformations (left for right) or the null transformation, <b>pamflip</b> never keeps more than one row in memory, so the memory size is irrelevant and <b>pamflip</b> doesn't use temporary files.</p> <p>In strict vertical transformations (top for bottom), even when you allow <b>pamflip</b> enough memory to keep the entire image in virtual memory, it accesses it in a single pass, which does not cause any thrashing; the chunks in temporary files thus don't help.</p> <p>The real memory is important when you do a column for row type of transformation (e.g. <b>-rotate90</b>). In that case, even if <b>pamflip</b> can fit the entire image in virtual memory at once, if it does not also fit in real memory, the program will thrash like crazy because of the order in which <b>pamflip</b> accesses the pixels, and that means it will take a ridiculously long time to run. A proper <b>-memsize</b> drastically reduces the paging.</p> <p>If you specify <b>-memsize</b> too large, <b>pamflip</b> may attempt to get more virtual memory than the system allows it and fail. If it can get the virtual memory, but <b>-memsize</b> is larger than the amount of real memory the system allows it and the transformation is row for column, it will page thrash and run very slowly. A value even slightly too high is the same as infinity.</p> <p>If you specify <b>-memsize</b> too small, the program will run slightly more slowly because of extra overhead in manipulating temporary files. Also, if your environment isn't set up to make temporary files possible, <b>pamflip</b> will fail.</p> <p>Doing the entire transformation &quot;in memory&quot; doesn't speed things up as much as you might think, because even with the temporary files, the data is just as likely to be in memory. Virtual memory gets paged to disk and disk files get cached in memory. In fact, the pixels fit much more compactly into memory when stored in a temporary file than when stored &quot;in memory&quot; because <b>pamflip</b> uses a more efficient format. So you're likely to have <i>less</i> disk I/O when you allow <b>pamflip</b> less memory.</p> <p>If you do not specify <b>-memsize</b>, <b>pamflip</b> assumes infinity.</p> <p>This option did not exist before Netpbm 10.7 (August 2002).</p> <p>Before Netpbm 10.42 (March 2008), this option applied only to real memory. <b>pamflip</b> would always keep the entire image in virtual memory and if it could not get enough virtual memory, it failed. <b>pamflip</b> accessed the pixels in an order designed to keep real memory use within the specified amount.</p>  </dd> 
<dt><b>-pagesize=</b><i>bytes</i></dt> 
<dd><i>bytes</i> is the size in bytes of a paging unit -- the amount of memory that gets paged in or out as an indivisible unit -- in your system. The default is 4KiB. <p>This option has no effect.</p> <p>Before Netpbm 10.42 (March 2008), <b>pamflip</b> used it to control its use of real memory.</p> <p>This option did not exist before Netpbm 10.7 (August 2002).</p>    </dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>-verbose</b></dt> 
<dd>This option causes <b>pamflip</b> to issue messages to Standard Error about its progress.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pnmrotate/">pnmrotate</a></b>(1), <b><a href="/docs/linux/man/1-pamdice/">pamdice</a></b>(1), <b><a href="/docs/linux/man/1-pamundice/">pamundice</a></b>(1), <b>pnm</b>(1), <b>pam</b>(1), <b>jpegtran</b> manual</p>
 <h2>HISTORY</h2>
<p><b>pamflip</b> replaced <b>pnmflip</b> in Netpbm 10.13 (December 2002). <b>pamflip</b> is backward compatible, but also works on PAM images.</p>

 <h2>AUTHOR</h2>
<p>Copyright (C) 1989 by Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamflip.html</b></dd>
</dl>
