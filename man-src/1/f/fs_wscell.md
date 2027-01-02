---
title: "fs_wscell(1)"
name: "fs_wscell"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_wscell/"
description: "fs_wscell – Returns the name of the cell to which a machine belongs"
---

<p>fs_wscell – Returns the name of the cell to which a machine belongs</p> <h2>SYNOPSIS</h2>
<p>fs wscell [-help]</p><p>fs ws [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs wscell</b> command returns the name of the local machine's home cell.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output displays the client's current home cell, thus the contents of the local <i>/etc/openafs/ThisCell</i> file at the time when the client was started, in the format</p>

<pre>   This workstation belongs to cell '&lt;cellname&gt;'
</pre> <h2>EXAMPLES</h2>
<p>The following example results when the fs wscell is issued on a machine in the Example Organization cell:</p>

<pre>   % fs wscell
   This workstation belongs to cell 'example.org'
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs_whereis</b>(1), <b>fs_whichcell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
