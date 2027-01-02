---
title: "pgperl(3)"
name: "pgperl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgperl/"
description: "PGPLOT – allow subroutines in the PGPLOT graphics library to be called from Perl."
---

<p>PGPLOT – allow subroutines in the PGPLOT graphics library to be called from Perl.</p> <h2>SYNOPSIS</h2>
<pre><code> use PGPLOT;
 pgbegin(0,"/xserve",1,1);
 pgenv(1,10,1,10,0,0);
 pglabel('X','Y','My plot');
 pgpoint(7,[2..8],[2..8],17);
 # etc...
 pgend;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to the PGPLOT graphics library. To obtain the library and its manual, see &quot;OBTAINING PGPLOT&quot;.</p>
<p>For every PGPLOT function the module provides an equivalent Perl function with the same arguments. Thus the user of the module should refer to the PGPLOT manual to learn all about how to use PGPLOT and for the complete list of available functions. Note that PGPLOT is at its heart a Fortran library, so the documentation describes the Fortran interface.</p>
<p>Also refer to the extensive set of test scripts (<i>t/t*.t</i>) included in the module distribution for examples of usage of all kinds of PGPLOT routines.</p>
<p>How the function calls map on to Perl calls is detailed below.</p> <h3>Argument Mapping - Simple Numbers And Arrays</h3>
<p>This is more or less as you might expect - use Perl scalars and Perl arrays in place of FORTRAN/C variables and arrays.</p>
<p>Any FORTRAN REAL/INTEGER/CHARACTER* scalar variable maps to a Perl scalar (Perl doesn't care about the differences between strings and numbers and ints and floats).</p>
<p>Thus you can say:</p>
<p>To draw a line to point (42,$x):</p>

<pre> pgdraw(42,$x);
</pre>
<p>To plot 10 points with data in Perl arrays @x and @y with plot symbol no. 17. Note the Perl arrays are passed by reference:</p>

<pre> pgpoint(10, \@x, \@y, 17);
</pre>
<p>You can also use the old Perl4 style:</p>

<pre> pgpoint(10, *x, *y, 17);
</pre>
<p>but this is deprecated in Perl5.</p>
<p>Label the axes:</p>

<pre> pglabel(&quot;X axis&quot;, &quot;Data units&quot;, $label);
</pre>
<p>Draw ONE point, see how when &quot;N=1&quot; pgpoint() can take a scalar as well as a array argument:</p>

<pre>  pgpoint(1, $x, $y, 17);
</pre> <h3>Argument Mapping - Images And 2d Arrays</h3>
<p>Many of the PGPLOT commands (e.g. &quot;pggray&quot;) take 2D arrays as arguments. Several schemes are provided to allow efficient use from Perl:</p>
<dl> 
<dt>1.</dt> 
<dd>Simply pass a reference to a 2D array, e.g:  <pre>  # Create 2D array
  $x=[];
  for($i=0; $i&lt;128; $i++) {
     for($j=0; $j&lt;128; $j++) {
       $$x[$i][$j] = sqrt($i*$j);
     }
  }
  pggray( $x, 128, 128, ...);
    </pre> </dd> 
<dt>2.</dt> 
<dd>Pass a reference to a 1D array:  <pre>  @x=();
  for($i=0; $i&lt;128; $i++) {
     for($j=0; $j&lt;128; $j++) {
       $x[$i][$j] = sqrt($i*$j);
     }
  }
  pggray( \@x, 128, 128, ...);
    </pre> <p>Here @x is a 1D array of 1D arrays. (Confused? - see <b><a href="/docs/linux/man/1-perldata/">perldata</a></b>(1)). Alternatively @x could be a flat 1D array with 128x128 elements, 2D routines such as pggray() etc. are programmed to do the right thing as long as the number of elements match.</p> </dd> 
<dt>3.</dt> 
<dd>If your image data is packed in raw binary form into a character string you can simply pass the raw string. e.g.:  <pre>   read(IMG, $img, 32768);
   pggray($img, $xsize, $ysize, ...);
    </pre> <p>Here the read() function reads the binary data from a file and the pggray() function displays it as a grey-scale image.</p> <p>This saves unpacking the image data in to a potentially very large 2D perl array. However the types must match. The string must be packed as a &quot;f*&quot; for example to use &quot;pggray&quot;. This is intended as a short-cut for sophisticated users. Even more sophisticated users will want to download the &quot;PDL&quot; module which provides a wealth of functions for manipulating binary data.</p> <p><i>Please Note</i>: As PGPLOT is a Fortran library it expects its images to be be stored in row order. Thus a 1D list is interpreted as a sequence of rows end to end. Perl is similar to C in that 2D arrays are arrays of pointers thus images end up stored in column order.</p> <p>Thus using perl multidimensional arrays the coordinate ($i,$j) should be stored in $img[$j][$i] for things to work as expected, e.g:</p>  <pre>   $img = [];
   for $j (0..$nx-1) for $i (0..$ny-1) {
      $$img[$j][$i] = whatever();
   }}
   pggray($$img, $nx, $ny, ...);
    </pre> <p>Also PGPLOT displays coordinate (0,0) at the bottom left (this is natural as the subroutine library was written by an astronomer!).</p> </dd>
</dl> <h3>Argument Mapping - Function Names</h3>
<p>Some PGPLOT functions (e.g. &quot;pgfunx&quot;) take functions as callback arguments. In Perl simply pass a subroutine reference or a name, e.g.:</p>

<pre> # Anonymous code reference:
 pgfunx(sub{ sqrt($_[0]) },  500, 0, 10, 0);
 # Pass by ref:
 sub foo {
   my $x=shift;
   return sin(4*$x);
 }
 pgfuny(\&amp;foo, 360, 0, 2*$pi, 0);
 # Pass by name:
 pgfuny(&quot;foo&quot;, 360, 0, 2*$pi, 0);
</pre> <h3>Argument Mapping - General Handling Of Binary Data</h3>
<p>In addition to the implicit rules mentioned above PGPLOT now provides a scheme for explicitly handling binary data in all routines.</p>
<p>If your scalar variable (e.g. $x) holds binary data (i.e. 'packed') then simply pass PGPLOT a reference to it (e.g. &quot;\$x&quot;). Thus one can say:</p>

<pre>   read(MYDATA, $wavelens, $n*4);
   read(MYDATA, $spectrum, $n*4);
   pgline($n, \$wavelens, \$spectrum);
</pre>
<p>This is very efficient as we can be sure the data never gets copied and will always be interpreted as binary.</p>
<p>Again see the PDL module for sophisticated manipulation of binary data, since it takes great advantage of these facilities. See in particular PDL::Graphics::PGPLOT.</p>
<p>Be VERY careful binary data is of the right size or your segments might get violated.</p> <h2>DEBUGGING</h2>
<p>As of 2.34, there is a &quot;PGPLOT::set_debugging&quot; function (not exported). It takes an integer argument, and returns the previous value. When any PGPLOT function is called, if that level is &gt;= 1, the name of the function will be printed to standard error.</p> <h2>HISTORY</h2>
<p>Originally developed in the olden days of Perl4 (when it was known as 'pgperl' due to the necessity of making a special perl executable) PGPLOT is now a dynamically loadable perl module which interfaces to the FORTRAN graphics library of the same name.</p> <h2>OBTAINING PGPLOT</h2>
<p>PGPLOT is a FORTRAN library with C bindings, While the Perl module uses the latter, a FORTRAN compiler is still required to build the library.</p>
<p>The official library and the manual are available from &lt;http://astro.caltech.edu/~tjp/pgplot/&gt;</p>
<p>Building the library using the official distribution is arcane, tedious, and error-prone. Additionally, the official distribution lacks a number of bug fixes and additions provided by the community over the years.</p>
<p>A modern packaging (using the GNU autotools) of the more up-to-date code base is available from &lt;https://bitbucket.org/djerius/pgplot-autotool/downloads&gt;</p>
<p>The packaging has been tested on Linux and Mac OS X.</p>
<p>Source code is available at either of these sites</p>
<dl> 
<dt>&lt;https://github.com/djerius/pgplot-autotool&gt;</dt> 
 
<dt>&lt;https://bitbucket.org/djerius/pgplot-autotool/src&gt;</dt> 

</dl> <h3>Cygwin</h3>
<p>Build the pgplot library and install as above, but with these notes in mind.</p>
<p>Edit drivers.list to enable the drivers you wish but uncommenting desired drivers by removing the leading ! on the line. Here are the ones used by a previous PDL maintainer:</p>

<pre>  $ grep -v '^!' drivers.list
    LXDRIV 0 /LATEX     LaTeX picture environment
    NUDRIV 0 /NULL      Null device (no output)                           Std F77
    PPDRIV 1 /PPM       Portable Pixel Map file, landscape
    PPDRIV 2 /VPPM      Portable PIxel Map file, portrait
    PSDRIV 1 /PS        PostScript printers, monochrome, landscape        Std F77
    PSDRIV 2 /VPS       Postscript printers, monochrome, portrait         Std F77
    PSDRIV 3 /CPS       PostScript printers, color, landscape             Std F77
    PSDRIV 4 /VCPS      PostScript printers, color, portrait              Std F77
    TTDRIV 5 /XTERM     XTERM Tektronix terminal emulator                 Std F77
    WDDRIV 1 /WD        X Window dump file, landscape
    WDDRIV 2 /VWD       X Window dump file, portrait
    XWDRIV 1 /XWINDOW   Workstations running X Window System              C
    XWDRIV 2 /XSERVE    Persistent window on X Window System              C
  $ vi sys_cygwin/g77_gcc.conf
  # This diff command shows the lines that need changing
  $ diff g77_gcc.conf*
  12c12
  &lt;    XINCL=&quot;-I/usr/X11R6/include&quot;
  ---
  &gt;    XINCL=&quot;-I/usr/X11R6.4/include&quot;
  48c48
  &lt;    FFLAGD=&quot;-fno-backslash -I/usr/include&quot;
  ---
  &gt;    FFLAGD=&quot;-fno-backslash&quot;
  58c58
  &lt;    CFLAGC=&quot;-DPG_PPU -O2 -DNOMALLOCH -I. -I/usr/include&quot;
  ---
  &gt;    CFLAGC=&quot;-DPG_PPU -O2 -DNOMALLOCH -I.&quot;
  75c75
  &lt;    LIBS=&quot;-L/usr/X11R6/lib -lX11 -lpng -lz&quot;
  ---
  &gt;    LIBS=&quot;-L/usr/X11R6.4/lib -lX11&quot;
  $ ~/pgplot/makemake ~/pgplot cygwin
  $ make
  $ make clean
  $ make cpg
  $ PGPLOT_DIR=&quot;/usr/local/pgplot/&quot;; export PGPLOT_DIR
</pre>
<p>Be sure to add &quot;PGPLOT_DIR&quot; to your environment and add it to your PATH as well.</p>
<p>NOTE: if problems occur, you may need to &quot;rebaseall&quot; your libraries.</p> <h2>PNG OUTPUT</h2>
<p>If PGPLOT does not write out PNG files, check these things. First, when compiling the pgplot libraries, make sure you uncomment the PNG entries in the <i>drivers.list</i> file. Then when running 'make' you probably got an error like</p>

<pre>  C&lt;make: *** No rule to make target `png.h', needed by `pndriv.o'.  Stop.&gt;
</pre>
<p>To fix this, find the line in the 'makefile' that starts with 'pndriv.o:' (it's near the bottom). Change, for example, ./png.h to /usr/include/png.h, if that is where your header files are (you do have the libpng and libz devel packages, don't you?). Do this for all four entries on that line, then go back and run &quot;make&quot;.</p>
<p>Second, if you already have the PGPLOT Perl module and PDL installed, you probably tried to write out a PNG file and got fatal error message like:</p>

<pre>  C&lt;undefined symbol: png_create_write_struct&gt;
</pre>
<p>This is because the PGPLOT Perl module does not automatically link against the png and z libraries. So when you are installing the PGPLOT Perl module (version 2.19) from CPAN, don't do &quot;install PGPLOT&quot;, but just do &quot;get PGPLOT&quot;. Then exit from CPAN and manually install PGPLOT, calling the makefile thusly:</p>

<pre>  C&lt;perl Makefile.PL EXLIB=png,z EXDIR=/usr/lib&gt;
</pre>
<p>assuming that there exist files such as /usr/lib/libpng.so.*, /usr/lib/libz.so.*. Then do the standard &quot;make;make test;make install;&quot; sequence. Now you can write png files from PDL!</p> <h2>AUTHORS</h2>
<p>Karl Glazebrook &lt;kgb@aaoepp.aao.gov.au&gt;</p>
