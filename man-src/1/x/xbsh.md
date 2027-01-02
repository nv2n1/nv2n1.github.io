---
title: "xbsh(1)"
name: "xbsh"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xbsh/"
description: "xbsh – BeanShell: A Java scripting environment (windowed version)."
---

<p>xbsh – BeanShell: A Java scripting environment (windowed version).</p> <h2>SYNOPSIS</h2>
<pre><code>xbsh [-classpath path] [file]</code></pre><h2>DESCRIPTION</h2>
<p>BeanShell is a small, embeddable, Java source interpreter with object scripting language features, written in Java. BeanShell executes standard Java statements and expressions, in addition to obvious scripting commands and syntax. You can also script objects as simple method closures like those in Perl and JavaScript(tm).</p>
<p><b>xbsh</b> starts the windowed version of BeanShell.</p> <h2>OPTIONS</h2>
<p>The program <b>xbsh</b> optionally takes a <b>-classpath</b> option which sets the value of the <b>CLASSPATH</b> environment variable to the specified path before starting the BeanShell. This option is mainly provided for compatibility with JDE (Java Development Environment for Emacs).</p>
<p>In addition, a file to be executed may be given as argument to <b>xbsh</b>.</p> <h2>SEE ALSO</h2>
<p><b>bsh</b> - the command-line version of BeanShell.</p>
<p>More documentation on BeanShell can be found in <i>/usr/share/doc/bsh-doc/</i> if the bsh-doc package is installed.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ruud de Rooij &lt;ruud@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
