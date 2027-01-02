---
title: "bos_removehost(8)"
name: "bos_removehost"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_removehost/"
description: "bos_removehost – Removes a database server machine from the CellServDB file"
---

<p>bos_removehost – Removes a database server machine from the CellServDB file</p> <h2>SYNOPSIS</h2>
<p>bos removehost -server &lt;machine name&gt; -host &lt;host name&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos removeh -s &lt;machine name&gt; -ho &lt;host name&gt;+ [-c &lt;cell name&gt;] [-n] [-l] [-he]</p><h2>DESCRIPTION</h2>
<p>The <b>bos removehost</b> command removes the entry for each database server machine specified with the <b>-host</b> argument from the <i>/etc/openafs/server/CellServDB</i> file on the server machine named by the <b>-server</b> argument.</p> <h2>CAUTIONS</h2>
<p>After executing this command (and waiting for the Update Server to propagate the changes, if it is used), restart the database server processes on all database server machines to force election of a quorum that includes the new set of machines listed in the <i>/etc/openafs/server/CellServDB</i> file. The <i>OpenAFS Quick Start Guide</i> explains in more detail how to add and remove database server machines.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to change the <i>/etc/openafs/server/CellServDB</i> file. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8). <p>In cells that use the Update Server to distribute the contents of the <i>/etc/openafs/server</i> directory, it is conventional to specify only the system control machine as a value for the <b>-server</b> argument. Otherwise, repeat the command for each file server machine. For further discussion, see <b>bos</b>(8).</p> </dd> 
<dt><b>-host</b> &lt;<i>host name</i>&gt;+</dt> 
<dd>Specifies the fully-qualified host name (such as &quot;fs2.example.com&quot;) of each database server machine to remove from the <b>CellServDB</b> file.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command removes the former database server machine &quot;db2.example.com&quot; from the <i>CellServDB</i> file on the system control machine &quot;fs1.example.com&quot;.</p>

<pre>   % bos removehost -server fs1.example.com -host db2.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_addhost</b>(8), <b>bos_listhosts</b>(8)</p>
<p>The <i>OpenAFS Quick Start Guide</i> at &lt;http://docs.openafs.org/QuickStartUnix/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
