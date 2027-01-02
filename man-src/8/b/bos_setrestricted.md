---
title: "bos_setrestricted(8)"
name: "bos_setrestricted"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_setrestricted/"
description: "bos_setrestricted – place a server in restricted mode"
---

<p>bos_setrestricted – place a server in restricted mode</p> <h2>SYNOPSIS</h2>
<pre><code>bos setrestricted -server &lt;machine name&gt; -mode (0 | 1)
[-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>bos setrestricted</b> command places the server in restricted mode. This mode increases the security of the bos server by removing access to a number of bos commands that are only used whilst configuring a system.</p>
<p>When a server is in restricted mode, access to <b>bos_exec</b>, <b>bos uninstall</b>, <b>bos install</b>, <b>bos create</b>, <b>bos delete</b>, <b>bos prune</b> is denied, and the use of <b>bos getlog</b> is limited.</p> <h2>CAUTIONS</h2>
<p>Once a server has been placed in restricted mode, it may not be opened up again using a remote command. That is, <b>bos setrestricted</b> has no method of placing the server in unrestricted mode. Once a server is restricted, it can only be opened up again by sending it a SIGFPE, which must be done as root on the local machine.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine to restrict.</dd> 
<dt><b>-mode</b> &lt;<i>mode</i>&gt;</dt> 
<dd>Indicates whether to turn restricted mode off or on. Pass a 1 to turn restricted mode on, and pass a 0 to turn restricted mode off. The latter will only work if the server is already running in unrestricted mode, and thus won't do anything immediately, but can be used to change the corresponding entry in <b>BosConfig</b>(5).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged in as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p>
<p>As noted above, this command cannot be run against servers which are already in restricted mode.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>bos</b>(8), <b>bos_getrestricted</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 Simon Wilkinson &lt;simon@sxw.org.uk&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Simon Wilkinson for OpenAFS.</p>
