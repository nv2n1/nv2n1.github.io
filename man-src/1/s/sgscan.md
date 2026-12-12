---

title: "sgscan(1)"
name: "sgscan"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgscan/"
description: "sgscan – scan an file or mailbox for viruses/spams"
---

<p> sgscan &#8211; scan an file or mailbox for viruses/spams</p>
<h2>SYNOPSIS</h2>
<p> <code>sgscan</code> [--help] [--config filename] [--debug level] [--clean] [--verbose] [--quiet] [--av-only] files&#8230;</p>
<h2>DESCRIPTION</h2>
<p> This command is a part of sagator. It can be used to scan files or mailboxes for viruses/spams. It also can be used to clean mailboxes (if some viruses passes through sagator).</p>
<h2>OPTIONS</h2>
<dl>
<dt>--help</dt>
<dd> Display a short help text.</dd>
<dt>--config filename</dt>
<dd> Load &quot;filename&quot; as alternate config. This filename must be without &quot;.py&quot; extension.</dd>
<dt>--debug level</dt>
<dd> Set debug level to &quot;level&quot;. You can specifi level from 0 to 9.</dd>
<dt>--clean</dt>
<dd> Clean all known viruses from mailboxes.</dd>
<dt>--quiet</dt>
<dd> Quiet output. If an infection/spam will be found, only increment an counter and do not display anything.</dd>
<dt>--verbose</dt>
<dd> Verbose output. Also clean emails are shown. Virus name &quot;CLEAN&quot; will be shown.</dd>
<dt>--progress</dt>
<dd> Show progress indicator. Shows total number of emails in mailbox, email counter, infection/spam count and estimation time.</dd>
<dt>--av-only</dt>
<dd> Use only antivirus scanners and do not use antispam scanners.</dd></dl>
<h2>EXAMPLES</h2>
<dl>
<dt>Scan all mailboxes for viruses.</dt>
<dd> <code>sgscan</code> --av-only /var/mail/*</dd>
<dt>Scan and clean all mailboxes:</dt>
<dd> <code>sgscan</code> --clean /var/mail/*</dd></dl>
<h2>AUTHOR</h2>
<p> Jan ONDREJ (SAL) &lt;ondrejj (at) salstar.sk&gt;</p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-sgfilter/">sgfilter</a>(1), <a href="/docs/linux/man/8-sagator/">sagator</a>(8), <a href="/docs/linux/man/8-sqback/">sqback</a>(8) </p>
