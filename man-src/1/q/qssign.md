---

title: "qssign(1)"
name: "qssign"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qssign/"
description: "qssign - an utility to sign and verify the integrity of log data."
---

qssign - an utility to sign and verify the integrity of log data. 

<h2>SYNOPSIS</h2>

 qssign -s|S &lt;secret&gt; [-e] [-v]

<h2>DESCRIPTION</h2>

 qssign is a log data integrity check tool. It reads log data from stdin (pipe) and writes the signed data to stdout.

<h2>OPTIONS</h2>

<dl>
<dt>-s &lt;secret&gt;
</dt><dd> Passphrase used to calculate signature.
</dd><dt>-S &lt;program&gt;
</dt><dd> Specifies a program which writes the passphrase to stdout.
</dd><dt>-e
</dt><dd> Writes end marker when stopping data signing.
</dd><dt>-v
</dt><dd> Verification mode checking the integrity of signed data.</dd></dl>

<h2>EXAMPLE</h2>

 Sign: 

 
&nbsp;TransferLog&nbsp;&quot;|/bin/qssign -s password -e |/bin/qsrotate -o&nbsp;/var/log/apache/access_log&quot; 

 

 Verify: 

 
&nbsp;cat access_log | qssign -s password -v 

<h2>SEE ALSO</h2>

 <a HREF="/docs/linux/man/1-qsexec/">qsexec</a>(1), <a HREF="/docs/linux/man/1-qsfilter2/">qsfilter2</a>(1), <a HREF="/docs/linux/man/1-qsgeo/">qsgeo</a>(1), <a HREF="/docs/linux/man/1-qsgrep/">qsgrep</a>(1), <a HREF="/docs/linux/man/1-qshead/">qshead</a>(1), <a HREF="/docs/linux/man/1-qslog/">qslog</a>(1), <a HREF="/docs/linux/man/1-qslogger/">qslogger</a>(1), <a HREF="/docs/linux/man/1-qspng/">qspng</a>(1), <a HREF="/docs/linux/man/1-qsrotate/">qsrotate</a>(1), <a HREF="/docs/linux/man/1-qstail/">qstail</a>(1)

<h2>AUTHOR</h2>

 Pascal Buchbinder, <a rel="nofollow" HREF="http://opensource.adnovum.ch/mod_qos/">http://opensource.adnovum.ch/mod_qos/</a>
