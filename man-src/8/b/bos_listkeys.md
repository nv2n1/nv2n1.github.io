---
title: "bos_listkeys(8)"
name: "bos_listkeys"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_listkeys/"
description: "bos_listkeys – Displays the server encryption keys from the KeyFile file"
---

<p>bos_listkeys – Displays the server encryption keys from the KeyFile file</p> <h2>SYNOPSIS</h2>
<p>bos listkeys -server &lt;machine name&gt; [-showkey] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos listk -se &lt;machine name&gt; [-sh] [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos listkeys</b> command formats and displays the list of server encryption keys from the <i>/etc/openafs/server/KeyFile</i> file on the server machine named by the <b>-server</b> argument. It is equivalent to <b>asetkey</b> <b>list</b>, but can be run remotely.</p>
<p>To edit the list of keys, use the <b>asetkey</b> command; see <b>asetkey</b>(8) for more information. You can also remove keys remotely using the <b>bos</b> <b>removekey</b> command. If you are using the Authentication Server (<b>kaserver</b>) rather than a Kerberos v5 KDC, use the <b>bos addkey</b> command instead of <b>asetkey</b> to add a new key.</p> <h2>CAUTIONS</h2>
<p>Displaying actual keys on the standard output stream (by including the <b>-showkey</b> flag) is a security exposure. Displaying a checksum is sufficient for most purposes.</p>
<p>This command will only list keys in the <i>KeyFile</i>; it cannot display keys from a <i>KeyFileExt</i>. A server running a modern, secure installation using only keys for the rxkad-k5 extension will yield no keys in the output of this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine from which to display the KeyFile file. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8). <p>For consistent performance in the cell, the output must be the same on every server machine. <b>asetkey</b>(8) explains how to keep the machines synchronized.</p> </dd> 
<dt><b>-showkey</b></dt> 
<dd>Displays the octal digits that constitute each key. Anyone who has access to the resulting output will have complete access to the AFS cell and will be able to impersonate the AFS cell to any client, so be very careful when using this option.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output includes one line for each server encryption key listed in the <i>KeyFile</i> file, identified by its key version number.</p>
<p>If the <b>-showkey</b> flag is included, the output displays the actual string of eight octal numbers that constitute the key. Each octal number is a backslash and three decimal digits.</p>
<p>If the <b>-showkey</b> flag is not included, the output represents each key as a checksum, which is a decimal number derived by encrypting a constant with the key.</p>
<p>Following the list of keys or checksums, the string &quot;Keys last changed&quot; indicates when a key was last added to the <i>KeyFile</i> file. The words &quot;All done&quot; indicate the end of the output.</p>
<p>For mutual authentication to work properly, the output from the command &quot;kas examine afs&quot; must match the key or checksum with the same key version number in the output from this command.</p> <h2>EXAMPLES</h2>
<p>The following example shows the checksums for the keys stored in the <i>KeyFile</i> file on the machine &quot;fs3.example.com&quot;.</p>

<pre>   % bos listkeys fs3.example.com
   key 1 has cksum 972037177
   key 3 has cksum 2825175022
   key 4 has cksum 260617746
   key 6 has cksum 4178774593
   Keys last changed on Mon Apr 12 11:24:46 1999.
   All done.
</pre>
<p>The following example shows the actual keys from the <i>KeyFile</i> file on the machine &quot;fs6.example.com&quot;.</p>

<pre>   % bos listkeys fs6.example.com -showkey
   key 0 is '\040\205\211\241\345\002\023\211'
   key 1 is '\343\315\307\227\255\320\135\244'
   key 2 is '\310\310\255\253\326\236\261\211'
   Keys last changed on Wed Mar 31 11:24:46 1999.
   All done.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>asetkey</b>(8), <b>bos_addkey</b>(8), <b>bos_removekey</b>(8), <b>bos_setauth</b>(8), <b>kas_examine</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
