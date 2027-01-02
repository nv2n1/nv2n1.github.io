---
title: "clojurec(1)"
name: "clojurec"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clojurec/"
description: "clojurec – Clojure compiler"
---

<p>clojurec – Clojure compiler</p> <h2>SYNOPSIS</h2>
<pre><code>clojurec [-d destination-directory] [-W/-Wreflect] [-cp/-classpath classpath] lib1 [lib2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>clojurec</b> command.</p>
<p><b>clojurec</b> compiles libs and generates class files stored within the directory named by the <b>-d</b> option, or . if not specified. Arguments are strings naming the libs to be compiled. Note that libs are specified in dotted notation and are loaded from a classpath, for example my.lib refers to a file my/lib.clj contained within a classpath.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-d <i>destination-directory</i></b></dt> 
<dd>Specifies the destination directory for compiled class files.</dd> 
<dt><b>-W, -Wreflect</b></dt> 
<dd>Causes the compiler to emit warnings when reflection is needed to resolve Java method calls or field accesses.</dd> 
<dt><b>-cp <i>classpath</i>, -classpath <i>classpath</i></b></dt> 
<dd>Specifies additional classpath elements. This option overrides the $CLASSPATH environment variable.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>A listing of recognised environment variables is included below.</p>
<dl> 
<dt><b>CLASSPATH</b></dt> 
<dd>Specifies additional classpath elements.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>clojure</b>(1).</p> <h2>AUTHOR</h2>
<p><b>clojurec</b> is a wrapper script around a Java implementation by Rich Hickey &lt;richhickey@gmail.com&gt;. The wrapper script was written by Peter Collingbourne &lt;peter@pcc.me.uk&gt;.</p>
<p>This manual page was written by Peter Collingbourne &lt;peter@pcc.me.uk&gt;, for the Debian project (but may be used by others).</p>
