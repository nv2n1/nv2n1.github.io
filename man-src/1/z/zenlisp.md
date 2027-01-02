---
title: "zenlisp(1)"
name: "zenlisp"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zenlisp/"
description: "zenlisp – zl - zenlisp interpreter"
---

<pre><b>NAME</b></pre><p><br/>
<b>zl</b> - zenlisp interpreter</p>
<pre><b>USAGE</b></pre><p><br/>
<b>zl [-L] [-bgi] [-n nodes] [image]</b></p>
<pre><b>DESCRIPTION</b></pre><p><br/>
<b>Zenlisp</b> is an interpreter for a purely symbolic and applicative dialect of LISP. It may be considered an implementation of pure LISP plus global definitions.</p><p>The <i>zl</i> command starts the interpreter.</p>

<pre><b>OPTIONS</b></pre><p><br/>
<b>-b</b>
<br/>
Batch mode. In batch mode, no greeting message is printed, and the interpreter exists in case of an error rather than returning to the read-eval-print loop.
</p><p><b>-g</b> <br/> Verbose GC. Report number of free nodes after each GC. <br/>
</p>
<p><b>-i</b> <br/> Init mode. Init mode is used to build the initial image file. No image is loaded. <b>Do not use this option.</b> <br/>
</p>
<p><b>-n nodes</b> <br/> Specify the size of the node pool. Larger pools (up to some limit) increase performance. The memory footprint of the zenlisp workspace is calculated as follows:</p>
<p>nodes * (sizeof(int) * 2 + 1) <br/>
</p>
<p><b>-L</b> <br/> Display the terms of use (license) and exit. <br/>
</p>
<p>If an <b>image</b> file name is passed to the <i>zl</i> command, the specified image is loaded instead of the default image.</p>

<pre><b>FURTHER INFORMATION</b></pre><p><br/>
Further information about zenlisp is not available in manual page format. The reference manual in ASCII format can be found in the file</p><p><i>PREFIX/share/doc/zenlisp/zenlisp.txt</i></p>
<p>(The actual location of <i>PREFIX</i> may vary on your system. By default, it is <i>/usr/local</i>.)</p>

<pre><b>FILES</b></pre><p><br/>
<b>PREFIX/share/zenlisp</b>
<br/>
The extension libraries and example programs reside here.
</p>
<pre><b>ENVIRONMENT</b></pre><p><br/>
<b>ZENSRC</b>
<br/>
The location of the libraries and example programs. <b>(load ~file)</b> loads <i>file</i> from <i>$ZENSRC/file</i>.
</p>
<pre><b>AUTHOR</b></pre><p><br/>
Nils M Holm &lt;nmh@t3x.org&gt;</p>
