---
title: "pts_membership(1)"
name: "pts_membership"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_membership/"
description: "pts_membership – Displays the membership list for a user or group"
---

<p>pts_membership – Displays the membership list for a user or group</p> <h2>SYNOPSIS</h2>
<p>pts membership -nameorid &lt;user or group name or id&gt;+ [-supergroups] [-expandgroups] [-cell &lt;cell name&gt;] [-localauth] [-noauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts m -na &lt;user or group name or id&gt;+ [-s] [-ex] [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-en] [-co &lt;config directory&gt;]</p><p>pts groups -na &lt;user or group name or id&gt;+ [-s] [-ex] [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-en] [-co &lt;config directory&gt;]</p><p>pts g -na &lt;user or group name or id&gt;+ [-s] [-ex] [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-en] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts membership</b> command lists the groups to which each user or machine specified by the <b>-nameorid</b> argument belongs, or lists the users and machines that belong to each group specified by the <b>-nameorid</b> argument.</p>
<p>It is not possible to list the members of the system:anyuser or system:authuser groups, and they do not appear in the list of groups to which a user belongs.</p>
<p>To add users or machine to groups, use the <b>pts adduser</b> command; to remove them, use the <b>pts removeuser</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nameorid</b> &lt;<i>user or group name or id</i>&gt;+</dt> 
<dd>Specifies the name or AFS UID of each user entry, the IP address (complete or wildcard-style) or AFS UID of each machine entry, or the name or AFS GID of each group, for which to list group membership. It is acceptable to mix users, machines, and groups on the same command line, as well as names and IDs. Precede the GID of each group with a hyphen to indicate that it is negative.</dd> 
<dt><b>-supergroups</b></dt> 
<dd>List the groups to which each group specified by the <b>-nameorid</b> argument belongs, in addition to user and machine members. Group membership may be nested when <b>ptserver</b> is compiled with the SUPERGROUPS option enabled.</dd> 
<dt><b>-expandgroups</b></dt> 
<dd>Instead of listing only the groups in which the user or machine is a direct member, list every group in which the user or machine belongs, including membership due to nested groups, for each user or machine specified by the <b>-nameorid</b> argument. <p>Instead of listing groups which are members of a group, list every user and machine which is a member of a group, including the users and machines which are members due to nested groups, for each group specified by the <b>-nameorid</b> argument.</p> <p>Group membership may be nested when <b>ptserver</b> is compiled with the SUPERGROUPS option enabled.</p> </dd> 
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
</dl> <h2>OUTPUT</h2>
<p>For each user and machine, the output begins with the following header line, followed by a list of the groups to which the user or machine belongs:</p>

<pre>   Groups &lt;name&gt; (id: &lt;AFS UID&gt;) is a member of:
</pre>
<p>For each group, the output begins with the following header line, followed by a list of the users and machines who belong to the group:</p>

<pre>   Members of &lt;group_name&gt; (id: &lt;AFS GID&gt;) are:
</pre> <h2>EXAMPLES</h2>
<p>The following example lists the groups to which the user &quot;pat&quot; belongs and the members of the group &quot;smith:friends&quot;. Note that third privacy flag for the &quot;pat&quot; entry was changed from the default hyphen to enable a non-administrative user to obtain this listing.</p>

<pre>   % pts membership pat smith:friends
   Groups pat (id: 1144) is a member of:
     smith:friends
     staff
     johnson:project-team
   Members of smith:friends (id: -562) are:
     pat
     terry
     jones
     richard
     thompson
</pre>
<p>The following example shows how to list the groups to which nested groups belong. In this example the group &quot;executives&quot; is a member of the group &quot;management&quot; and the group &quot;management&quot; is a member of the group &quot;staff&quot;. The group &quot;management&quot; is called a supergroup of the group &quot;executives&quot; and the group &quot;staff&quot; is called a supergroup of the group &quot;management&quot;.</p>

<pre>   % pts membership executives
   Members of executives (id: -208) are:
     jane
   % pts membership executives -supergroups
   Members of executives (id: -208) are:
     jane
   Groups executives (id: -208) is a member of:
     management
   % pts membership management -supergroups
   Members of management (id: -207) are:
     executives
     mary
     sarah
     carol
   Groups management (id: -207) is a member of:
      staff
   % pts membership staff -supergroups
   Members of staff (id: -206) are:
     sales
     marketing
     engineering
     management
   Groups staff (id: -206) is a member of:
</pre>
<p>The following example shows how to find all the users which belong to a group, including users of nested groups. In this example, the user &quot;jane&quot; is listed as an expanded member of the group &quot;management&quot; instead of the group &quot;executives&quot;.</p>

<pre>   % pts membership management -expandgroups
   Expanded Members of management (id: -207) are:
     jane
     mary
     sarah
     carol
</pre>
<p>The following example shows how to find all the groups a user is a member of, including membership due to nested groups. In this example the user &quot;jane&quot; is a direct member of the group &quot;executives&quot;. The &quot;-expandgroups&quot; flag shows all the groups to which &quot;jane&quot; has membership status.</p>

<pre>   % pts membership jane
   Groups jane (id: 7) is a member of:
     executives
   % pts membership jane -expandgroups
   Expanded Groups jane (id: 7) is a member of:
     staff
     management
     executives
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>Members of the system:ptsviewers and system:administrators groups can always use this command in any of its variations. Additionally, a user can always list the groups to which they belong, and the owner of a group can always list the members of the group.</p>
<p>Additional privileges may be granted by the setting of the third privacy flag in the Protection Database entry of each user or group indicated by the <b>-nameorid</b> argument (use the <b>pts examine</b> command to display the flags):</p>
<ul> <li>If it is a hyphen, the default permissions described above apply.</li> <li>If it is lowercase &quot;m&quot; and the <b>-nameorid</b> argument specifies a group, then members of that group can also list the other members. A privacy flag of &quot;m&quot; only changes the permissions when set for a group. Setting this flag for a user or a machine has no effect.</li> <li>If it is uppercase &quot;M&quot;, anyone who can access the cell's database server machines can list the membership of the group or the groups to which that user or machine belongs, depending on what type of entry the flag is set on.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_adduser</b>(1), <b>pts_examine</b>(1), <b>pts_removeuser</b>(1), <b>pts_setfields</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
