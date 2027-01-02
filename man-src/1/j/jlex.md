---
title: "jlex(1)"
name: "jlex"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jlex/"
description: "jlex – lexical analyser generator for Java(tm)"
---

<p>jlex – lexical analyser generator for Java(tm)</p> <h2>SYNOPSIS</h2>
<pre><code>jlex specfile</code></pre><h2>DESCRIPTION</h2>
<p>JLex takes the language specification in <i>specfile</i> and generates Java(tm) source code for a lexical analyser corresponding to the specification.</p>
<p>The lexical analyzer source code is placed in a file whose name is the name of the JLex specification file, with the string &quot;.java&quot; added to the end. For example, if the JLex specification file is called <i>foo.lex</i>, the lexical analyzer source code file that JLex produces will be called <i>foo.lex.java</i>.)</p>
<p>The resulting lexical analyzer source code should be compiled with a Java compiler. This produces a lexical analyzer class file, which can then be used in your application. If the default settings have not been changed, the lexical analyzer class will be called Yylex and the class files will named Yylex.class and Yytoken.class.</p>
<p>For more information, see the JLex manual in <i>/usr/share/doc/jlex/manual.html</i>.</p> <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/jlex/manual.html</i>, <i>/usr/share/doc/jlex/bugs.html</i>, <i>/usr/share/doc/jlex/README</i>.</p> <h2>DIAGNOSTICS</h2>
<p><b>jlex</b> produces diagnostic output to inform you of its progress.</p> <h2>BUGS</h2>
<p>See <i>/usr/share/doc/jlex/bugs.html</i> for information about known bugs in JLex.</p>
<p>Please report bugs in the Debian version of JLex to the Debian bug tracking system in the first instance. Otherwise, please contact A. Appel &lt;appel@princeton.edu&gt;.</p> <h2>AUTHOR</h2>
<p>JLex was written by Elliot Joel Berk at Princeton University. It is now maintained by C. Scott Ananian.</p>
<p>This manual page was written by Charles Briscoe-Smith &lt;cpbs@debian.org&gt;, modified by Colin Watson &lt;cjwatson@debian.org&gt;, and is hereby contributed to the Public Domain.</p>
<p>Please see the file /usr/share/doc/jlex/copyright for more information.</p> <h2>TRADEMARK ACKNOWLEDGEMENTS</h2>
<p>&quot;Java&quot; is a trademark or registered trademark of Sun Microsystems, Inc.</p>
