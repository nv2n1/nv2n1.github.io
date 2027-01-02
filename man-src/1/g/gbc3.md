---
title: "gbc3(1)"
name: "gbc3"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbc3/"
description: "gbc3 – GAMBAS Compiler"
---

<p>gbc3 – GAMBAS Compiler</p>
 <h2>SYNOPSIS</h2>
<pre><code>gbc3 [options] [&lt;project directory&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Gambas is a free development environment based on a Basic interpreter with object extensions, a mix of Java(tm) and Visual Basic(tm). With Gambas, you can quickly design your program GUI with Qt or GTK+, access database systems like MySQL, PostgreSQL, SQlite or ODBC databases, pilot applications with DBus, translate your program into many languages, create GStreamer, OpenGL or SDL applications, and so on...</p>
<p><b>gbc3</b> is the compiler that allows you to compile Gambas projects into architecture-independent bytecode.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>compile all</dd> 
<dt><b>-b, --bytecode-version</b></dt> 
<dd>force a specific bytecode version</dd> 
<dt><b>-d, --output-desc</b></dt> 
<dd>output class description files for the IDE</dd> 
<dt><b>-e, --translate-errors</b></dt> 
<dd>display translatable error messages</dd> 
<dt><b>-F, --form &lt;form file&gt;</b></dt> 
<dd>convert a form file into code and print it</dd> 
<dt><b>-g, --debug</b></dt> 
<dd>add debugging information</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-j, --jobs &lt;count&gt;</b></dt> 
<dd>number of background jobs (default: &lt;number of CPU cores&gt;)</dd> 
<dt><b>-L, --license</b></dt> 
<dd>display license</dd> 
<dt><b>-n, --default-namespace &lt;namespace&gt;</b></dt> 
<dd>default namespace for exported classes</dd> 
<dt><b>-p, --two-pass</b></dt> 
<dd>two-pass compilation to detect more errors</dd> 
<dt><b>-q --quiet</b></dt> 
<dd>do not print anything if compilation succeeds</dd> 
<dt><b>-r, --root &lt;directory&gt;</b></dt> 
<dd>gives the gambas installation directory</dd> 
<dt><b>-s, --swap</b></dt> 
<dd>swap endianness</dd> 
<dt><b>-t, --translate</b></dt> 
<dd>output translation files</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>verbose output</dd> 
<dt><b>-V, --version</b></dt> 
<dd>display version</dd> 
<dt><b>-w, --warnings</b></dt> 
<dd>display warnings</dd> 
<dt><b>-x, --exec</b></dt> 
<dd>define the 'Exec' preprocessor constant  </dd>
</dl> <h2>COMPILER FLAGS</h2>
<dl> 
<dt><b>-f check-prefix</b></dt> 
<dd>check the prefix of variables if warnings are enable</dd> 
<dt><b>-f public-module</b></dt> 
<dd>module symbols are public by default</dd> 
<dt><b>-f public-control</b></dt> 
<dd>form controls are public  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>The Gambas website is at: <b>https://gambaswiki.org/website/</b></p>
<p>The Gambas source code is available at: <b>https://gitlab.com/gambas/gambas/</b></p>
<p>The documentation about the language is at: <b>https://gambaswiki.org/wiki</b></p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to <b>http://gambaswiki.org/bugtracker</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright© Benoît Minisini &lt;benoit.minisini@gambas-basic.org&gt;;</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
