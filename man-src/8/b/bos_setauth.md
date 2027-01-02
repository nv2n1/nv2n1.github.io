---
title: "bos_setauth(8)"
name: "bos_setauth"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_setauth/"
description: "bos_setauth – Sets authorization checking requirements for all server processes"
---

<p>bos_setauth – Sets authorization checking requirements for all server processes</p> <h2>SYNOPSIS</h2>
<p>bos setauth -server &lt;machine name&gt; -authrequired (on | off) [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos seta -s &lt;machine name&gt; -a (on | off) [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos setauth</b> command enables or disables authorization checking on the server machine named by the <b>-server</b> argument. When authorization checking is enabled (the normal case), the AFS server processes running on the machine verify that the issuer of a command meets its privilege requirements. When authorization checking is disabled, server processes perform any action for anyone, including the unprivileged user &quot;anonymous&quot;; this security exposure precludes disabling of authorization checking except during installation or emergencies.</p>
<p>To indicate to the server processes that authorization checking is disabled, the BOS Server creates the zero-length file <i>/var/lib/openafs/local/NoAuth</i> on its local disk. All AFS server processes constantly monitor for the <i>NoAuth</i> file's presence and do not check for authorization when it is present. The BOS Server removes the file when this command is used to re-enable authorization checking.</p> <h2>CAUTIONS</h2>
<p>Do not create the <i>NoAuth</i> file directly, except when directed by instructions for dealing with emergencies (doing so requires being logged in as the local superuser &quot;root&quot;). Use this command instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to enable or disable authorization checking. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-authrequired</b> (on | off)</dt> 
<dd>Enables authorization checking if the value is &quot;on&quot;, or disables it if the value is &quot;off&quot;.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example disables authorization checking on the machine &quot;fs7.example.com&quot;:</p>

<pre>   % bos setauth -server fs7.example.com -authrequired off
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>NoAuth</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_restart</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
