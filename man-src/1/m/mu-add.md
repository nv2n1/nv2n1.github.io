---
title: "mu-add(1)"
name: "mu-add"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-add/"
description: "mu-add – add one or more messages to the database"
---

<p>mu-add – add one or more messages to the database</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] add [OPTIONS] FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>mu add</b> is the command to add specific message files to the database. Each file must be specified with an absolute path.</p> <h2>ADD OPTIONS</h2> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>EXIT CODE</h2>
<p>This command returns 0 upon successful completion, or a non-zero exit code otherwise.</p>

<dl> 
<dt>0.</dt> 
<dd>success</dd> 
<dt>2.</dt> 
<dd>no matches found. Try a different query</dd> 
<dt>11.</dt> 
<dd>database schema mismatch. You need to re-initialize <b>mu</b>, see <b>mu-init</b>(1)</dd> 
<dt>19.</dt> 
<dd>failed to acquire lock. Some other program has exclusive access to the <b>mu</b> database</dd> 
<dt>99.</dt> 
<dd>caught an exception</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1), <b>mu-index</b>(1), <b>mu-remove</b>(1)</p>
