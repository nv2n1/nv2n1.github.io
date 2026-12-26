---

title: "pamdice(1)"
name: "pamdice"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamdice/"
description: "pamdice – slice a Netpbm image into many horizontally and/or vertically"
---

<p>pamdice – slice a Netpbm image into many horizontally and/or vertically</p>
 <h2>EXAMPLE</h2>
<p>In these examples, <b>myimage.ppm</b> is an image that is 10,000 pixels wide and 8,000 pixels high.</p>

<pre>    $ pamdice myimage.ppm -width=1000 -height=1000 -outstem=myimage_part 
    $ pamundice myimage_part_%1d_%1a.ppm -across=10 -down=8 &gt;myimage.ppm
    $ pamdice myimage.ppm -height=1000 -voverlap=90 -outstem=myimage_part 
    $ pamdice myimage.ppm -width=1000 -height=1000 -outstem=myimage_part \
        -listfile=tiles.txt
    $ pamundice -across=10 -down=8 -listfile=tiles.txt &gt;myimage.ppm
    $ pamdice myimage.ppm -width=1000 -height=1000 -outstem=myimage_part \
        -indexfile=tiles.pam
    $ pamundice myimage_part_%1d_%1a.ppm -indexfile=tiles.pam &gt;myimage.ppm

</pre>

 <h2>SYNOPSIS</h2>
<p>pamdice</p><p>-outstem=filenamestem</p><p>[-outsuffix=filenamesuffix]</p><p>[-width=width]</p><p>[-height=height]</p><p>[-hoverlap=hoverlap]</p><p>[-voverlap=voverlap]</p><p>[-numberwidth=N]</p><p>[-listfile=textfilename]</p><p>[-indexfile=pamfilename</p><p>[-dry-run]</p><p>[-verbose]</p><p>[filename]</p><p>You can use the minimum unique abbreviation of the options. You can use two hyphens instead of one. You can separate an option name from its value with white space instead of an equals sign.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamdice</b> reads a PAM, PBM, PGM, or PPM image as input and splits it horizontally and/or vertically into equal size pieces and writes them into separate files as the same kind of image. You can optionally make the pieces overlap.</p>
<p>See the <b>-outstem</b> option for information on naming of the output files.</p>
<p>The <b>-width</b> and <b>-height</b> options determine the size of the output pieces.</p>
<p><b>pamundice</b> can rejoin the images. For finer control, you can also use <b>pamcat</b>.</p>
<p>One use for this is to make pieces that take less computer resources than the whole image to process. For example, you might have an image so large that an image editor can't read it all into memory or processes it very slowly. With <b>pamdice</b>, you can split it into smaller pieces, edit one at a time, and then reassemble them.</p>
<p>Another use for this is to print a large image in small printer-sized pieces that you can glue together. <b>ppmglobe</b> does a similar thing; it lets you glue the pieces together into a sphere.</p>
<p>If you want to cut pieces from an image individually, not in a regular grid, use <b>pamcut</b>.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamdice</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-outstem=</b><i>filenamestem</i></dt> 
<dd>This option determines the names of the output files. Each output file is named <i>filenamestem</i><b>_</b><i>y</i><b>_</b><i>x</i><b>.</b><i>type</i>, where <i>filenamestem</i> is the value of the <b>-outstem</b> option, <i>x</i> and <i>y</i> are the horizontal and vertical locations, respectively, in the input image of the output image, zero being the leftmost and top, and <i>type</i> is <b>.pbm</b>, <b>.pgm</b>, <b>.ppm</b>, or <b>.pam</b>, depending on the type of image. <p><i>x</i> and <i>y</i> are filled with leading zeroes so are the same width in every file. Use <b>-numberwidth</b> to specify that width; otherwise, it defaults to the minimum width that works for all the files. For example, if you have 25 slices across and no <b>-numberwidth</b>, <i>x</i> is 2 digits for all the output files. The leftmost slice is numbered '00'; the next one is '01', etc. With <b>-numberwidth=3</b>, <i>x</i> is '000', '001', etc.</p> <p>You can override the file type suffix with an <b>-outsuffix</b> option.</p>  </dd> 
<dt><b>-outsuffix=</b><i>filenamesuffix</i></dt> 
<dd>This specifies the suffix for the output file names. <b>pamdice</b> does not add a period. <p>Example: -outsuffix=.pnm</p> <p>The default is an appropriate suffix for the image type, e.g. '.ppm'.</p> <p>This option was new in Netpbm 11.11 (June 2025).</p>  </dd> 
<dt><b>-numberwidth=</b><i>N</i></dt> 
<dd>This option determines the width of the numbers in the output file names. See the <b>-outstem</b> option for details. <p>It is not valid to specify a width less than is necessary to represent all the slices.</p> <p>This option was new in Netpbm 11.10 (March 2025).</p>  </dd> 
<dt><b>-width=</b><i>width</i></dt> 
<dd>This gives the width in pixels of the output images. The rightmost pieces are smaller than this if the input image is not a multiple of <i>width</i> pixels wide. <p>If you don't specify this, the default is the entire width of the image; i.e. <b>pamdice</b> does not split vertically.</p>  </dd> 
<dt><b>-height=</b><i>height</i></dt> 
<dd>This gives the height in pixels of the output images. The bottom pieces are smaller than this if the input image is not a multiple of <i>height</i> pixels high. <p>If you don't specify this, the default is the entire height of the image; i.e. <b>pamdice</b> does not split horizontally.</p>    </dd> 
<dt><b>-hoverlap=</b><i>hoverlap</i></dt> 
<dd>This gives the horizontal overlap in pixels between output images. Each image in a row will overlap the previous one by <i>hoverlap</i> pixels. By default, there is no overlap. <p>This option was new in Netpbm 10.23 (July 2004).</p>  </dd> 
<dt><b>-voverlap=</b><i>voverlap</i></dt> 
<dd>This gives the vertical overlap in pixels between output images. Each row of images will overlap the previous row by <i>voverlap</i> pixels. By default, there is no overlap. <p>This option was new in Netpbm 10.23 (July 2004).</p>   </dd> 
<dt><b>-listfile=</b><i>textfilename</i></dt> 
<dd>This causes the program to generate a file listing the names of all the tile files it creates. It is in row-major order. For example, <p> <br/> $ pamdice -width=100 -height=100 -outstem=myimage_part -listfile=mylist.txt \ <br/> -numberwidth=3 myimage.ppm </p> <p>on a 200x200 image generates the file <b>mylist.txt</b> containing this:</p>  <pre>  
    myimage_part_000_000.ppm
    myimage_part_000_001.ppm
    myimage_part_001_000.ppm
    myimage_part_001_001.ppm
    
    </pre> <p>You can use this list file with <b>pamundice -listfile</b> in lieu of an input file name pattern argument, which may save you the trouble of coordinating the patterns used in your invocations of <b>pamdice</b> and <b>pamundice</b>.</p> <p>This option was new in Netpbm 11.10 (March 2025).</p>  </dd> 
<dt><b>-indexfile=</b><i>pamfilename</i></dt> 
<dd>This causes the program to generate a file containing a PAM image that contains rank and file numbers for the tiles. It is simply an image whose width and height are the number of horizontal and vertical slices, respectively, in which each tuple is just the row and column number of that tuple. For example, if <b>pamdice</b> produces 3 slices across and 2 down, the image looks like this:  <pre>        (0,0) (0,1) (0,2)
        (1,0) (1,1) (1,2)
    </pre> <p>The depth of the image is 2, the tuple type is 'grid_coord' (a tuple type invented for use with <b>pamdice</b> and <b>pamundice</b>), and the maxval is 255 unless the height or width is greater than 256, in which case it is 65535.</p> <p>This image can be useful as input to <b>pamundice</b>, particularly after doing transformations on it. The prime example of such usage is in flipping a large image. You can dice the image with <b>pamdice</b>, then flip each of the tiles produced (with <b>pamflip</b>), then flip the index image (again with <b>pamflip</b>), then use <b>pamundice</b> with the flipped tiles and the flipped index image to generate a flipped version of the original large image.</p> <p>This option was new in Netpbm 11.10 (March 2025).</p>  </dd> 
<dt><b>-dry-run</b></dt> 
<dd>This makes <b>pamdice</b> skip creating the output tile images. It still creates the list file (with <b>-listfile</b>) and the index file (with <b>-indexfile</b>) and checks for most errors. <p>This option was new in Netpbm 11.10 (March 2025).</p>  </dd> 
<dt><b>-verbose</b></dt> 
<dd>Print information about the processing to Standard Error.    </dd>
</dl> <h2>HISTORY</h2>
<p><b>pamdice</b> was new in Netpbm 9.25 (March 2002).</p>
<p>Before Netpbm 10.29 (August 2005), there was a limit of 100 slices in each <br/> direction, and the output file names always used two digits for the slice <br/> number.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pamundice/">pamundice</a></b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1), <b>pamcat</b>(1), <b><a href="/docs/linux/man/1-pgmslice/">pgmslice</a></b>(1), <b><a href="/docs/linux/man/1-ppmglobe/">ppmglobe</a></b>(1) <b><a href="/docs/linux/man/1-pamflip/">pamflip</a></b>(1) <b>pnm</b>(1) <b>pam</b>(1)</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamdice.html</b></dd>
</dl>
