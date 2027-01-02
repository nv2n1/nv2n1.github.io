---
title: "fs_checkservers(1)"
name: "fs_checkservers"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_checkservers/"
description: "fs_checkservers – Displays the status of server machines"
---

<p>fs_checkservers – Displays the status of server machines</p> <h2>SYNOPSIS</h2>
<p>fs checkservers [-cell &lt;cell to check&gt;] [-all] [-fast] [-interval &lt;seconds between probes&gt;] [-help]</p><p>fs checks [-c &lt;cell to check&gt;] [-a] [-f] [-i &lt;seconds between probes&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs checkservers</b> command reports whether certain AFS server machines are accessible from the local client machine. The machines belong to one of two classes, and the Cache Manager maintains a list of them in kernel memory:</p>
<ul> <li>The database server machines for every cell listed in the local <i>/etc/openafs/CellServDB file</i>, plus any machines added to the memory list by the <b>fs newcell</b> command since the last reboot.</li> <li>All file server machines the Cache Manager has recently contacted, and which it probably needs to contact again soon. In most cases, the Cache Manager holds a callback on a file or volume fetched from the machine.</li>
</ul>
<p>If the Cache Manager is unable to contact the vlserver process on a database server machine or the <b>fileserver</b> process on a file server machine, it marks the machine as inaccessible. (Actually, if a file server machine is multihomed, the Cache Manager attempts to contact all of the machine's interfaces, and only marks the machine as down if the <b>fileserver</b> fails to reply via any of them.) The Cache Manager then periodically (by default, every three minutes) sends a probe to each marked machine, to see if it is still inaccessible. If a previously inaccessible machine responds, the Cache Manager marks it as accessible and no longer sends the periodic probes to it.</p>
<p>The <b>fs checkservers</b> command updates the list of inaccessible machines by having the Cache Manager probe a specified set of them:</p>
<ul> <li>By default, only machines that are marked inaccessible and belong to the local cell (the cell listed in the local <i>/etc/openafs/ThisCell</i> file).</li> <li>If the <b>-cell</b> argument is included, only machines that are marked inaccessible and belong to the specified cell.</li> <li>If the <b>-all</b> flag is included, all machines marked inaccessible.</li>
</ul>
<p>If the <b>-fast</b> flag is included, the Cache Manager does not probe any machines, but instead reports the results of the most recent previous probe.</p>
<p>To set the interval between probes rather than produce a list of inaccessible machines, use the <b>-interval</b> argument. The non-default setting persists until the machine reboots; to preserve it across reboots, put the appropriate <b>fs checkservers</b> command in the machine's AFS initialization files.</p> <h2>CAUTIONS</h2>
<p>The command can take quite a while to complete, if a number of machines do not respond to the Cache Manager's probe. The Cache Manager probes machines sequentially and waits a standard timeout period before marking the machine as unresponsive, to allow for slow network communication. To make the command shell prompt return quickly, put the command in the background. It is harmless to interrupt the command by typing Ctrl-C or another interrupt signal.</p>
<p>Note that the Cache Manager probes only server machines marked inaccessible in its memory list. A server machine's absence from the output does not necessarily mean that it is functioning, because it possibly is not included in the memory list at all (if, for example, the Cache Manager has not contacted it recently). For the same reason, the output is likely to vary on different client machines.</p>
<p>Unlike most <b>fs</b> commands, the fs checkservers command does not refer to the AFSCELL environment variable.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cell</b> &lt;<i>cell to check</i>&gt;</dt> 
<dd>Names each cell in which to probe server machines marked as inaccessible. Provide the fully qualified domain name, or a shortened form that disambiguates it from the other cells listed in the local <i>/etc/openafs/CellServDB</i> file. Combine this argument with the <b>-fast</b> flag if desired, but not with the <b>-all</b> flag. Omit both this argument and the <b>-all</b> flag to probe machines in the local cell only.</dd> 
<dt><b>-all</b></dt> 
<dd>Probes all machines in the Cache Manager's memory list that are marked inaccessible. Combine this argument with the <b>-fast</b> flag if desired, but not with the <b>-cell</b> argument. Omit both this flag and the <b>-cell</b> argument to probe machines in the local cell only.</dd> 
<dt><b>-fast</b></dt> 
<dd>Displays the Cache Manager's current list of machines that are inaccessible, rather than sending new probes. The output can as old as the current setting of the probe interval (by default three minutes, and maximum ten minutes).</dd> 
<dt><b>-interval</b> &lt;<i>seconds between probes</i>&gt;</dt> 
<dd>Sets or reports the number of seconds between the Cache Manager's probes to machines in the memory list that are marked inaccessible:</dd>
</dl> <ul> <li>To set the interval, specify a value from the range between 1 and 600 (10 minutes); the default is 180 (three minutes). The issuer must be logged in as the local superuser &quot;root&quot;. The altered setting persists until again changed with this command, or until the machine reboots, at which time the setting returns to the default.</li> <li>Provide a value of 0 (zero) to display the current interval setting. No privilege is required. Do not combine this argument with any other.</li>
</ul> 
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If there are no machines marked as inaccessible, or if all of them now respond to the Cache Manager's probe, the output is:</p>

<pre>   All servers are running.
</pre>
<p>Note that this message does not mean that all server machines in each relevant cell are running. The output indicates the status of only those machines that the Cache Manager probes.</p>
<p>If a machine fails to respond to the probe within the timeout period, the output begins with the string</p>

<pre>   These servers unavailable due to network or server problems:
</pre>
<p>and lists the hostname of each machine on its own line. The Cache Manager stores machine records by Internet address, so the format of each hostname (uppercase or lowercase letters, or an Internet address in dotted decimal format) depends on how the local cell's name service translates it at the time the command is issued. If a server machine is multihomed, the output lists only one of its interfaces (usually, the currently most preferred one).</p>
<p>If the <b>-interval</b> argument is provided with a value between 1 and 600, there is no output. If the value is 0, the output reports the probe interval as follows:</p>

<pre>   The current down server probe interval is &lt;interval&gt; secs
</pre> <h2>EXAMPLES</h2>
<p>The following command displays the Cache Manager's current list of unresponsive machines in the local cell, rather than probing them again. The output indicates that if there were any machines marked inaccessible, they all responded to the previous probe.</p>

<pre>   % fs checkservers -fast
   All servers are running.
</pre>
<p>The following example probes machines in the Cache Manager's memory list that belong to the &quot;example.org&quot; cell:</p>

<pre>   % fs checkservers -cell example.org
   All servers are running.
</pre>
<p>The following example probes all server machines in the Cache Manager's memory list. It reports that two machines did not respond to the probe.</p>

<pre>   % fs checkservers -all
   These servers unavailable due to network or server problems:
   fs1.example.com SV3.EXAMPLE.ORG.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>To set the probe interval, the issuer must be logged in as the local superuser &quot;root&quot;. Otherwise, no privilege is required.</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>ThisCell</b>(5), <b>fs_newcell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
