---
title: "upserver(8)"
name: "upserver"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upserver/"
description: "upserver – Initializes the server portion of the Update Server"
---

<p>upserver – Initializes the server portion of the Update Server</p> <h2>SYNOPSIS</h2>
<pre><code>upserver [&lt;directory&gt;+] [-crypt &lt;directory&gt;+]
[-clear &lt;directory&gt;+] [-auth &lt;directory&gt;+]
[-rxbind] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upserver</b> command initializes the server portion of the Update Server (the &quot;upserver&quot; process). In the conventional configuration, its binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The <b>upserver</b> command is not normally issued at the command shell prompt but rather placed into a file server machine's <i>/etc/openafs/BosConfig</i> file with the <b>bos create</b> command. If it is ever issued at the command shell prompt, the issuer must be logged onto a database server machine as the local superuser &quot;root&quot;.</p>
<p>The <b>upserver</b> command specifies which of the directories on the local disk are eligible for distribution in response to requests from the client portion of the Update Server (the <b>upclient</b> process) running on other machines. If no directories are specified, the <b>upserver</b> process distributes the contents of any directory on its local disk.</p>
<p>The <b>upserver</b> process can distribute a directory's contents in encrypted or unencrypted form. By default, it does not use encryption unless an <b>upclient</b> process requests it (this default is equivalent to setting the <b>-clear</b> flag). When the <b>-crypt</b> flag is provided, the <b>upserver</b> process only fulfills requests for encrypted transfer.</p>
<p>The <b>upclient</b> and <b>upserver</b> processes always mutually authenticate, whether or not the data they pass is encrypted; they use the key with the highest key version number in the <i>/etc/openafs/server/KeyFile</i> file to construct a server ticket for mutual authentication.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>CAUTIONS</h2>
<p>Do not use the Update Server to distribute the contents of the <i>/etc/openafs/server</i> directory without the <b>-crypt</b> flag. The contents of this directory are sensitive.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;<i>directory</i>&gt;+</dt> 
<dd>Names each directory to distribute in unencrypted form (because they appear before the first <b>-crypt</b> or <b>-clear</b> flag on the command line). If this argument is omitted, all directories on the machine's local disk are eligible for distribution.</dd> 
<dt><b>-crypt</b> &lt;<i>directory</i>&gt;+</dt> 
<dd>Precedes a list of one or more directories that the <b>upserver</b> process distributes only in encrypted form.</dd> 
<dt><b>-clear</b> &lt;<i>directory</i>&gt;+</dt> 
<dd>Precedes a list of one or more directories that the <b>upserver</b> process distributes in unencrypted form unless the <b>upclient</b> process requests them in encrypted form. Use this argument only if a list of directories headed by the <b>-crypt</b> flag precedes it on the command line.</dd> 
<dt><b>-auth</b> &lt;<i>directory</i>&gt;+</dt> 
<dd>Precedes a list of one or more directories which the upserver process distributes using a form of encryption that is intermediate in complexity and security between the unencrypted and encrypted levels set by the <b>-clear</b> and <b>-crypt</b> arguments. Do not use this argument, because the <b>upclient</b> process does not have a corresponding argument that it can use to request data transfer at this level.</dd> 
<dt><b>-rxbind</b></dt> 
<dd>Bind the Rx socket to the primary interface only. (If not specified, the Rx socket will listen on all interfaces.)</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example bos create command defines and starts an <b>upserver</b> process on the host machine &quot;fs1.example.com&quot;. The last parameter (enclosed in quotes) instructs the <b>upserver</b> process to distribute the contents of the <i>/usr/lib/openafs</i> directory in unencrypted form and the contents of the <i>/etc/openafs/server</i> directory in encrypted form.</p>

<pre>   % bos create  -server fs1.example.com -instance upserver -type simple \
       -cmd &quot;/usr/lib/openafs/upserver /usr/lib/openafs -crypt /etc/openafs/server&quot;
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the superuser &quot;root&quot; on a file server machine to issue the command at a command shell prompt. It is conventional instead to create and start the process by issuing the <b>bos create</b> command.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>bos_create</b>(8), <b>upclient</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
