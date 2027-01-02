---
title: "upclient(8)"
name: "upclient"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upclient/"
description: "upclient – Initializes the client portion of the Update Server"
---

<p>upclient – Initializes the client portion of the Update Server</p> <h2>SYNOPSIS</h2>
<pre><code>upclient &lt;hostname&gt; [-crypt] [-clear] [-t &lt;retry time&gt;]
[-verbose]* &lt;dir&gt;+ [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The upclient command initializes the client portion of the Update Server. In the conventional configuration, its binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The upclient command is not normally issued at the command shell prompt but rather placed into a file server machine's <i>/etc/openafs/BosConfig</i> file with the <b>bos create</b> command. If it is ever issued at the command shell prompt, the issuer must be logged onto a database server machine as the local superuser &quot;root&quot;.</p>
<p>The upclient process periodically checks that all files in each local directory named by the <i>dir</i> argument match the files in the corresponding directory on the source machine named by the <i>hostname</i> argument. If a file does not match, the <b>upclient</b> process requests the source copy from the <b>upserver</b> process running on the source machine.</p>
<p>By default, the <b>upclient</b> process requests that the <b>upserver</b> process encrypt the data before transferring it. Use the <b>-clear</b> flag to request unencrypted transfer if appropriate. (The <b>-crypt</b> flag explicitly sets the default.)</p>
<p>In the conventional configuration, separate instances of the <b>upclient</b> process request data from the <i>/usr/lib/openafs</i> and <i>/etc/openafs/server</i> directories, except on machines for which the system control machine is also the binary distribution machine for the machine's system type. The conventional names for the separate instances are &quot;upclientbin&quot; and &quot;upclientetc&quot; respectively.</p>
<p>The <b>upclient</b> and <b>upserver</b> processes always mutually authenticate, whether or not the data they pass is encrypted; they use the key with the highest key version number in the <i>/etc/openafs/server/KeyFile</i> file to construct a server ticket for mutual authentication.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>CAUTIONS</h2>
<p>Do not use the Update Server to distribute the contents of the <i>/etc/openafs/server</i> directory using the <b>-clear</b> option. The contents of this directory are sensitive.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;<i>hostname</i>&gt;</dt> 
<dd>Names either the cell's system control machine (if the requested directory is <i>/etc/openafs/server</i>), or the binary distribution machine for the local machine's CPU and operating system type (if the requested directory is <i>/usr/lib/openafs</i>).</dd> 
<dt><b>-crypt</b></dt> 
<dd>Requests the transfer of data from the upserver process in encrypted form. This is the default; this flag just sets the default explicitly. Do not use this flag with the <b>-clear</b> flag.</dd> 
<dt><b>-clear</b></dt> 
<dd>Requests transfer of data from the <b>upserver</b> process in unencrypted form. Provide this flag or the <b>-crypt</b> flag, but not both.</dd> 
<dt><b>-t</b> &lt;<i>retry time</i>&gt;</dt> 
<dd>Specifies how often to check for changes in each specified directory, as a number of seconds. If this argument is omitted, the default is 300 (5 minutes). This argument determines the maximum amount of time it takes for a change made on the source machine to propagate to this machine.</dd> 
<dt><b>-verbose</b>*</dt> 
<dd>Writes a trace of the upclient process's operations on the standard output stream, which usually corresponds to the machine console. Provide one, two, or three instances of the flag; each additional instance generates increasingly numerous and detailed messages.</dd> 
<dt>&lt;<i>dir</i>&gt;+</dt> 
<dd>Names each directory to check for modified files. The conventional choices are the following:</dd>
</dl> <ul> <li><i>/usr/lib/openafs</i>, in which case the recommended name for the process (assigned with the <b>-instance</b> argument to the <b>bos create</b> command) is &quot;upclientbin&quot;. The <i>hostname</i> is the binary distribution machine for the local machine's system type. You may wish to use the <b>-clear</b> flag for the <i>/usr/lib/openafs</i> directory, since binaries are not particularly sensitive and encrypting them takes system resources.</li> <li><i>/etc/openafs/server</i>, in which case the recommended name for the process (assigned with the <b>-instance</b> argument to the <b>bos create</b> command) is &quot;upclientetc&quot;. The <i>hostname</i> is the cell's system control machine. Use the <b>-crypt</b> flag for the <i>/etc/openafs/server</i> directory, since it contains the <i>KeyFile</i> file and other data vital to cell security.</li>
</ul> 
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following bos create command creates an &quot;upclientbin&quot; process on the machine &quot;fs4.example.com&quot; that refers to the machine &quot;fs1.example.com&quot; as the source for the <i>/usr/lib/openafs</i> directory (thus &quot;fs1.example.com&quot; is the binary distribution machine for machines of &quot;fs4.example.com&quot;'s type). The files in the <i>/usr/lib/openafs</i> directory are distributed every 120 seconds. The command requests transfer in unencrypted form.</p>

<pre>   % bos create  -server fs4.example.com -instance upclientbin -type simple \
                 -cmd &quot;/usr/lib/openafs/upclient fs1.example.com -clear \
                 -t 120 /usr/lib/openafs&quot;
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the superuser &quot;root&quot; on a file server machine to issue the command at a command shell prompt. It is conventional instead to create and start the process by issuing the <b>bos create</b> command.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>bos_create</b>(8), <b>upserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
