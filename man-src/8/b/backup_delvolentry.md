---
title: "backup_delvolentry(8)"
name: "backup_delvolentry"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_delvolentry/"
description: "backup_delvolentry – Deletes a volume entry from a volume set"
---

<p>backup_delvolentry – Deletes a volume entry from a volume set</p> <h2>SYNOPSIS</h2>
<p>backup delvolentry -name &lt;volume set name&gt; -entry &lt;volume set index&gt; [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup delvole -n &lt;volume set name&gt; -e &lt;volume set index&gt; [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup delvolentry</b> command deletes the indicated volume entry from the volume set specified with the <b>-name</b> argument. Use the <b>-entry</b> argument to identify the volume entry by its index number. To display the index numbers, use the <b>backup listvolsets</b> command.</p>
<p>If there are any remaining volume entries with index numbers higher than the deleted entry, their indexes are automatically decremented to eliminate any gaps in the indexing sequence.</p> <h2>CAUTIONS</h2>
<p>Deleting volume entries from a temporary volume set is possible only within the interactive session in which the volume set was created.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>volume set name</i>&gt;</dt> 
<dd>Names the volume set from which to delete a volume entry.</dd> 
<dt><b>-entry</b> &lt;<i>volume set index</i>&gt;</dt> 
<dd>Specifies the index number of the volume entry to delete. Use the <b>backup</b> <b>listvolsets</b> command to display the index numbers for a volume set's volume entries.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command deletes the fourth volume entry from the volume set called &quot;sys&quot;:</p>

<pre>   % backup delvolentry -name sys -entry 4
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_addvolentry</b>(8), <b>backup_addvolset</b>(8), <b>backup_delvolset</b>(8), <b>backup_listvolsets</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
