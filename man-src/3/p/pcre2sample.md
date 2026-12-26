---
title: "pcre2sample(3)"
name: "pcre2sample"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2sample/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>PCRE2 SAMPLE PROGRAM</h2>
<p>A simple, complete demonstration program to get you started with using PCRE2 is supplied in the file <i>pcre2demo.c</i> in the <b>src</b> directory in the PCRE2 distribution. A listing of this program is given in the <b>pcre2demo</b> documentation. If you do not have a copy of the PCRE2 distribution, you can save this listing to re-create the contents of <i>pcre2demo.c</i>.</p>
<p>The demonstration program compiles the regular expression that is its first argument, and matches it against the subject string in its second argument. No PCRE2 options are set, and default character tables are used. If matching succeeds, the program outputs the portion of the subject that matched, together with the contents of any captured substrings.</p>
<p>If the -g option is given on the command line, the program then goes on to check for further matches of the same regular expression in the same subject string. The logic is a little bit tricky because of the possibility of matching an empty string. Comments in the code explain what is going on.</p>
<p>The code in <b>pcre2demo.c</b> is an 8-bit program that uses the PCRE2 8-bit library. It handles strings and characters that are stored in 8-bit code units. By default, one character corresponds to one code unit, but if the pattern starts with &quot;(*UTF)&quot;, both it and the subject are treated as UTF-8 strings, where characters may occupy multiple code units.</p>
<p>If PCRE2 is installed in the standard include and library directories for your operating system, you should be able to compile the demonstration program using a command like this:</p>
<p> <br/> cc -o pcre2demo pcre2demo.c -lpcre2-8</p>
<p>If PCRE2 is installed elsewhere, you may need to add additional options to the command line. For example, on a Unix-like system that has PCRE2 installed in <i>/usr/local</i>, you can compile the demonstration program using a command like this:</p>
<p> <br/> cc -o pcre2demo -I/usr/local/include pcre2demo.c \ <br/> -L/usr/local/lib -lpcre2-8</p>
<p>Once you have built the demonstration program, you can run simple tests like this:</p>
<p> <br/> ./pcre2demo 'cat|dog' 'the cat sat on the mat' <br/> ./pcre2demo -g 'cat|dog' 'the dog sat on the cat'</p>
<p>Note that there is a much more comprehensive test program, called <b>pcre2test</b>, which supports many more facilities for testing regular expressions using all three PCRE2 libraries (8-bit, 16-bit, and 32-bit, though not all three need be installed). The <b>pcre2demo</b> program is provided as a relatively simple coding example.</p>
<p>If you try to run <b>pcre2demo</b> when PCRE2 is not installed in the standard library directory, you may get an error like this on some operating systems (e.g. Solaris):</p>
<p> <br/> ld.so.1: pcre2demo: fatal: libpcre2-8.so.0: open failed: No such file or directory</p>
<p>This is caused by the way shared library support works on those systems. You need to add</p>
<p> <br/> -R/usr/local/lib</p>
<p>(for example) to the compile command to get round this problem.</p> <h2>AUTHOR</h2>
<pre>Philip Hazel
Retired from University Computing Service
Cambridge, England.</pre> <h2>REVISION</h2>
<pre>Last updated: 14 November 2023
Copyright (c) 1997-2016 University of Cambridge.</pre>
