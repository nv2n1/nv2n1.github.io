---
title: "rlprrc(5)"
name: "rlprrc"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlprrc/"
description: "rlprrc – remote printing resource file"
---

<p>rlprrc – remote printing resource file</p> <h2>DESCRIPTION</h2>
<p>The <b>rlprrc</b> configuration file is consulted by the remote printing commands (<b>rlpr</b>(1), <b>rlpq</b>(1), and <b>rlprm</b>(1)) to resolve a printqueue or a hostname. It can be used to either lookup a printqueue (printer) for a given host, or a host for a given printqueue. If both the printer and the printhost are known, this file is never consulted.</p>
<p>Initially, the remote printing commands look for the file <i>.rlprrc</i> in the user's home directory. If that file cannot be found or does not provide the information necessary to resolve the query, then the system-wide <i>/etc/rlprrc</i> is consulted (if present). If resolution is still unsuccessful, the command fails.</p>
<p>There is one entry per line - each line has the format:</p>
<p><b>hostname: printer1 printer2 ... printerN</b></p>
<p>Which indicates that host <b>hostname</b> has printers <b>printer1</b> <b>printer2 ... printerN</b> available. In the case where the remote printing command knows the host to print to but does not know which printer to use on that host, the first one (<b>printer1</b> here) will be used.</p>
<p>In the case where the remote printing command knows the printqueue (printer) to print to but does not know what host has that queue, the last host which has the specified printqueue is used. If this behavior is not acceptable, you can force a certain host to always be used for a certain printqueue by putting a <b>!</b> after the printqueue name.</p>
<p>For example, an <b>.rlprrc</b> file containing:</p>
<pre>	foo.baz.org: litho laserjet4! 
	foo.bar.org: laserjet4 lineprinter
</pre>
<p>will always resolve the printqueue <b>laserjet4</b> to <b>foo.baz.org</b> no matter what other hosts have a printqueue named <b>laserjet4</b>.</p>
<p>The <b>rlprrc</b> file is only consulted in situations where a printqueue or hostname needs to be resolved. <b>It is provided only for</b> <b>convenience and is not required.</b></p> <h2>SEE ALSO</h2>
<p><b>rlpr</b>(1), <b>rlpq</b>(1), <b>rlprm</b>(1), <b>rlprd</b>(8)</p> <h2>AUTHOR</h2>
<p>meem &lt;meem@gnu.org&gt;</p>
