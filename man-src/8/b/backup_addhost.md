---
title: "backup_addhost(8)"
name: "backup_addhost"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_addhost/"
description: "backup_addhost – Adds a Tape Coordinator entry to the Backup Database"
---

<p>backup_addhost – Adds a Tape Coordinator entry to the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup addhost -tapehost &lt;tape machine name&gt; [-portoffset &lt;TC port offset&gt;] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup addh -t &lt;tape machine name&gt; [-p &lt;TC port offset&gt;] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup addhost</b> command creates a Tape Coordinator entry in the Backup Database. The entry records</p>
<ul> <li>The host name of the Tape Coordinator machine where the Tape Coordinator (<b>butc</b>) process runs, as specified with the <b>-tapehost</b> argument.</li> <li>The Tape Coordinator's port offset number, as specified with the <b>-portoffset</b> argument. An entry for the port offset must also appear in the <i>/var/lib/openafs/backup/tapeconfig</i> file on the Tape Coordinator machine, where it is mapped to a UNIX device name (for a tape device) or pathname (for a backup data file).</li>
</ul>
<p>Each Tape Coordinator must have its own port offset number, and the command fails if a Backup Database entry already exists for the requested port offset number. To display existing Tape Coordinator entries, use the <b>backup listhosts</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-tapehost</b> &lt;<i>tape machine name</i>&gt;</dt> 
<dd>Specifies the fully-qualified hostname of the machine for which to create a Tape Coordinator entry in the Backup Database. The machine must have an entry in either the cell's naming service (such as the Domain Name Service) or the host file (<i>/etc/hosts</i> or equivalent) on the machine where the command is issued.</dd> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the Tape Coordinator's port offset number. Provide an integer from the range 0 through 58510, or omit this argument to use the default value of 0 (zero). The value must match the port offset number recorded for the same combination of Tape Coordinator and tape device or file in the <i>/var/lib/openafs/backup/tapeconfig</i> file on the Tape Coordinator machine named by the <b>-tapehost</b> argument.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command creates an entry in the Backup Database that assigns port offset number 4 to a Tape Coordinator running on the machine &quot;backup1.example.com&quot;:</p>

<pre>   % backup addhost -tapehost backup1.example.com -portoffset 4
</pre>
<p>The following command creates a Backup Database entry that assigns port offset number 0 to a Tape Coordinator on the machine &quot;backup3.example.com&quot;:</p>

<pre>   % backup addhost backup3.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_delhost</b>(8), <b>backup_listhosts</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
