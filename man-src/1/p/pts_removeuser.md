---
title: "pts_removeuser(1)"
name: "pts_removeuser"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_removeuser/"
description: "pts_removeuser – Removes a user from a Protection Database group"
---

<p>pts_removeuser – Removes a user from a Protection Database group</p> <h2>SYNOPSIS</h2>
<p>pts removeuser -user &lt;user name&gt;+ -group &lt;group name&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts rem -u &lt;user name&gt;+ -g &lt;group name&gt;+ [-c &lt;cell name&gt;] [-n] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts removeuser</b> command removes each user or machine named by the <b>-user</b> argument from each group named by the <b>-group</b> argument.</p>
<p>To add users to a group, use the <b>pts adduser</b> command. To list group membership, use the <b>pts membership</b> command. To remove users from a group and delete the group's entry completely in a single step, use the <b>pts delete</b> command.</p> <h2>CAUTIONS</h2>
<p>AFS compiles each user's group membership as he or she authenticates. Any users who have valid tokens when they are removed from a group retain the privileges extended to that group's members until they discard their tokens or reauthenticate.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-user</b> &lt;<i>user name</i>&gt;+</dt> 
<dd>Specifies the name of each user entry or the IP address (complete or wildcard-style) of each machine entry to remove.</dd> 
<dt><b>-group</b> &lt;<i>group name</i>&gt;+</dt> 
<dd>Names each group from which to remove members.</dd> 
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
<p>The following example removes user smith from the groups &quot;staff&quot; and &quot;staff:finance&quot;. Note that no switch names are necessary because only a single instance is provided for the first argument (the username).</p>

<pre>   % pts removeuser smith staff staff:finance
</pre>
<p>The following example removes three machine entries, which represent all machines in the Example Corporation network, from the group &quot;bin-prot&quot;:</p>

<pre>   % pts removeuser -user 138.255.0.0 192.12.105.0 192.12.106.0 -group bin-prot
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The required privilege depends on the setting of the fifth privacy flag in the Protection Database for the group named by the <b>-group</b> argument (use the <b>pts examine</b> command to display the flags):</p>
<ul> <li>If it is the hyphen, only the group's owner and members of the system:administrators group can remove members.</li> <li>If it is lowercase &quot;r&quot;, members of the group can also remove other members.</li>
</ul>
<p>(It is not possible to set the fifth flag to uppercase &quot;R&quot;.)</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_adduser</b>(1), <b>pts_examine</b>(1), <b>pts_membership</b>(1), <b>pts_setfields</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
