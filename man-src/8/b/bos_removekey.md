---
title: "bos_removekey(8)"
name: "bos_removekey"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_removekey/"
description: "bos_removekey – Removes a server encryption key from the KeyFile file"
---

<p>bos_removekey – Removes a server encryption key from the KeyFile file</p> <h2>SYNOPSIS</h2>
<p>bos removekey -server &lt;machine name&gt; -kvno &lt;key version number&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos removek -s &lt;machine name&gt; -k &lt;key version number&gt;+ [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos removekey</b> command removes each specified encryption key from the <i>/etc/openafs/server/KeyFile</i> file on the machine named by the <b>-server</b> argument. Use the <b>-kvno</b> argument to identify each key by its key version number; use the <b>bos listkeys</b> command to display the key version numbers.</p> <h2>CAUTIONS</h2>
<p>Before removing a obsolete key, verify that the cell's maximum ticket lifetime has passed since the current key was defined using the <b>kas</b> <b>setpassword</b> and <b>bos addkey</b> commands. This ensures that no clients still possess tickets encrypted with the obsolete key.</p>
<p>This command can only remove keys from the <i>/etc/openafs/server/KeyFile</i> file; the <i>/etc/openafs/server/KeyFileExt</i> cannot be modified by this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to change the <i>/etc/openafs/server/KeyFile</i> file. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8). <p>In cells that use the Update Server to distribute the contents of the <i>/etc/openafs/server</i> directory, it is conventional to specify only the system control machine as a value for the <b>-server</b> argument. Otherwise, repeat the command for each file server machine. For further discussion, see <b>bos</b>(8).</p> </dd> 
<dt><b>-kvno</b> &lt;<i>key version number</i>&gt;+</dt> 
<dd>Specifies the key version number of each key to remove.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command removes the keys with key version numbers 5 and 6 from the <i>KeyFile</i> file on the system control machine &quot;fs1.example.com&quot;.</p>

<pre>   % bos removekey -server fs1.example.com -kvno 5 6
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_addkey</b>(8), <b>bos_listkeys</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
