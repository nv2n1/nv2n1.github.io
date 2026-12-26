---

title: "pamundice(1)"
name: "pamundice"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamundice/"
description: "pamundice – combine grid of images (tiles) into one"
---

<p>pamundice – combine grid of images (tiles) into one</p>
 <h2>EXAMPLE</h2>
<pre>    $ pamdice myimage.ppm -outstem=myimage_part -width=1000 -height=1000
    $ pamundice myimage_part_%1d_%1a.ppm -across=10 -down=8 &gt;myimage.ppm
    $ pamundice myimage_part_%2a -across=13 -hoverlap=9

</pre>
<p>See <a href="pamdice.html#example">pamdice</a> for more examples.</p>
 <h2>SYNOPSIS</h2>
<p>pamundice</p><p>{ [-across=n]</p><p>[-down=n] , -indexfile=pamfilename }</p><p>[-hoverlap=pixels]</p><p>[-voverlap=pixels]</p><p>[-verbose]</p><p>{input_filename_pattern, -listfile=textfilename}</p><p>You can use the minimum unique abbreviation of the options. You can use two hyphens instead of one. You can separate an option name from its value with white space instead of an equals sign.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamundice</b> reads a bunch of Netpbm images as input and combines them as a grid of tiles into a single output image of the same kind on Standard Output.</p>
<p>You can optionally make the pieces overlap.</p>
<p>The pieces don't have to be distinct; you can make a single input image appear multiple places in the output grid.</p>

<p>The images can either be in files whose names indicate where they go in the output (e.g. 'myimage_part_03_04' could be the image for Row 3, Column 4 - see the <i>input_filename_pattern</i> argument) or listed in a file, with a <b>-listfile</b> option.</p>
<p>The input images must all have the same format (PAM, PPM, etc.) and maxval and for PAM must have the same depth and tuple type. All the images in a rank (horizontal row of tiles) must have the same height. All the images in a file (vertical column of tiles) must have the same width. But it is not required that every rank have the same height or every file have the same width.</p>
<p><b>pamdice</b> is the inverse of <b>pamundice</b>. You can use <b>pamundice</b> to reassemble an image sliced up by <b>pamdice</b>. You can use <b>pamdice</b> to recreate the tiles of an image created by <b>pamundice</b>, but to do this, the original ranks must all have been the same height except for the bottom one and the original files must all have been the same width except the right one.</p>
<p>One use for this is to process an image in pieces when the whole image is too large to process. For example, you might have an image so large that an image editor can't read it all into memory or processes it very slowly. You can split it into smaller pieces with <b>pamdice</b>, edit one at a time, and then reassemble them with <b>pamundice</b>.</p>
<p>Of course, you can also use <b>pamundice</b> to compose various kinds of checkerboard images, for example, you could write a program to render a chessboard by computing an image of each square, then using <b>pamundice</b> to assemble them into a board.</p>

<p>An alternative to join images in a single direction (i.e. a single rank or a single file) is <b>pamcat</b>. <b>pamcat</b> provides alternative ways to identify the input images: you can supply them serially on Standard Input or list them by name as command line arguments.</p>
<p>To join piecewise photographs, use <b>pnmstitch</b> instead of <b>pamundice</b>, because it figures out where the pieces overlap, even if they don't overlap exactly vertically or horizontally.</p>
<p>To create an image of the same tile repeated in a grid, that's <b>pnmtile</b>.</p>
<p><b>pnmindex</b> does a similar thing to <b>pamundice</b>: it combines a bunch of small images in a grid into a big one. But its purpose is to produce an index image of the input images. So it leaves space between them and has labels for them, for example.</p>

 <h2>ARGUMENTS</h2>
<p>Unless you use a <b>-listfile</b> option, there is one non-option argument, and it is mandatory: <i>input_filename_pattern</i>. This tells <b>pamundice</b> what files contain the input tiles.</p>
<p><b>pamundice</b> reads the input images from files which are named with a pattern that indicates their positions in the combined image. For example, <b>tile_00_05.ppm</b> could be the 6th tile over in the 1st rank, while <b>tile_04_01</b> is the 2nd tile over in the 5th rank.</p>
<p>(But see <b>-indexfile</b>, which can cause the tiles to be rearranged so that the file whose name indicates it is the 6th tile over in the 1st rank could actually be placed by <b>pamundice</b> in any arbitrary position in its output).</p>

<p>You cannot supply any of the data on Standard Input, and the files must be the kind that <b>pamundice</b> can close and reopen and read the same image a second time (e.g. a regular file is fine; a named pipe is probably not).</p>
<p><i>input_filename_pattern</i> is a printf-style pattern. (See the standard C library <b>printf</b> subroutine). For the example above, it would be <b>tile_%2d_%2a.ppm</b>. The only possible conversion specifiers are:</p>

<dl> 
<dt><b>d</b></dt> 
<dd>&quot;down&quot;: The rank (row) number, starting with 0.  </dd> 
<dt><b>a</b></dt> 
<dd>&quot;across&quot;: The file (column) number, starting with 0.  </dd> 
<dt><b>%</b></dt> 
<dd>The per cent character (%).   </dd>
</dl>
<p>The number between the % and the conversion specifier is the precision and is required. It says how many characters of the file name are described by that conversion. The rank or file number is filled with leading zeroes as necessary.</p>
<p>So the example <b>tile_%2d_%2a.ppm</b> means to get the name of the file that contains the tile at Rank 0, File 5, you:</p>

<ul> <li>replace the &quot;%2d&quot; with the rank number, as a 2 digit decimal number: &quot;00&quot;  </li> <li>Replace the &quot;%2a&quot; with the file number, as a 2 digit decimal number: &quot;05&quot;  </li>
</ul>
<p>Note that this particular pattern describes file names that <b>pamdice</b> produces, except that the precision may be more or less. (See the <b>-numberwidth</b> option of <b>pamdice</b>).</p>
<p>Note that a pattern with no %d or no %a effects a replication.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamundice</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-across=</b><i>N</i></dt> 
<dd>This is the number of tiles across in the grid, i.e. the number of tiles in each rank, or the number of files. <p>You cannot specify this together with <b>-indexfile</b>.</p> <p>Default is 1.</p>  </dd> 
<dt><b>-down=</b><i>N</i></dt> 
<dd>This is the number of tiles up and down in the grid, i.e. the number of tiles in each file, or the number of ranks. <p>You cannot specify this together with <b>-indexfile</b>.</p> <p>Default is 1.</p>  </dd> 
<dt><b>-hoverlap=</b><i>pixels</i></dt> 
<dd>This is the amount in pixels to overlap the tiles horizontally. <b>pamundice</b> clips this much off the right edge of every tile before joining it to the adjacent image to the right. The tiles along the right edge remain whole. <p>There must not be any input image narrower than this.</p> <p>Note that this undoes the effect of the same <b>-hoverlap</b> option of <b>pamdice</b>.</p> <p>Default is zero -- no overlap.</p>  </dd> 
<dt><b>-voverlap=</b><i>pixels</i></dt> 
<dd>This is analogous to <b>-hoverlap</b>, but <b>pamundice</b> clips the bottom edge of each image before joining it to the one below.  </dd> 
<dt><b>-listfile=</b><i>textfilename</i></dt> 
<dd>This option names a file that contains the names of all the input files. This is an alternative to specifying a file name pattern as an argument. <p>The named file contains file names, one per line. Each file contains the <br/> image for one tile, in row-major order, top to bottom, left to right. So <br/> the first file is the upper left tile, the second is the one to right of <br/> that, etc. The number of lines in the file must be equal to the number of <br/> tiles in the output, the product of the <b>-across</b> and <b>-down</b> <br/> values.</p> <p>The file names have no meaning to <b>pamundice</b>. You can list the same <br/> file multiple times to have identical tiles in the output.</p> <p>If you create the tile files with <b>pamdice</b>, you can use the <b>-listfile</b> option of <b>pamdice</b> to produce a suitable list file for reassembling the tiles into the same positions they had in the original large image.</p> <p>You cannot specify this together with <b>-indexfile</b>.</p> <p>This option was new in Netpbm 10.90 (March 2020).</p>  </dd> 
<dt><b>-indexfile=</b><i>pamfilename</i></dt> 
<dd>This option names a file that contains a PAM image that tells which tile files to put where in the assembled output. See the <b>pamdice</b> <b>-indexfile</b> option for details on its format. <p>A typical way to generate an index image to use with <b>pamundice</b> is to use the <b>-indexfile</b> option of <b>pamdice</b>, and then possibly manipulate the resulting index image with other Netpbm tools.</p> <p>While the sample values in the index image are defined to be rank and file positions in some original large image, and so are documented in those terms, in practice, <b>pamundice</b> doesn't assign any meaning to the numbers -- they are just substitutions for two variables in the input file name pattern (given as a program argument).</p> <p>The maxval of the index image is irrelevant, except that no sample in the index image can be greater than it.</p> <p>The depth of the index file must be at least two (rank and file), but the program ignores any additional planes.</p> <p>The program ignores the tuple type.</p> <p>If you don't specify this option, the position of a tile in the ouput is given directly by the rank and file portions of the tile file name, or if you specify <b>-listfile</b>, by order in which the tile files are listed in the list file.</p> <p>You cannot specify this together with <b>-listfile</b>, <b>-down</b>, or <b>-across</b>.</p> <p>This option was new in Netpbm 11.10 (March 2025).</p>  </dd> 
<dt><b>-verbose</b></dt> 
<dd>This says to print information about the processing to Standard Error.     </dd>
</dl> <h2>Usage</h2>
<p>Here is an example of using a list file:</p>

<pre>    
    Example usage of -listfile:
    pamdice -width=100 -height=100 -outstem=img_part -listfile=listfile \
        img.ppm
    pamundice -listfile=listfile -across=6 -down=4 &gt; img_copy.ppm
    
</pre>
<p>Note that in the above example, you have to know somehow that you got 6 files and 4 ranks from <b>pamdice</b> and then specify the correct <b>-across</b> and <b>-down</b> options on <b>pamundice</b>. A slight error ruins the process. A better way is to use <b>-indexfile</b>:</p>

<pre>  
    pamdice -width=100 -height=100 -outstem=img_part \
    	  -numberwidth=3 -indexfile=index.pam img.pam
    pamundice -indexfile=index.pam img_part_%3d_%3a.pam &gt; img_copy.pam
  
</pre>

<p>Here is an example of flipping a large image. <b>pamflip</b> often requires the entire image to be in real memory at once, which can be impossible or impractical with a very large image. This method does it in smaller pieces so as to require less memory:</p>

<pre>  
    Example of -indexfile with pamflip operation:
    
    pamdice -width=2500 -height=2500 -outstem=tile \
    	  -numberwidth=3 -indexfile=index.pam hugeImage.ppm
    
    # flip every tile
    for tile in tile_???_???.ppm
    do
        pamflip -r180 $tile &gt; ${tile%.ppm}.flipped.ppm
    done
    
    # flip indexfile  - Simply apply the same flip operation
    pamflip -r180 index.pam &gt; index_flipped.pam
    
    pamundice -indexfile=index_flipped.pam tile_%3d_%3a.flipped.ppm \
        &gt; hugeImage_flipped.ppm
  
</pre>

 <h2>HISTORY</h2>
<p><b>pamundice</b> was new in Netpbm 10.39 (June 2007). Before that, <b>pamcat</b> is the best substitute.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pamdice/">pamdice</a></b>(1), <b>pamcat</b>(1), <b><a href="/docs/linux/man/1-pnmindex/">pnmindex</a></b>(1), <b><a href="/docs/linux/man/1-pnmtile/">pnmtile</a></b>(1), <b><a href="/docs/linux/man/1-pnmtile/">pnmtile</a></b>(1), <b>pnm</b>(1), <b>pam</b>(1)</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamundice.html</b></dd>
</dl>
