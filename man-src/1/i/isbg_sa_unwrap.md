---
title: "isbg_sa_unwrap(1)"
name: "isbg_sa_unwrap"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isbg_sa_unwrap/"
description: "isbg_sa_unwrap – unwraps a email bundeled by SpamAssassin."
---

<p>isbg_sa_unwrap – unwraps a email bundeled by SpamAssassin.</p> <h2>SYNOPSIS</h2>
<p>isbg_sa_unwrap [--from &lt;FROM_FILE&gt;] [--to &lt;TO_FILE&gt;]</p><pre><code>isbg_sa_unwrap (-h | --help)</code></pre><p>isbg_sa_unwrap --usage</p><p>isbg_sa_unwrap.py --version</p><h2>DESCRIPTION</h2>
<p>isbg_sa_unwrap unwrap a mail bundled by <i>SpamAssassin</i>.</p>
<p>it parses a <i>rfc2822</i> email message and unwrap it if contains spam attached.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the help screen</dd> 
<dt><b>--usage</b></dt> 
<dd>Show usage information</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information</dd> 
<dt><b>-f</b> <i>FILE</i>, <b>--from</b>=<i>FILE</i></dt> 
<dd>Filename of the email to read and unwrap. If not informed, the stdin will be used</dd> 
<dt><b>-t</b> <i>FILE</i>, <b>--to</b>=<i>FILE</i></dt> 
<dd>Filename to write the unwrapped email. If not informed, the stdout will be used</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-spamassassin/">spamassassin</a>(1)</i>, <i>Mail::SpamAssassin::Conf(3)</i>.</p>
<p>The full documentation for isbg is maintained in &lt;https://isbg.gitlab.io/isbg&gt;</p> <h2>BUGS</h2>
<p>You can report bugs on &lt;https://gitlab.com/isbg/isbg/issues&gt;</p> <h2>Author</h2>
<p>See the CONTRIBUTORS file in the git repository for more information on who wrote and maintains this software</p> <h2>Copyright</h2>
<p>License GPLv3: GNU GPL version 3 https://gnu.org/licenses/gpl.html</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
