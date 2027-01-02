---
title: "fs_getverify(1)"
name: "fs_getverify"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_getverify/"
description: "fs_getverify – Displays the state of data verification for AFS store operations [Windows only]"
---

<p>fs_getverify – Displays the state of data verification for AFS store operations [Windows only]</p> <h2>SYNOPSIS</h2>
<pre><code>fs getverify [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fs getverify</b> command shows the status of data verification for store data operations in the AFS client. When enabled, each store data operation is followed by a matching fetch data request. If the data does not match, the operation is repeated. The complement of this command is <b>fs setverify</b> which sets the status of data verification in the client.</p> <h2>CAUTIONS</h2>
<p>The <b>fs getverify</b> command is only available on Microsoft Windows. There is no equivalent for other platforms.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If data verification is enabled, the output is:</p>

<pre>   Data verify mode is currently on.
</pre>
<p>If data verification is disabled, the output is:</p>

<pre>   Data verify mode is currently off.
</pre> <h2>EXAMPLES</h2>
<p>There is only one way to invoke <b>fs getverify</b>:</p>

<pre>   % fs getverify
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>No special privileges are required for this command.</p> <h2>SEE ALSO</h2>
<p><b>fs_setverify</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Jeffrey Altman &lt;jaltman@your-file-system.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jeffrey Altman for OpenAFS.</p>
