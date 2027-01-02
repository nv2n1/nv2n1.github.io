---
title: "pts_delete(1)"
name: "pts_delete"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_delete/"
description: "pts_delete – Deletes a Protection Database entry"
---

<p>pts_delete – Deletes a Protection Database entry</p> <h2>SYNOPSIS</h2>
<p>pts delete -nameorid &lt;user or group name or id&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts d -na &lt;user or group name or id&gt;+ [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts delete</b> command removes each entry specified by the <b>-nameorid</b> argument from the Protection Database. Deleting entries affects other parts of the system in various ways:</p>
<ul> <li>Deleted users and groups still appear on access control lists (ACLs), but are listed by AFS UID or GID rather than by name, because there is no longer an associated name to which to translate the ID. To remove these obsolete entries from ACLs, use the <b>fs cleanacl</b> command.</li> <li>Deleting a user or machine's entry removes it from the membership list of any group to which it belonged.</li> <li>Deleting a group entry removes it from the membership list of any user or machine entry that belonged to the group, and also increments the group-creation quota of the group's creator by one, even if the creator no longer owns the group.</li>
</ul>
<p>To remove a user or machine from a group without actually deleting the entry, use the <b>pts removeuser</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nameorid</b> &lt;<i>user or group name or ID</i>&gt;+</dt> 
<dd>Specifies the name or AFS UID of each user, the name or AFS GID of each group, or the IP address (complete or wildcard-style) or AFS UID of each machine entry to delete. It is acceptable to mix users, machines, and groups on the same command line, as well as names (IP addresses for machines) and IDs. Precede the GID of each group with a hyphen to indicate that it is negative.</dd> 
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
<p>The following example deletes the user entries &quot;pat&quot; and &quot;terry&quot;:</p>

<pre>   % pts delete pat terry
</pre>
<p>The following example deletes the Protection Database entry of the group with AFS GID -215.</p>

<pre>   % pts delete -215
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must belong to the system:administrators group to delete user and machine entries. To delete group entries, the issuer must either own the group or belong to the system:administrators group.</p> <h2>SEE ALSO</h2>
<p><b>fs_cleanacl</b>(1), <b>pts</b>(1), <b>pts_removeuser</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
