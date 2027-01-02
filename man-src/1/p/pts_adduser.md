---
title: "pts_adduser(1)"
name: "pts_adduser"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_adduser/"
description: "pts_adduser – Adds a user or machine to a Protection Database group"
---

<p>pts_adduser – Adds a user or machine to a Protection Database group</p> <h2>SYNOPSIS</h2>
<p>pts adduser -user &lt;user name&gt;+ -group &lt;group name&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts ad -u &lt;user name&gt;+ -g &lt;group name&gt;+ [-c &lt;cell name&gt;] [-n] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts adduser</b> command adds each user or machine entry named by the <b>-user</b> argument as a member of each group named by the <b>-group</b> argument.</p>
<p>To remove members of a group, use the <b>pts removeuser</b> command. To list the groups to which a user or machine belongs, or the members of a specified group, use the <b>pts membership</b> command.</p> <h2>CAUTIONS</h2>
<p>After being added as a group member, a currently authenticated user must reauthenticate (for example, by issuing the <b>aklog</b> or <b>klog.krb5</b> commands) to obtain permissions granted to the group on an access control list (ACL).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-user</b> &lt;<i>user name</i>&gt;+</dt> 
<dd>Specifies the name of each user or machine entry to add to each group named by the <b>-group</b> argument. The name of a machine entry resembles an IP address and can use the wildcard notation described on the <b>pts</b> <b>createuser</b> reference page. The user or machine entry must already exist in the Protection Database.</dd> 
<dt><b>-group</b> &lt;<i>group name</i>&gt;+</dt> 
<dd>Specifies the complete name (including the owner prefix if applicable) of each group to which to add members. The group entry must already exist in the Protection Database.</dd> 
<dt><b>-auth</b></dt> 
<dd>Use the calling user's tokens to communicate with the Protection Server. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-config</b> &lt;<i>config directory</i>&gt;</dt> 
<dd>Use an alternate config directory. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-encrypt</b></dt> 
<dd>Encrypts any communication with the Protection Server. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-force</b></dt> 
<dd>Enables the command to continue executing as far as possible when errors or other problems occur, rather than halting execution at the first error.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity anonymous to the issuer. For more details, see <b>pts</b>(1).</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example adds user smith to the group system:administrators.</p>

<pre>   % pts adduser -user smith -group system:administrators
</pre>
<p>The following example adds users &quot;jones&quot;, &quot;terry&quot;, and <b>pat</b> to the smith:colleagues group.</p>

<pre>   % pts adduser -user jones terry pat -group smith:colleagues
</pre>
<p>The following example adds the machine entries in the Example Corporation subnet to the group &quot;bin-prot&quot;. Because of the IP address range of the Example Corporation subnet, the system administrator was able to group the machines into three machine entries (using the wildcard notation discussed on the <b>pts createuser</b> reference page).</p>

<pre>   % pts adduser -user 138.255.0.0 192.12.105.0 192.12.106.0 -group bin-prot
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The required privilege depends on the setting of the fourth privacy flag in the Protection Database entry for each group named by the <b>-group</b> argument (use the <b>pts examine</b> command to display the flags):</p>
<ul> <li>If it is the hyphen, only the group's owner and members of the system:administrators group can add members.</li> <li>If it is lowercase &quot;a&quot;, current members of the group can add new members.</li> <li>If it is uppercase &quot;A&quot;, anyone who can access the cell's database server machines can add new members.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_createuser</b>(1), <b>pts_examine</b>(1), <b>pts_membership</b>(1), <b>pts_removeuser</b>(1), <b>pts_setfields</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
