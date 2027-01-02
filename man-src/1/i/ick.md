---
title: "ick(1)"
name: "ick"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ick/"
description: "ick – INTERCAL compiler"
---

<p>ick – INTERCAL compiler</p> <h2>SYNOPSIS</h2>
<p>ick [options] file...</p><p>ick -e [options] intercal-file [non-intercal-file...] [library...]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ick</b> command. This manual page was originally written for the Debian GNU/Linux distribution (but may be used by others), because the original program did not have a manual page, and was then added back to the main distribution. Fuller documentation is available via the command <b>info ick</b> (for the <b>ick</b> command itself; even fuller documentation is available via <b>info C-INTERCAL</b> (which contains the documentation for both the compiler and the INTERCAL language)).</p>
<p><b>ick</b> takes INTERCAL programs and generates code from them (by running gcc).</p>
<p>Note that the base in which a program is written is deduced from its extension; INTERCAL programs in base 2 must have the extension .i, INTERCAL programs in bases from 3 to 7 must have an extension from .3i to .7i respectively.</p>
<p>No options take arguments; multiple options can be given separately or combined in the usual way (even -e). The order in which options is given is irrelevant unless they conflict, in which case the options that are given last on the command line take precedence.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Compile INTERCAL to C, but don't compile the resulting C.</dd> 
<dt><b>-d</b></dt> 
<dd>Print yacc debugging information (implies -c).</dd> 
<dt><b>-t</b></dt> 
<dd>Requires strict INTERCAL-72 compliance (rejecting COME FROM, the extensions for bases other than two, and other features not found in INTERCAL-72).</dd> 
<dt><b>-b</b></dt> 
<dd>Disables the INTERCAL-72 random-bug feature.</dd> 
<dt><b>-O</b></dt> 
<dd>Attempt to optimize expressions in the generated code.</dd> 
<dt><b>-C</b></dt> 
<dd>Clockface output (using IIII rather than IV in Roman numerals).</dd> 
<dt><b>-f</b></dt> 
<dd>Optimize control flow in generated code (prevents -yp).</dd> 
<dt><b>-F</b></dt> 
<dd>Optimize everything in generated code for speed, regardless of how slow the compiler becomes or how large the object file becomes. Implies -fO, prevents -cdeghpyH.</dd> 
<dt><b>-h</b></dt> 
<dd>Print optimizer debugging information (implies -cO).</dd> 
<dt><b>-H</b></dt> 
<dd>Print verbose optimizer debugging information (implies -cO).</dd> 
<dt><b>-hH</b></dt> 
<dd>Print optimizer debugging information in a different form (implies -cO).</dd> 
<dt><b>-w</b></dt> 
<dd>Enable the +printflow option in output programs even if they are not multithreaded.</dd> 
<dt><b>-y</b></dt> 
<dd>Run the yuk debugger on the code (prevents -fme).</dd> 
<dt><b>-p</b></dt> 
<dd>Run the yuk profiler on the code (prevents -fme).</dd> 
<dt><b>-m</b></dt> 
<dd>Allow multithreading and backtracking (prevents -ype, implies -w).</dd> 
<dt><b>-e</b></dt> 
<dd>Link one INTERCAL file to non-INTERCAL files or to expansion libraries. Doing this changes the syntax of the command line; the first file given must be the INTERCAL source file, then this can be followed by any number of files in other languages to link via the external calls system (currently only C and maybe Befunge-98 programs are allowed), and then any number of expansion libraries. The non-INTERCAL files will be processed to link them to the INTERCAL files, and then compiled with gcc and linked to the main INTERCAL program.</dd> 
<dt><b>-E</b></dt> 
<dd>Do not link any system libraries, even if the code suggests that one or more is needed (prevents -P).</dd> 
<dt><b>-a</b></dt> 
<dd>Allow the use of the CREATE statement (prevents -P).</dd> 
<dt><b>-v</b></dt> 
<dd>Allow anything on the left of an assignment, and turn off the protection that constants otherwise have against being assigned to (prevents -fFOP).</dd> 
<dt><b>-P</b></dt> 
<dd>Compile PIC-INTERCAL rather than INTERCAL (prevents -amFvxeE, implies -cfO).</dd> 
<dt><b>-o</b></dt> 
<dd>Output to stdout rather than .c (implies -c).</dd> 
<dt><b>-X</b></dt> 
<dd>Interpret ambiguous syntax such as ? and @ with Princeton meanings (as used by CLC-INTERCAL), rather than with the default Atari meanings.</dd> 
<dt><b>-x</b></dt> 
<dd>Use CLC-INTERCAL rules for text I/O and for abstaining from a GIVE UP by label (prevents -P).</dd> 
<dt><b>-u</b></dt> 
<dd>Print a message whenever the compiler tries to open a file.</dd> 
<dt><b>-U</b></dt> 
<dd>Dump core on E778 as well as printing an error.</dd> 
<dt><b>-Y</b></dt> 
<dd>Display the command lines for programs invoked by ick.</dd> 
<dt><b>-g</b></dt> 
<dd>Leave the generated C in place, and make the output executable debuggable.</dd> 
<dt><b>-l</b></dt> 
<dd>Attempt to report likely bugs and nonportabilities (implies -O).</dd>
</dl> <h2>SEE ALSO</h2>
<p>The newsgroup <b>alt.lang.intercal</b> is where INTERCAL compilers are announced, and INTERCAL itself is discussed; the website <b>http://catb.org/~esr/intercal</b> is where the most recent versions of C-INTERCAL are currently hosted.</p> <h2>AUTHOR</h2>
<p><b>ick</b> was originally written by Eric S. Raymond. This manual page was originally written by Mark W. Eichin &lt;eichin@kitten.gen.ma.us&gt;, for the Debian GNU/Linux system.</p>
