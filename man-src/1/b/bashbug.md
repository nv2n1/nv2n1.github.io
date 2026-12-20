---
title: "bashbug(1)"
name: "bashbug"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bashbug/"
description: "bashbug – report a bug in bash"
---

<p>bashbug – report a bug in bash</p> <h2>SYNOPSIS</h2>
<pre><code>bashbug [--help] [--version]
    [bug-report-email-addresses]</code></pre><h2>DESCRIPTION</h2>
<p><b>bashbug</b> is a utility for reporting bugs in Bash to the maintainers.</p>
<p><b>bashbug</b> will start up your preferred editor with a preformatted bug report template for you to fill in. Save the file and quit the editor once you have completed the missing fields. <b>bashbug</b> will notify you of any problems with the report and ask for confirmation before sending it. By default the bug report is mailed to both the GNU developers and the Debian Bash maintainers. The recipients can be changed by giving a comma separated list of <i>bug-report-email-addresses</i>.</p>
<p>If you invoke <b>bashbug</b> by accident, just quit your editor. You will always be asked for confirmation before a bug report is sent.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show a brief usage message and exit.</p>
<p><b>--version</b></p>
<p>Show the version of <b>bashbug</b> and exit.</p>
<p><b>bug-report-email-addresses</b></p>
<p>Comma separated list of recipients´ email addresses. By default the report is mailed to both the GNU developers and the Debian Bash maintainers.</p> <h2>ENVIRONMENT</h2>
<p><b>DEFEDITOR</b></p>
<p>Editor to use for editing the bug report.</p>
<p><b>EDITOR</b></p>
<p>Editor to use for editing the bug report (overridden by <b>DEFEDITOR</b>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b>reportbug</b>(1), <b>update-alternatives</b>(8) for preferred editor.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christer Andersson &lt;klamm@comhem.se&gt; for the Debian project (but may be used by others).</p>
