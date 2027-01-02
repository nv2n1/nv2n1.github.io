---
title: "mu-verify(1)"
name: "mu-verify"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-verify/"
description: "mu-verify – verify message signatures and display information about them"
---

<p>mu-verify – verify message signatures and display information about them</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] verify [OPTIONS] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mu verify</b> is the <b>mu</b> command for verifying message signatures (such as PGP/GPG signatures) and displaying information about them. The sub-command works on message files, and does not require the message to be indexed in the database.</p>

<p>If no message file is provided, the command expects the message on standard-input.</p> <h2>VERIFY OPTIONS</h2> <h3>-r, --auto-retrieve</h3>
<p>Attempt to find keys online (see the <b>auto-key-retrieve</b> option in the <b>gnupg</b>(1) documentation).</p> <h3>--decrypt</h3>
<p>Attempt to decrypt the message.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>EXAMPLES</h2>
<p>To display aggregated (one-line) information about the verification status in a message:</p> <pre>$ mu verify msgfile
</pre> 
<p>To display information about all the signatures:</p> <pre>$ mu verify --verbose msgfile
</pre> 
<p>If you only want to use the exit code, you can use:</p> <pre>$ mu verify --quiet msgfile
</pre> <p>which does not give any output unless there is an error.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1)</p>
