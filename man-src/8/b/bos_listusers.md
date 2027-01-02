---
title: "bos_listusers(8)"
name: "bos_listusers"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_listusers/"
description: "bos_listusers – Lists the privileged users from the UserList file"
---

<p>bos_listusers – Lists the privileged users from the UserList file</p> <h2>SYNOPSIS</h2>
<p>bos listusers -server &lt;machine name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos listu -s &lt;machine name&gt; [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos listusers</b> command lists the user names from the <i>/etc/openafs/server/UserList</i> file on the file server machine named by the <b>-server</b> argument. The users are authorized to issue privileged <b>bos</b> and <b>vos</b> commands.</p>
<p>To edit the list of users, use the <b>bos adduser</b> and <b>bos removeuser</b> commands.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine from which to display the UserList file. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8). <p>For consistent performance in the cell, the output must be the same on every server machine. The <b>bos adduser</b> reference page explains how to keep the machines synchronized.</p> </dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output lists the user name of each user entitled to issue privileged <b>bos</b> and <b>vos</b> commands.</p> <h2>EXAMPLES</h2>
<p>The following example lists the users from UserList file on the machine &quot;fs4.example.com&quot;.</p>

<pre>   % bos listusers fs4.example.com
   SUsers are: pat smith jones terry
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_adduser</b>(8), <b>bos_removeuser</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
