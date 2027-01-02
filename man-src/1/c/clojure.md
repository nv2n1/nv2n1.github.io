---
title: "clojure(1)"
name: "clojure"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clojure/"
description: "clojure – a JVM-based dynamic programming language"
---

<p>clojure – a JVM-based dynamic programming language</p> <h2>SYNOPSIS</h2>
<pre><code>clojure [-cp/-classpath classpath] [-i/--init path] [-e/--eval expr] {-h | -r | path | -} [args ...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>clojure</b> command.</p>
<p><b>clojure</b> is the main entry point for Clojure, a dynamic programming language that targets the Java Virtual Machine. With no options or arguments, it runs an interactive Read-Eval-Print loop (REPL).</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-cp, -classpath <i>classpath</i></b></dt> 
<dd>Specifies additional classpath elements. Overrides the $CLASSPATH environment variable. Must appear first if given.</dd> 
<dt><b>-i, --init <i>path</i></b></dt> 
<dd>Load a file or resource at initialisation time. May be specified multiple times.</dd> 
<dt><b>-e, --eval <i>string</i></b></dt> 
<dd>Evaluate expressions in string; print non-nil values. May be specified multiple times.</dd> 
<dt><b>-m, --main <i>ns-name</i></b></dt> 
<dd>Call the -main function from a namespace with args</dd> 
<dt><b>-r, --repl</b></dt> 
<dd>Run a repl</dd> 
<dt><i>path</i></dt> 
<dd>Run a script from a file or resource</dd> 
<dt><b>-</b></dt> 
<dd>Run a script from standard input</dd> 
<dt><b>-h, -?, --help</b></dt> 
<dd>Print a help message and exit</dd>
</dl> <h2>PATH ARGUMENTS</h2>
<p>A Clojure file can be provided as a path argument. Files to be loaded from the classpath must be prefixed with a `@' character, and must be an absolute path to the classpath resource. Note that the path will be treated as absolute within the classpath, whether it is prefixed with a slash or not.</p>
<p><b>clojure</b> binds <i>*command-line-args*</i> to a seq containing the (optional) arguments provided after the path argument; this provides a way to provide command-line arguments to your scripts.</p> <h2>ENVIRONMENT</h2>
<p>A listing of recognised environment variables is included below.</p>
<dl> 
<dt><b>CLASSPATH</b></dt> 
<dd>Specifies additional classpath elements.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>clojurec</b>(1).</p> <h2>AUTHOR</h2>
<p><b>clojure</b> is a wrapper script around a Java implementation by Rich Hickey &lt;richhickey@gmail.com&gt;. The wrapper script was written by Peter Collingbourne &lt;peter@pcc.me.uk&gt;.</p>
<p>This manual page was written by Peter Collingbourne &lt;peter@pcc.me.uk&gt;, for the Debian project (but may be used by others).</p>
