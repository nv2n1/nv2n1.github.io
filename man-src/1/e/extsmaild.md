---
title: "extsmaild(1)"
name: "extsmaild"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extsmaild/"
description: "extsmaild – robust sending of e-mail to external commands"
---

<p><code>extsmaild</code> – robust sending of e-mail to external commands</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>extsmaild</code></td> <td>[<code>-m</code> <var>mode</var>] [<code>-t</code>] [<code>-v</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>extsmaild</code> sends messages spooled by extsmail(1). If called without <code>-m</code> specified, or if <code>-m</code> <var>batch</var> is specified, <code>extsmaild</code> operates in batch mode, running as a foreground process and terminating after trying to send all messages; it returns <code>0</code> if all messages were sent successfully, or <code>1</code> if any messages remain unsent.</p>
<p>If called with the <code>-m</code> <var>daemon</var> switch, <code>extsmaild</code> operates as a long running daemon; it monitors the spool directory and when it notices changes to the directory (or a fixed period has elapsed) it tries to send any unsent messages. This means that even on unreliable networks, <code>extsmaild</code> can easily be left alone and relied upon to ultimately send all messages - without manual intervention.</p>
<p>The <code>-t</code> flag can be specified to test the configuration files for <code>extsmaild</code> without running the mail sending process.</p>
<p>The <code>-v</code> flag prints version info to stdout, then exits.</p> <h2>SEE ALSO</h2>
<p>extsmail.conf(5), extsmail.externals(5), extsmail(1)</p> <h2>AUTHORS</h2>
<p><code>extsmaild</code> was written by Laurence Tratt ⟨http://tratt.net/laurie/⟩</p>
