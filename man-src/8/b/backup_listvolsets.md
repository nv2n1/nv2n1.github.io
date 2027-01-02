---
title: "backup_listvolsets(8)"
name: "backup_listvolsets"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_listvolsets/"
description: "backup_listvolsets – Lists volume set entries from the Backup Database"
---

<p>backup_listvolsets – Lists volume set entries from the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup listvolsets [-name &lt;volume set name&gt;] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup listv [-n &lt;volume set name&gt;] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup listvolsets</b> command displays the Backup Database records for either</p>
<ul> <li>All volume sets and their volume entries, if the <b>-name</b> argument is omitted.</li> <li>The volume set specified by the <b>-name</b> argument, along with its volume entries.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>volume set name</i>&gt;</dt> 
<dd>Names the volume set to display. If this argument is omitted, the output lists all volume sets defined in the Backup Database.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The entry for each volume set begins with the &quot;Volume set&quot; header and the volume set's name. A temporary volume set's name is followed by the string &quot; (temporary)&quot;. Each volume entry follows on a separate line, indicating the entry's index number and the server, partition, and volume names it matches. The output uses the metacharacter notation described on the <b>backup addvolentry</b> reference page. Use the index number to identify volume entries when deleting them with the <b>backup delvolentry</b> command.</p> <h2>EXAMPLES</h2>
<p>The following example shows the volume entries in the three volume sets currently defined in the Backup Database:</p>

<pre>   % backup listvolsets
   Volume set user:
       Entry   1: server .*, partition .*, volumes: user.*\.backup
   Volume set sun
       Entry   1: server .*, partition .*, volumes: sun4x_55\..*
       Entry   2: server .*, partition .*, volumes: sun4x_56\..*
   Volume set rs
       Entry   1: server .*, partition .*, volumes: rs_aix42\..*
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_addvolentry</b>(8), <b>backup_addvolset</b>(8), <b>backup_delvolentry</b>(8), <b>backup_delvolset</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
