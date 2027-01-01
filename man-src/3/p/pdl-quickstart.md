---
title: "PDL::QuickStart(3)"
name: "pdl-quickstart"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-quickstart/"
description: "PDL::QuickStart – Quick introduction to PDL features."
---

<p>PDL::QuickStart – Quick introduction to PDL features.</p> <h2>SYNOPSIS</h2>
<pre><code>A brief summary of the main PDL features and how to use them.</code></pre><h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>Perl is an extremely good and versatile scripting language, well suited to beginners and allows rapid prototyping. However the Perl core does not support data structures which allow doing fast number crunching.</p>
<p>With the development of Perl v5, Perl acquired 'Objects'. To put it simply, users can define their own special data types, and write custom routines to manipulate them either in low level languages (C and Fortran) or in Perl itself.</p>
<p>This has been fully exploited by the PerlDL developers. The 'PDL' module is a complete Object-Oriented extension to Perl (although you don't have to know what an object is to use it) which allows large N-dimensional data sets, such as large images, spectra, time series, etc to be stored <b>efficiently</b> and manipulated <b>en masse</b>. For example with the PDL module we can write the Perl code &quot;$x = $y + $z&quot;, where $y and $z are large datasets (e.g. 2048x2048 images), and get the result in only a fraction of a second.</p>
<p>PDL variables (or 'ndarrays' as they have come to be known) support a wide range of fundamental data types - arrays can be bytes, short integers (signed or unsigned), long integers, floats or double precision floats. And because of the Object-Oriented nature of PDL new customised datatypes can be derived from them.</p>
<p>As well as the PDL modules, that can be used by normal Perl programs, PerlDL comes with a command line Perl shell, called 'perldl', which supports command line editing. In combination with the various PDL graphics modules this allows data to be easily played with and visualised.</p> <h3>Help</h3>
<p>PDL contains extensive user documentation, available both within the <i>perldl</i> shell and from the command line, using the &quot;pdldoc&quot; program. &quot;pdldoc&quot; is the PDL equivalent of &quot;perldoc -f&quot;. You can also point a browser to &lt;https://metacpan.org/pod/PDL&gt;.</p>
<p>For further information try either of:</p>

<pre> pdl&gt; help help
 $ pdldoc
</pre>
<p>If you want to delve into the internals of PDL, check out the Developer Guide.</p> <h3>Perl Datatypes and how PDL extends them</h3>
<p>The fundamental Perl data structures are scalar variables, e.g. $x, which can hold numbers or strings, lists or arrays of scalars, e.g. @x, and associative arrays/hashes of scalars, e.g. %x.</p>
<p>Perl v5 introduces to Perl data structures and objects. A simple scalar variable $x can now be a user-defined data type or full blown object (it actually holds a reference (a smart &quot;pointer&quot;) to this but that is not relevant for ordinary use of perlDL)</p>
<p>The fundamental idea behind perlDL is to allow $x to hold a whole 1D spectrum, or a 2D image, a 3D data cube, and so on up to large N-dimensional data sets. These can be manipulated all at once, e.g. &quot;$x = $y + 2&quot; does a vector operation on each value in the spectrum/image/etc.</p>
<p>You may well ask: &quot;Why not just store a spectrum as a simple Perl @x style list with each pixel being a list item?&quot; The two key answers to this are <i>memory</i> and <i>speed</i>. Because we know our spectrum consists of pure numbers we can compactly store them in a single block of memory corresponding to a C style numeric array. This takes up a LOT less memory than the equivalent Perl list. It is then easy to pass this block of memory to a fast addition routine, or to any other C function which deals with arrays. As a result perlDL is very fast --- for example one can multiply a 2048*2048 image in exactly the same time as it would take in C or FORTRAN (0.1 sec on my SPARC). A further advantage of this is that for simple operations (e.g. &quot;$x += 2&quot;) one can manipulate the whole array without caring about its dimensionality.</p>
<p>I find when using perlDL it is most useful to think of standard Perl @x variables as &quot;lists&quot; of generic &quot;things&quot; and PDL variables like $x as &quot;arrays&quot; which can be contained in lists or hashes. Quite often in my perlDL scripts I have @x contain a list of spectra, or a list of images (or even a mix!). Or perhaps one could have a hash (e.g. %x) of images... the only limit is memory!</p>
<p>perlDL variables support a range of data types - arrays can be bytes, short integers (signed or unsigned), long integers, floats or double precision floats.</p> <h3>Usage</h3>
<p>PerlDL is loaded into your Perl script using this command:</p>

<pre> use PDL;  # in Perl scripts: use the standard perlDL modules
</pre>
<p>There are also a lot of extension modules, eg PDL::Graphics::TriD. Most of these (but not all as sometimes it is not appropriate) follow a standard convention. If you say:</p>

<pre> use PDL::Graphics::TriD;
</pre>
<p>You import everything in a standard list from the module. Sometimes you might want to import nothing (e.g. if you want to use OO syntax all the time and save the import tax). For these you say:</p>

<pre> use PDL::Graphics::TriD qw();
</pre>
<p>And the empty qw() quotes are recognised as meaning 'nothing'. You can also specify a list of functions to import in the normal Perl way.</p>
<p>There is also an interactive shell, perldl, see <i>perldl</i> for details.</p> <h3>To create a new PDL variable</h3>
<p>Here are some ways of creating a PDL variable:</p>

<pre> $x = pdl [1..10];             # 1D array
 $x = pdl (1,2,3,4);           # Ditto
 $x = pdl '[1 2 3 4]';         # Ditto
 $y = pdl [[1,2,3],[4,5,6]];   # 2D 3x2 array
 $y = pdl '[1 2 3; 4 5 6]';    # Ditto
 $y = pdl q[1,2,3; 4,5,6];     # Ditto
 $y = pdl &lt;&lt;NEWPDL             # Ditto
   [1 2 3]
   [4 5 6]
 NEWPDL
 $c = pdl q[1 -2];             # 2-element ndarray containing 1 and -2
 $c = pdl q[1 - 2];            # 2-element ndarray containing 1 and -2
 $y = pdl 42                   # 0-dimensional scalar
 $c = pdl $x;                  # Make a new copy
 $d = byte [1..10];            # See &quot;Type conversion&quot;
 $e = zeroes(3,2,4);           # 3x2x4 zero-filled array
 
 $c = rfits $file;             # Read FITS file
 
 @x = ( pdl(42), zeroes(3,2,4), rfits($file) ); # Is a LIST of PDL variables!
</pre>
<p>The <b>pdl()</b> function is used to initialise a PDL variable from a scalar, list, list reference, another PDL variable, or a properly formatted string.</p>
<p>In addition all PDL functions automatically convert normal Perl scalars to PDL variables on-the-fly.</p>
<p>(also see &quot;Type Conversion&quot; and &quot;Input/Output&quot; sections below)</p> <h3>Arithmetic (and boolean expressions)</h3>
<pre> $x = $y + 2; $x++; $x = $y / $c;     # Etc
 $c = sqrt($x); $d = log10($y + 100); # Etc
 $e = $x &gt; 42; # Vector conditional
 $e = 42*($x &gt; 42) + $x*($x &lt;= 42); # Cap top
 $y = $x-&gt;log10 unless any ($x &lt;= 0); # avoid floating point error
 $x = $x / ( max($x) - min($x) );
 $f = where($x, $x &gt; 10); # where returns an ndarray of elements for
                          # which the condition is true
 print $x; # $x in string context prints it in a N-dimensional format
</pre>
<p>(and other Perl operators/functions)</p>
<p>When using ndarrays in conditional expressions (i.e. &quot;if&quot;, &quot;unless&quot; and &quot;while&quot; constructs) only ndarrays with exactly one element are allowed, e.g.</p>

<pre> $x = pdl (1,0,0,1);
 print &quot;is set&quot; if $x-&gt;index(2);
</pre>
<p>Note that the boolean operators return in general multi-element ndarrays. Therefore, the following will raise an error</p>

<pre> print &quot;is ok&quot; if $x &gt; 3;
</pre>
<p>since &quot;$x &gt; 3&quot; is an ndarray with 4 elements. Rather use all or any to test if all or any of the elements fulfill the condition:</p>

<pre> print &quot;some are &gt; 3&quot; if any $x &gt; 3;
 print &quot;can't take logarithm&quot; unless all $x &gt; 0;
</pre>
<p>There are also many predefined functions, which are described on other man pages. Check PDL::Index.</p> <h3>Matrix functions</h3>
<p>'x' is hijacked as the matrix multiplication operator. e.g. &quot;$c = $x x $y&quot;;</p>
<p>perlDL is row-major not column major so this is actually &quot;c(i,j) = sum_k x(k,j) y(i,k)&quot; - but when matrices are printed the results will look right. Just remember the indices are reversed. e.g.:</p>

<pre> $x = [                   $y = [
       [ 1  2  3  0]            [1 1]
       [ 1 -1  2  7]            [0 2]
       [ 1  0  0  1]            [0 2]
      ]                         [1 1]
                               ]
 gives $c = [
             [ 1 11]
             [ 8 10]
             [ 2  2]
            ]
</pre>
<p>Note: <b>transpose()</b> does what it says and is a convenient way to turn row vectors into column vectors.</p> <h3>How to write a simple function</h3>
<pre> sub dotproduct {
     my ($x,$y) = @_;
     return sum($x*$y) ;
 }
 1;
</pre>
<p>If put in file dotproduct.pdl would be autoloaded if you are using PDL::AutoLoader (see below).</p>
<p>Of course, this function is already available as the inner function, see PDL::Primitive.</p> <h3>Type Conversion</h3>
<p>Default for <b>pdl()</b> is double. Conversions are:</p>

<pre> $x = float($y);
 $c = long($d);   # &quot;long&quot; is generally a 4 byte int
 $d = byte($x);
</pre>
<p>Also <b>double()</b>, <b>short()</b>, <b>ushort()</b>, <b>indx()</b>.</p>

<pre>  NOTE: The indx() routine is a special integer type that
  is the correct size for a PDL index value (dimension size,
  index, or offest) which can be either a 32bit (long) or
  64bit (longlong) quantity depending on whether the perl
  is built with 32bit or 64bit support.
</pre>
<p>These routines also automatically convert Perl lists to allow the convenient shorthand:</p>

<pre> $x = byte [[1..10],[1..10]];  # Create 2D byte array
 $x = float [1..1000];         # Create 1D float array
</pre>
<p>etc.</p> <h3>Printing</h3>
<p>Automatically expands array in N-dimensional format:</p>

<pre> print $x;
 $y = &quot;Answer is = $x &quot;;
</pre> <h3>Sections</h3>
<p>PDL has very powerful multidimensional slicing and sectioning operators; see the <b>PDL::Slices</b>(3) man page for details; we'll describe the most important one here.</p>
<p>PDL shows its Perl/C heritage in that arrays are zero-offset. Thus a 100x100 image has indices &quot;0..99,0..99&quot;. (The convention is that the <i>center</i> of pixel (0,0) is at coordinate (0.0,0.0). All PDL graphics functions conform to this definition and hide away the unit offsets of, for example, the PGPLOT FORTRAN library.</p>
<p>Following the usual convention coordinate (0,0) is displayed at the bottom left when displaying an image. It appears at the top left when using &quot;&quot;print $x&quot;&quot; etc.</p>
<p>Simple sectioning uses a syntax extension to Perl, PDL::NiceSlice, that allows you to specify subranges via a null-method modifier to a PDL:</p>

<pre>  $g = $f-&gt;($x1:$x2,$y1:$y2,($z1)); # Take subsection
</pre>
<p>Here, $f is a 3-dimensional variable, and $g gets a planar cutout that is defined by the limits $x1, $x2, $y1, $y2, at the location $z1. The parenthesis around $z1 cause the trivial index to be omitted -- otherwise $g would be three-dimensional with a third dimension of order 1.</p>
<p>You can put PDL slices on either side of the element-wise assignment operator &quot;.=&quot;, like so:</p>

<pre>  # Set part of $bigimage to values from $smallimage
  $bigimage-&gt;($xa:$xb,$ya:$yb) .= $smallimage;
</pre>
<p>Some other miscellany:</p>

<pre> $c   = nelem($x); # Number of pixels
 $val = at($object, $x,$y,$z...)    # Pixel value at position, as a Perl scalar
 $val = $object-&gt;at($x,$y,$z...)    # equivalent (method syntax OK)
 $y   = xvals($x); # Fill array with X-coord values (also yvals(), zvals(),
                   # axisvals($x,$axis) and rvals() for radial distance
                   # from centre).
</pre> <h3>Input/Output</h3>
<p>The &quot;PDL::IO&quot; modules implement several useful IO format functions. It would be too much to give examples of each, but you can find a nice overview at PDL::IO. Here is a sample of some of the supported IO formats in PDL.</p>
<dl> 
<dt>PDL::IO::Misc</dt> 
<dd>Ascii, FITS and FIGARO/NDF IO routines.</dd> 
<dt>PDL::IO::FastRaw</dt> 
<dd>Using the raw data types of your machine, an unportable but blindingly fast IO format. Also supports memory mapping to conserve memory as well as get more speed.</dd> 
<dt>PDL::IO::FlexRaw</dt> 
<dd>General raw data formats. Like FastRaw, only better.</dd> 
<dt>PDL::IO::Pnm</dt> 
<dd>Portaple bitmap and pixmap support.</dd> 
<dt>PDL::IO::Pic</dt> 
<dd>Using the previous module and netpbm, makes it possible to easily write GIF, jpeg and whatever with simple commands.</dd>
</dl> <h3>Graphics</h3>
<p>The philosophy behind perlDL is to make it work with a variety of existing graphics libraries since no single package will satisfy all needs and all people and this allows one to work with packages one already knows and likes. Obviously there will be some overlaps in functionality and some lack of consistency and uniformity. However this allows PDL to keep up with a rapidly developing field - the latest PDL modules provide interfaces to OpenGL and VRML graphics!</p>
<dl> 
<dt>PDL::Graphics::Simple</dt> 
<dd>PDL::Graphics::Simple provides a simple library for line graphics and image display, giving a uniform plotting interface to PGPLOT, PLplot, Gnuplot, and Prima.</dd> 
<dt>PDL::Graphics::PLplot</dt> 
<dd>PLplot provides a simple library for creating graphics with multiple output drivers, including a direct-to-ndarray driver. <p>This module provides both high-level and low-level functionality built on PLplot. The low-level commands are pretty much direct bindings to PLplot's C interface. Read more at PDL::Graphics::PLplot.</p> </dd> 
<dt>PDL::Graphics::TriD</dt> 
<dd>See PDL::Graphics::TriD, this is a collection of 3D routines for OpenGL and (soon) VRML and other 3D formats which allow 3D point, line, and surface plots from PDL.</dd>
</dl> <h3>Autoloading</h3>
<p>See PDL::AutoLoader. This allows one to autoload functions on demand, in a way perhaps familiar to users of MatLab.</p>
<p>One can also write PDL extensions as normal Perl modules.</p> <h3>PDL shells</h3>
<p>The Perl script &quot;perldl&quot; provides a simple command line interface to PDL. If the latest Readlines/ReadKey modules have been installed &quot;perldl&quot; detects this and enables command line recall and editing. See the man page for details.</p>
<p>e.g.:</p>

<pre> % perldl
 perlDL shell v1.354
  PDL comes with ABSOLUTELY NO WARRANTY. For details, see the file
  'COPYING' in the PDL distribution. This is free software and you
  are welcome to redistribute it under certain conditions, see
  the same file for details.
 ReadLines, NiceSlice, MultiLines  enabled
 Reading PDL/default.perldlrc...
 Found docs database /home/pdl/dev/lib/perl5/site_perl/PDL/pdldoc.db
 Type 'help' for online help
 Type 'demo' for online demos
 Loaded PDL v2.4.9_003 (supports bad values)
 pdl&gt; $x = rfits 'm51.fits'
 Reading IMAGE data...
 BITPIX =  32  size = 147456 pixels
 Reading  589824  bytes
 BSCALE =  &amp;&amp;  BZERO =
 pdl&gt; use PDL::Graphics::Simple;
 pdl&gt; imag $x
 Displaying 384 x 384 image from 40 to 761, using 84 colors (16-99)...
</pre>
<p>You can also run it from the Perl debugger (&quot;perl -MPDL -d -e 1&quot;) if you want.</p>
<p>Miscellaneous shell features:</p>
<dl> 
<dt>p</dt> 
<dd>The shell aliases &quot;p&quot; to be a convenient short form of &quot;print&quot;, e.g.  <pre>   pdl&gt; p ones 5,3
   [
    [1 1 1 1 1]
    [1 1 1 1 1]
    [1 1 1 1 1]
   ]
    </pre> </dd> 
<dt>Initialization</dt> 
<dd>The files &quot;~/.perldlrc&quot; and &quot;local.perldlrc&quot; (in the current directory) are sourced if found. This allows the user to have global and local PDL code for startup.</dd> 
<dt>Help</dt> 
<dd>Type 'help'! One can search the PDL documentation, and look up documentation on any function.</dd> 
<dt>Escape</dt> 
<dd>Any line starting with the &quot;#&quot; character is treated as a shell escape. This character is configurable by setting the Perl variable $PERLDL_ESCAPE. This could, for example, be set in &quot;~/.perldlrc&quot;.</dd>
</dl> <h3>Overload operators</h3>
<p>The following builtin Perl operators and functions have been overloaded to work on PDL variables:</p>

<pre> + - * / &gt; &lt; &gt;= &lt;= &lt;&lt; &gt;&gt; &amp; | ^ == != &lt;=&gt; ** % ! ~
 sin log abs atan2 sqrt cos exp
</pre>
<p>[All the unary functions (sin etc.) may be used with <b>inplace()</b> - see &quot;Memory&quot; below.]</p> <h3>Object-Orientation and perlDL</h3>
<p>PDL operations are available as functions and methods. Thus one can derive new types of object, to represent custom data classes.</p>
<p>By using overloading one can make mathematical operators do whatever you please, and PDL has some built-in tricks which allow existing PDL functions to work unchanged, even if the underlying data representation is vastly changed! See PDL::Objects</p> <h3>Memory usage and references</h3>
<p>Messing around with really huge data arrays may require some care. perlDL provides many facilities to let you perform operations on big arrays without generating extra copies though this does require a bit more thought and care from the programmer.</p>
<p>NOTE: On some most systems it is better to configure Perl (during the build options) to use the system malloc() function rather than Perl's built-in one. This is because Perl's one is optimised for speed rather than consumption of virtual memory - this can result in a factor of two improvement in the amount of memory storage you can use. The Perl malloc in 5.004 and later does have a number of compile-time options you can use to tune the behaviour.</p>
<dl> 
<dt>Simple arithmetic</dt> 
<dd>If $x is a big image (e.g. occupying 10MB) then the command  <pre> $x = $x + 1;
    </pre> <p>eats up another 10MB of memory. This is because the expression &quot;$x+1&quot; creates a temporary copy of $x to hold the result, then $x is assigned a reference to that. After this, the original $x is destroyed so there is no <i>permanent</i> memory waste. But on a small machine, the growth in the memory footprint can be considerable. It is obviously done this way so &quot;$c=$x+1&quot; works as expected.</p> <p>Also if one says:</p>  <pre> $y = $x;     # $y and $x now point to same data
 $x = $x + 1;
    </pre> <p>Then $y and $x end up being different, as one naively expects, because a new reference is created and $x is assigned to it.</p> <p>However if $x was a huge memory hog (e.g. a 3D volume) creating a copy of it may not be a good thing. One can avoid this memory overhead in the above example by saying:</p>  <pre> $x++;
    </pre> <p>The operations &quot;++,+=,--,-=&quot;, etc. all call a special &quot;in-place&quot; version of the arithmetic subroutine. This means no more memory is needed - the downside of this is that if &quot;$y=$x&quot; then $y is also incremented. To force a copy explicitly:</p>  <pre> $y = pdl $x; # Real copy
    </pre> <p>or, alternatively, perhaps better style:</p>  <pre> $y = $x-&gt;copy;
    </pre> </dd> 
<dt>Functions</dt> 
<dd>Most functions, e.g. log(), return a result which is a transformation of their argument. This makes for good programming practice. However many operations can be done &quot;in-place&quot; and this may be required when large arrays are in use and memory is at a premium. For these circumstances the operator <b>inplace()</b> is provided which prevents the extra copy and allows the argument to be modified. eg:  <pre> $x = log($array);          # $array unaffected
 log( inplace($bigarray) ); # $bigarray changed in situ
    </pre> <p>WARNINGS:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The usual caveats about duplicate references apply.</dd> 
<dt>2.</dt> 
<dd>Obviously when used with some functions which can not be applied in situ (e.g. convolve()) unexpected effects may occur! We try to indicate inplace()-safe functions in the documentation.</dd> 
<dt>3.</dt> 
<dd>Type conversions, such asfloat(), may cause hidden copying.</dd>
</dl>  <h3>Ensuring ndarrayness</h3>
<p>If you have written a simple function and you don't want it to blow up in your face if you pass it a simple number rather than a PDL variable. Simply call the function <b>topdl()</b> first to make it safe. e.g.:</p>

<pre> sub myfiddle { my $pdl = topdl(shift); $pdl-&gt;fiddle_foo(...); ... }
</pre>
<p>topdl() does NOT perform a copy if a pdl variable is passed - it just falls through - which is obviously the desired behaviour. The routine is not of course necessary in normal user defined functions which do not care about internals.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Karl Glazebrook (kgb@aaoepp.aao.gov.au), Tuomas J. Lukka, (lukka@husc.harvard.edu) and Christian Soeller (c.soeller@auckland.ac.nz) 1997. All rights reserved. There is no warranty. You are allowed to copy this on the same terms as Perl itself.</p>
