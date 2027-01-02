---
title: "mu-mkdir(1)"
name: "mu-mkdir"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-mkdir/"
description: "mu-mkdir – create a new Maildir"
---

<p>mu-mkdir – create a new Maildir</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] mkdir [OPTIONS] DIR...</code></pre><h2>DESCRIPTION</h2>
<p><b>mu mkdir</b> is the command for creating Maildirs as per <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5). A maildir is a a directory with subdirectories <i>new</i>, <i>cur</i> and <i>tmp</i>.</p>

<p>The command does not use the <b>mu</b> database.</p>

<p>If creation fails for any reason, <b>no</b> attempt is made to remove any parts that were created. This is for safety reasons.</p> <h2>MKDIR OPTIONS</h2> <h3>--mode <i>mode</i></h3>
<p>Set the file access mode for the new maildir(s) as in <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1). The default is 0755.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>EXAMPLE</h2> <pre>$ mu mkdir tom dick harry
</pre> 
<p>creates three maildirs, <i>tom</i>, <i>dick</i> and <i>harry</i>.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1)</p>
