---
title: "bogolexer-sqlite(1)"
name: "bogolexer-sqlite"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bogolexer-sqlite/"
description: "bogolexer – Utility program for separating email messages into tokens"
---

<p>bogolexer – Utility program for separating email messages into tokens</p> <h2>SYNOPSIS</h2>
<pre><code>bogolexer [-p] [-q] [-h] [-n] [-v] [-x flags] [-c file] [-C] [-D] [-I file] [-O file] [-V]</code></pre><h2>DESCRIPTION</h2>
<p>Bogolexer is part of the bogofilter Bayesian spam filter package.</p>
<p>It is used to separate messages into tokens and to test new versions of the lexer.l code.</p> <h2>OPTIONS</h2>
<p>The <b>-p</b> option tells bogolexer to print just the tokens read from stdin, without any extra messages.</p>
<p>The <b>-q</b> option tells bogolexer to print a token count, without printing the actual tokens.</p>
<p>The <b>-h</b> option prints the help message and exits.</p>
<p>The <b>-n</b> option tells bogolexer to map non-ascii characters to the question point '?'.</p>
<p>The <b>-v</b> option increases the verbosity level.</p>
<p>The <b>-x </b><b></b><i>flags</i> option allows setting of debug flags for printing debug messages.</p>
<p>The <b>-c</b><i>filename</i> option tells bogolexer to read the config file named.</p>
<p>The <b>-C</b> option prevents bogolexer from reading configuration files.</p>
<p>The <b>-D</b> option redirects the debugging output to stdout (it defaults to stderr).</p>
<p>The <b>-I </b><i>filename</i> option tells bogolexer to read its input from the specified file, rather than from <i>stdin</i>.</p>
<p>The <b>-O </b><i>filename</i> option tells bogolexer to write its output to the specified file, rather than to <i>stdout</i>.</p>
<p>The <b>-V</b> option prints the version number and exits.</p> <h2>AUTHOR</h2>
<p>The bogofilter developer team.</p>
<p>For updates, see <b>the bogofilter project page</b>[1].</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bogofilter/">bogofilter</a>(1), <a href="/docs/linux/man/1-bogotune/">bogotune</a>(1), <a href="/docs/linux/man/1-bogoupgrade/">bogoupgrade</a>(1), <a href="/docs/linux/man/1-bogoutil/">bogoutil</a>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the bogofilter project page</dd>
</dl>
<p>http://bogofilter.sourceforge.net/</p>
