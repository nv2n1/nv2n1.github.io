---

title: "f2c(1)"
name: "f2c"
section: "1"
letter: "f"
url: "/docs/linux/man/1-f2c/"
description: "f2c – Convert Fortran 77 to C or C++"
---

<p>f2c – Convert Fortran 77 to C or C++</p> <h2>SYNOPSIS</h2>
<pre><code>f2c [ option ... ] file ...</code></pre><h2>DESCRIPTION</h2>
<p><i>F2c</i> converts Fortran 77 source code in <i>files</i> with names ending in `.f' or `.F' to C (or C++) source files in the current directory, with `.c' substituted for the final `.f' or `.F'. If no Fortran files are named, <i>f2c</i> reads Fortran from standard input and writes C on standard output. <i>File</i> names that end with `.p' or `.P' are taken to be prototype files, as produced by option `-P', and are read first.</p>
<p>The following options have the same meaning as in <i><a href="/docs/linux/man/1-f77/">f77</a></i>(1).</p>
<dl> 
<dt><b>-C</b></dt> 
<dd>Compile code to check that subscripts are within declared array bounds.</dd> 
<dt><b>-I2</b></dt> 
<dd>Render INTEGER and LOGICAL as short, INTEGER∗4 as long int. Assume the default <i>libF77</i> and <i>libI77</i>: allow only INTEGER∗4 (and no LOGICAL) variables in INQUIREs. Option `-I4' confirms the default rendering of INTEGER as long int.</dd> 
<dt><b>-I8</b></dt> 
<dd>Assume 8-byte integer and logical, 4-byte REAL, 8-byte double precison and complex, and 16-byte double complex variables. Appropriate changes to f2c.h may be needed.</dd> 
<dt><b>-I</b><i>dir</i></dt> 
<dd>Look for a non-absolute include file first in the directory of the current input file, then in directories specified by -I options (one directory per option). Options -I2, -I4, and -I8 have precedence, so, e.g., a directory named 2 should be specified by -I./2 .</dd> 
<dt><b>-onetrip</b></dt> 
<dd>Compile DO loops that are performed at least once if reached. (Fortran 77 DO loops are not performed at all if the upper limit is smaller than the lower limit.)</dd> 
<dt><b>-U</b></dt> 
<dd>Honor the case of variable and external names. Fortran keywords must be in <i>lower</i> case.</dd> 
<dt><b>-u</b></dt> 
<dd>Make the default type of a variable `undefined' rather than using the default Fortran rules.</dd> 
<dt><b>-w</b></dt> 
<dd>Suppress all warning messages, or, if the option is `-w66', just Fortran 66 compatibility warnings.</dd>
</dl>
<p>The following options are peculiar to <i>f2c</i>.</p>
<dl> 
<dt><b>-A</b></dt> 
<dd>Produce <small>ANSI</small> C (default, starting 20020621). For old-style C, use option -K.</dd> 
<dt><b>-a</b></dt> 
<dd>Make local variables automatic rather than static unless they appear in a <small>DATA, EQUIVALENCE, NAMELIST,</small> or <small>SAVE</small> statement.</dd> 
<dt><b>-C++</b></dt> 
<dd>Output C++ code.</dd> 
<dt><b>-c</b></dt> 
<dd>Include original Fortran source as comments.</dd> 
<dt><b>-cd</b></dt> 
<dd>Do not recognize cdabs, cdcos, cdexp, cdlog, cdsin, and cdsqrt as synonyms for the double complex intrinsics zabs, zcos, zexp, zlog, zsin, and zsqrt, respectively, nor dreal as a synonym for dble.</dd> 
<dt><b>-cf</b></dt> 
<dd>Do not report the current .f file except in error messages.</dd> 
<dt><b>-d</b><i>dir</i></dt> 
<dd>Write `.c' files in directory <i>dir</i> instead of the current directory.</dd> 
<dt><b>-E</b></dt> 
<dd>Declare uninitialized <small>COMMON</small> to be <b>Extern</b> (overridably defined in f2c.h as <b>extern).</b></dd> 
<dt><b>-ec</b></dt> 
<dd>Place uninitialized <small>COMMON</small> blocks in separate files: <b>COMMON /ABC/</b> appears in file <b>abc_com.c</b>. Option `-e1c' bundles the separate files into the output file, with comments that give an unbundling <i><a href="/docs/linux/man/1-sed/">sed</a></i>(1) script.</dd> 
<dt><b>-ext</b></dt> 
<dd>Complain about <i><a href="/docs/linux/man/1-f77/">f77</a></i>(1) extensions.</dd> 
<dt><b>-f</b></dt> 
<dd>Assume free-format input: accept text after column 72 and do not pad fixed-format lines shorter than 72 characters with blanks.</dd> 
<dt><b>-72</b></dt> 
<dd>Treat text appearing after column 72 as an error.</dd> 
<dt><b>-g</b></dt> 
<dd>Include original Fortran line numbers in #line lines.</dd> 
<dt><b>-h</b></dt> 
<dd>Emulate Fortran 66's treatment of Hollerith: try to align character strings on word (or, if the option is `-hd', on double-word) boundaries.</dd> 
<dt><b>-i2</b></dt> 
<dd>Similar to <b>-I2</b>, but assume a modified <i>libF77</i> and <i>libI77</i> (compiled with <b>-Df2c_i2</b>), so <small>INTEGER</small> and <small>LOGICAL</small> variables may be assigned by <small>INQUIRE</small> and array lengths are stored in short ints.</dd> 
<dt><b>-i90</b></dt> 
<dd>Do not recognize the Fortran 90 bit-manipulation intrinsics btest, iand, ibclr, ibits, ibset, ieor, ior, ishft, and ishftc.</dd> 
<dt><b>-kr</b></dt> 
<dd>Use temporary values to enforce Fortran expression evaluation where K&amp;R (first edition) parenthesization rules allow rearrangement. If the option is `-krd', use double precision temporaries even for single-precision operands.</dd> 
<dt><b>-P</b></dt> 
<dd>Write a <i>file</i><b>.P</b> of ANSI (or C++) prototypes for definitions in each input <i>file</i><b>.f</b> or <i>file</i><b>.F</b><i>.</i> When reading Fortran from standard input, write prototypes at the beginning of standard output. Option <b>-Ps</b> implies <b>-P</b> and gives exit status 4 if rerunning <i>f2c</i> may change prototypes or declarations.</dd> 
<dt><b>-p</b></dt> 
<dd>Supply preprocessor definitions to make common-block members look like local variables.</dd> 
<dt><b>-R</b></dt> 
<dd>Do not promote <small>REAL</small> functions and operations to <small>DOUBLE PRECISION.</small> Option `-!R' confirms the default, which imitates <i>f77</i>.</dd> 
<dt><b>-r</b></dt> 
<dd>Cast REAL arguments of intrinsic functions and values of REAL functions (including intrinsics) to REAL.</dd> 
<dt><b>-r8</b></dt> 
<dd>Promote <small>REAL</small> to <small>DOUBLE PRECISION, COMPLEX</small> to <small>DOUBLE COMPLEX.</small></dd> 
<dt><b>-s</b></dt> 
<dd>Preserve multidimensional subscripts. Suppressed by option `-C' .</dd> 
<dt><b>-T</b><i>dir</i></dt> 
<dd>Put temporary files in directory <i>dir.</i></dd> 
<dt><b>-trapuv</b></dt> 
<dd>Dynamically initialize local variables, except those appearing in <small>SAVE</small> or <small>DATA</small> statements, with values that may help find references to uninitialized variables. For example, with IEEE arithmetic, initialize local floating-point variables to signaling NaNs.</dd> 
<dt><b>-w8</b></dt> 
<dd>Suppress warnings when <small>COMMON</small> or <small>EQUIVALENCE</small> forces odd-word alignment of doubles.</dd> 
<dt><b>-W</b><i>n</i></dt> 
<dd>Assume <i>n</i> characters/word (default 4) when initializing numeric variables with character data.</dd> 
<dt><b>-z</b></dt> 
<dd>Do not implicitly recognize <small>DOUBLE COMPLEX.</small></dd> 
<dt><b>-!bs</b></dt> 
<dd>Do not recognize <i>b</i>ack<i>s</i>lash escapes (\&quot;, \', \0, \\, \b, \f, \n, \r, \t, \v) in character strings.</dd> 
<dt><b>-!c</b></dt> 
<dd>Inhibit C output, but produce <b>-P</b> output.</dd> 
<dt><b>i-!I</b></dt> 
<dd>Reject <b>include</b> statements.</dd> 
<dt><b>-!i8</b></dt> 
<dd>Disallow <small>INTEGER*8 ,</small> or, if the option is `-!i8const', permit <small>INTEGER*8</small> but do not promote integer constants to <small>INTEGER*8</small> when they involve more than 32 bits.</dd> 
<dt><b>-!it</b></dt> 
<dd>Don't infer types of untyped <small>EXTERNAL</small> procedures from use as parameters to previously defined or prototyped procedures.</dd> 
<dt><b>-!P</b></dt> 
<dd>Do not attempt to infer <small>ANSI</small> or C++ prototypes from usage.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the version number of f2c</dd>
</dl>
<p>The resulting C invokes the support routines of <i>f77</i>; object code should be loaded by <i>f77</i> or with <i><a href="/docs/linux/man/1-ld/">ld</a></i>(1) or <i><a href="/docs/linux/man/1-cc/">cc</a></i>(1) options <b>-lF77 -lI77 -lm</b>. Calling conventions are those of <i>f77</i>: see the reference below. <br/>
</p> <h2>FILES</h2>
<dl> 
<dt><i>file</i><b>.[fF]</b></dt> 
<dd>input file</dd> 
<dt><b>*.c</b></dt> 
<dd>output file</dd> 
<dt>/usr/include/f2c.h</dt> 
<dd>header file</dd> 
<dt>/usr/lib/libf2c.a</dt> 
<dd>static link intrinsic and I/O library</dd> 
<dt>/usr/lib/libf2c_i2.a</dt> 
<dd>static link intrinsic and I/O library for use with files translated using the -i2 f2c option</dd> 
<dt>/usr/lib/libf2c.so</dt> 
<dd>shared object intrinsic and I/O library</dd> 
<dt>/usr/lib/libf2c_i2.so</dt> 
<dd>shared object intrinsic and I/O library for use with files translated using the -i2 f2c option</dd>
</dl> <h2>SEE ALSO</h2>
<p>S. I. Feldman and P. J. Weinberger, `A Portable Fortran 77 Compiler', <i>UNIX Time Sharing System Programmer's Manual</i>, Tenth Edition, Volume 2, AT&amp;T Bell Laboratories, 1990.</p> <h2>DIAGNOSTICS</h2>
<p>The diagnostics produced by <i>f2c</i> are intended to be self-explanatory.</p> <h2>BUGS</h2>
<p>Floating-point constant expressions are simplified in the floating-point arithmetic of the machine running <i>f2c</i>, so they are typically accurate to at most 16 or 17 decimal places. <br/> Untypable <small>EXTERNAL</small> functions are declared <b>int</b>. <br/> There is no notation for <small>INTEGER*8</small> constants. <br/> Some intrinsic functions do not yet work with <small>INTEGER*8 .</small></p>
