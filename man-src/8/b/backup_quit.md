---
title: "backup_quit(8)"
name: "backup_quit"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_quit/"
description: "backup_quit – Leaves interactive mode"
---

<p>backup_quit – Leaves interactive mode</p> <h2>SYNOPSIS</h2>
<p>quit [-help]</p><p>q [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup quit</b> command exits interactive mode, returning the issuer to the regular shell prompt at which the <b>backup</b> or <b>backup interactive</b> command was issued to enter interactive mode. The command has no effect when issued outside interactive mode. Issuing the Ctrl-D command also exits interactive mode.</p> <h2>CAUTIONS</h2>
<p>To exit interactive mode, all jobs must be completed. Use the <b>backup</b> <b>jobs</b> command to list any jobs currently pending or executing, and the <b>backup kill</b> command to terminate them as necessary.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command exits interactive mode:</p>

<pre>   backup&gt; quit
   %
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_interactive</b>(8), <b>backup_jobs</b>(8), <b>backup_kill</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
