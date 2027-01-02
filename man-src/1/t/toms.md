---
title: "toms(1)"
name: "toms"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toms/"
description: "flip, toms, toix – do newline conversions between **IX and MS-DOS"
---

<p>flip, toms, toix – do newline conversions between **IX and MS-DOS</p> <h2>SYNOPSIS</h2>
<pre><code>flip -h
flip [ -umvtsbz] file ...
flip [ -umvtsbz] -
toix [ -vtsbz] file ...
toms [ -vtsbz] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>flip</b> is a file interchange program that converts text file formats between **ix and MS-DOS. It converts lines ending with carriage-return (CR) and linefeed (LF) to lines ending with just linefeed, or vice versa. If the special argument &quot;-&quot; is given, input is read from stdin and written to stdout.</p>
<p><b>flip</b> has the following features:</p>

<p><b>flip</b> will normally refuse to convert binary files. You can override this.</p><p>When asked to convert a file to the same format that it already has, <b>flip</b> causes no change to the file. Thus to convert all files to **IX format you can type</p>

<pre>                    flip -u *</pre>
<p>and all files will end up right, regardless of whether they were in MS-DOS or in **IX format to begin with. This also works in the opposite direction.</p>
<p>If a file contains isolated CR characters for underlining or overprinting, <b>flip</b> does not change them.</p>
<p><b>flip</b> preserves file timestamps. You can override this.</p>
<p><b>flip</b> preserves file permissions.</p>
<p><b>flip</b> is written in C and will compile and run under MS-DOS/Turbo C, 4.3BSD, and System V.</p>
<p><b>flip</b> accepts wildcards and multiple filenames on the command line.</p>
<p>If a user interrupt aborts <b>flip</b>, it does not leave behind any garbage files or cause corruption of the files being converted.</p>
<p>When converting from MS-DOS to **IX format, <b>flip</b> removes any trailing control Z (the last character in the file), but leaves embedded control Z characters unchanged. This minimizes the possibility of accidentally converting a binary file that contains a control Z near the beginning. You can override this and ask <b>flip</b> to recognize the first control Z found as end-of-file.</p>
<p><b>flip</b> can be asked to strip the high (parity) bit as it converts a file.</p> <p><b>flip</b> is normally invoked as:</p>
<pre>               flip -umhvtb file ...</pre><p>One of -u, -m, or -h is required. Switches may be given separately or combined together after a dash. For example, the three command lines given below are equivalent:</p><pre>               flip -uvt *.c
               flip -u -v -t *.c
               flip -u -vt *.c</pre>
<p>On systems that allow a program to know its own name, <b>flip</b> may be renamed (or linked) to a file called toix for conversion to **IX format, or to a file called toms for conversion to MS-DOS format. When invoked with the name toix or toms, <b>flip</b> will act as if it were invoked with the -u or -m option respectively.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-u</dt> 
<dd>Convert to **IX format (CR LF =&gt; LF, lone CR or LF unchanged, trailing control Z removed, embedded control Z unchanged).</dd> 
<dt>-m</dt> 
<dd>Convert to MS-DOS format (lone LF =&gt; CR LF, lone CR unchanged).</dd> 
<dt>-h</dt> 
<dd>Give a help message.</dd> 
<dt>-v</dt> 
<dd>Be verbose, print filenames as they are processed.</dd> 
<dt>-t</dt> 
<dd>Touch files (don't preserve timestamps).</dd> 
<dt>-s</dt> 
<dd>Strip high bit.</dd> 
<dt>-b</dt> 
<dd>Convert binary files too (else binary files are left unchanged).</dd> 
<dt>-z</dt> 
<dd>Truncate file at first control Z encountered.</dd>
</dl> <h2>AUTHOR</h2>
<p>Rahul Dhesi &lt;dhesi@bsu-cs.bsu.edu&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-unix2dos/">unix2dos</a></b>(1), <b><a href="/docs/linux/man/1-dos2unix/">dos2unix</a></b>(1).</p>
