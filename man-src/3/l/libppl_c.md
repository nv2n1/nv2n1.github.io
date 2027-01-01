---
title: "libppl_c(3)"
name: "libppl_c"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libppl_c/"
description: "libppl_c – the C interface of the Parma Polyhedra Library"
---

<p>libppl_c – the C interface of the Parma Polyhedra Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ppl_c.h&gt;</code></pre><p>cc file.c -lppl</p><h2>DESCRIPTION</h2>
<p>This is a short overview on how to use the Parma Polyhedra Library (PPL) in your C programs on Unix-like operating systems. Note that the PPL has interfaces also for C++, Java, OCaml and a number of Prolog systems: look elsewhere for documentation on those. Note also that the present document does not describe the library functionality, its classes or its methods and functions: see <i>The Parma Polyhedra Library User's Manual (version 1.2)</i> and <i>The Parma Polyhedra Library C Language Interface User's Manual (version 1.2)</i> for this kind of information.</p>
 <h2>INCLUDING THE HEADER FILE</h2>
<p>The C interface of the PPL has only one header file, named <i>ppl_c.h</i>. So your program should contain a directive of the form</p>
<p><b>#include &lt;ppl_c.h&gt;</b></p>
<p>Of course, you must make sure you installed the PPL in a place where the compiler can find it, either by itself or with the help of a suitable <b>-Idir</b> command line option (see the file <i>INSTALL</i> for information on how to configure the library so that it is installed in the place of your choice).</p>
 <h2>INITIALIZING AND FINALIZING THE LIBRARY</h2>
<p>In order to initialize the Parma Polyhedra Library you must call the function</p>
<p><b>int ppl_initialize(void)</b></p>
<p>before using any of its functionalities. It is also a good norm to call the function</p>
<p><b>int ppl_finalize(void)</b></p>
<p>when you are done with the library.</p>
 <h2>USING THE LIBRARY</h2>
<p>Keeping in mind that there is no substitute for a careful reading of <i>The Parma Polyhedra Library User's Manual (version 1.2)</i> and <i>The Parma Polyhedra Library C Language Interface User's Manual (version 1.2)</i> you can find examples of use in the directories <b>interfaces/C/tests</b> and <b>demos/ppl_lpsol</b> of the source distribution.</p>
 <h2>LINKING WITH THE LIBRARY</h2>
<p>Linking with the C interface of the Parma Polyhedra Library is best done using the C compiler itself: usually, specifying the <b>-lppl_c</b> command line option is enough. In fact, if you use a shared version of the library, this automatically records the dependency from the PPL core and the GMP libraries, something that the linker ought to deal with gracefully. Otherwise you will have to add <b>-lppl -lgmpxx -lgmp</b> to the command line. Things are more complex if you installed the PPL into some nonstandard place. In this case you will have to use the <b>-Ldir</b> option and, if you use a shared version of the library, possible take further steps: see the documentation of your system for more information on this subject (the <i>Program Library HOWTO</i> is especially valuable for GNU/Linux users).</p>
 <h2>RETURN VALUES</h2>
<p>All the PPL C interface functions return an int: a negative value means that an error occurred. See <i>The Parma Polyhedra Library C Language Interface User's Manual (version 1.2)</i> for the error codes.</p>
 <h2>IMPLEMENTING MEMORY-GUARDED COMPUTATIONS</h2>
<p>One of the interesting features of the Parma Polyhedra Library is the possibility to implement memory-guarded computations. The idea is that you can limit the amount of virtual memory available to the process, launch a PPL computation, and be ready to be returned a <b>PPL_ERROR_OUT_OF_MEMORY</b> error code. You can then take the appropriate corrective measures (e.g., simplify the polyhedra and/or select less precise though less complex algorithms), and restart the computation. In order to do that, you should define alternative memory allocation functions for GMP that throw <b>std::bad_alloc</b> upon memory exhaustion. See <b></b><b><i>libppl</i></b><b>(3)</b> for instructions on how to do that.</p>
 <h2>USING NATIVE FLOATING POINT NUMBERS</h2>
<p>At initialization time, the Parma Polyhedra Library sets the FPU rounding mode in a way that allows its floating-point-based computations to be conservative (i.e., possibly approximated but correct) and reasonably efficient. In case your application itself uses native floating point numbers and relies on a particular rounding mode (if you are in doubt, assume that it does rely on round-to-nearest to be in effect), you should use the function</p>
<p><b>int ppl_restore_pre_PPL_rounding()</b></p>
<p>after the PPL initialization and before using native floating point numbers in the application. If your application does not use any floating-point-based PPL abstraction, no further measure should be taken. Otherwise, it is imperative to call the function</p>
<p><b>int ppl_set_rounding_for_PPL()</b></p>
<p>before invoking any PPL interface related to such abstractions.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppl-config/">ppl-config</a>(1)</b></p>
<p><b>libppl(3)</b></p>
<p>Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library User's Manual (version 1.2)</i>, available (in several formats) at <b>http://bugseng.com/products/ppl/</b> .</p>
<p>Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library C Language Interface User's Manual (version 1.2)</i>, available (in several formats) at <b>http://bugseng.com/products/ppl/</b> .</p>
<p>David A. Wheeler. <i>Program Library HOWTO</i>, available (in several formats) at <b>http://www.dwheeler.com/program-library/</b> .</p>
 <h2>AVAILABILITY</h2>
<p>The latest version of the Parma Polyhedra Library and all the documentation is available at <b>http://bugseng.com/products/ppl/</b> .</p>
 <h2>AUTHOR</h2>
<p>See the file <b>CREDITS</b> in the source distribution or use the command <b>ppl-config --credits</b> for a list of contributors.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;ppl-devel@cs.unipr.it&gt;.</p>
 <h2>COPYRIGHT AND NO WARRANTY</h2>
<p>Copyright (C) 2001-2010 Roberto Bagnara &lt;bagnara@cs.unipr.it&gt; Copyright (C) 2010-2016 BUGSENG srl (http://bugseng.com) <br/> This is free software; see the file <b>COPYING</b> in the source distribution or use the command <b>ppl-config --copying</b> to obtain the copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
