---
title: "bsh(1)"
name: "bsh"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsh/"
description: "bsh – BeanShell: A Java scripting environment (command-line version)."
---

<p>bsh – BeanShell: A Java scripting environment (command-line version).</p> <h2>SYNOPSIS</h2>
<pre><code>bsh [-classpath path] [file]</code></pre><h2>DESCRIPTION</h2>
<p>BeanShell is a small, embeddable, Java source interpreter with object scripting language features, written in Java. BeanShell executes standard Java statements and expressions, in addition to obvious scripting commands and syntax. You can also script objects as simple method closures like those in Perl and JavaScript(tm).</p>
<p><b>bsh</b> starts the command-line version of BeanShell.</p> <h2>OPTIONS</h2>
<p>The program <b>bsh</b> optionally takes a <b>-classpath</b> option which sets the value of the <b>CLASSPATH</b> environment variable to the specified path before starting the BeanShell. This option is mainly provided for compatibility with JDE (Java Development Environment for Emacs).</p>
<p>In addition, a file to be executed may be given as argument to <b>bsh</b>.</p> <h2>SEE ALSO</h2>
<p><b>xbsh</b> - the windowed version of BeanShell.</p>
<p>More documentation on BeanShell can be found in <i>/usr/share/doc/bsh-doc/</i> if the bsh-doc package is installed.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ruud de Rooij &lt;ruud@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
