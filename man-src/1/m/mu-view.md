---
title: "mu-view(1)"
name: "mu-view"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-view/"
description: "mu-view – display an e-mail message file"
---

<p>mu-view – display an e-mail message file</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON OPTIONS] view [OPTIONS] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mu view</b> is the <b>mu</b> command for displaying e-mail message files. It works on message files and does <i>not</i> require the message to be indexed in the database.</p>

<p>The command shows some common headers (From:, To:, Cc:, Bcc:, Subject: and Date:), the list of attachments and either the plain-text or html body of the message (if any), or its s-expression representation.</p>

<p>If no message file is provided, the command reads the message from standard-input.</p> <h2>VIEW OPTIONS</h2> <h3>-o, --format <i>format</i></h3>
<p>Use the given output format, one of:</p>

<dl> 
<dt>—</dt> 
<dd><b>plain</b>: use the plain-text body; this is the default,</dd> 
<dt>—</dt> 
<dd><b>html</b>: use the HTML body,</dd> 
<dt>—</dt> 
<dd><b>sexp</b>: show the S-expression representation of the message.</dd>
</dl> <h3>--summary-len <i>number</i></h3>
<p>Instead of displaying the full message, output a summary based upon the first <i>number</i> lines of the message.</p> <h3>--terminate</h3>
<p>Terminate messages with \f (<i>form-feed</i>) characters when displaying them. This is useful when you want to further process them.</p> <h3>--decrypt</h3>
<p>Attempt to decrypt encrypted message bodies. This is only possible if <b>mu</b> was built with crypto-support.</p> <h3>--auto-retrieve</h3>
<p>Attempt to retrieve crypto-keys automatically from the network, when needed.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1)</p>
