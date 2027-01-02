---
title: "pts_examine(1)"
name: "pts_examine"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_examine/"
description: "pts_examine – Displays a Protection Database entry"
---

<p>pts_examine – Displays a Protection Database entry</p> <h2>SYNOPSIS</h2>
<p>pts examine -nameorid &lt;user or group name or id&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-auth] [-help] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts e -na &lt;user or group name or id&gt;+ [-c &lt;cell name&gt;] [-no] [-l] [-f] [-a] [-h] [-e] [-co &lt;config directory&gt;]</p><p>pts check -na &lt;user or group name or id&gt;+ [-c &lt;cell name&gt;] [-no] [-l] [-f] [-a] [-h] [-e] [-co &lt;config directory&gt;]</p><p>pts che -na &lt;user or group name or id&gt;+ [-c &lt;cell name&gt;] [-no] [-l] [-f] [-a] [-h] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts examine</b> command displays information from the Protection Database entry of each user, machine or group specified by the <b>-nameorid</b> argument.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-nameorid &lt;<i>user or group name or id</i>&gt;+</dt> 
<dd>Specifies the name or AFS UID of each user, the name or AFS GID of each group, or the IP address (complete or wildcard-style) or AFS UID of each machine for which to display the Protection Database entry. It is acceptable to mix users, machines, and groups on the same command line, as well as names (IP addresses for machines) and IDs. Precede the GID of each group with a hyphen to indicate that it is negative.</dd> 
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
<p>The output for each entry consists of two lines that include the following fields:</p>
<dl> 
<dt>Name</dt> 
<dd>The contents of this field depend on the type of entry:</dd>
</dl> <ul> <li>For a user entry, it is the username that the user types when authenticating with AFS.</li> <li>For a machine entry, it is either the IP address of a single machine in dotted decimal format, or a wildcard notation that represents a group of machines on the same network. See the <b>pts createuser</b> reference page for an explanation of the wildcard notation.</li> <li>For a group entry, it is one of two types of group name. If the name has a colon between the two parts, it represents a regular group and the part before the prefix reflects the group's owner. A prefix-less group does not have the owner field or the colon. For more details on group names, see the <b>pts creategroup</b> reference page.</li>
</ul> 
<dl> 
<dt>id</dt> 
<dd>A unique number that the AFS server processes use to identify AFS users, machines and groups. AFS UIDs for user and machine entries are positive integers, and AFS GIDs for group entries are negative integers. AFS UIDs and GIDs are similar in function to the UIDs and GIDs used in local file systems such as UFS, but apply only to AFS operations.</dd> 
<dt>owner</dt> 
<dd>The user or group that owns the entry and thus can administer it (change the values in most of the fields displayed in the output of this command), or delete it entirely. The Protection Server automatically records the system:administrators group in this field for user and machine entries at creation time.</dd> 
<dt>creator</dt> 
<dd>The user who issued the <b>pts createuser</b> or <b>pts creategroup</b> command to create the entry. This field serves as an audit trail, and cannot be changed.</dd> 
<dt>membership</dt> 
<dd>An integer that for users and machines represents the number of groups to which the user or machine belongs. For groups, it represents the number of group members.</dd> 
<dt>flags</dt> 
<dd>A string of five characters, referred to as <i>privacy flags</i>, which indicate who can display or administer certain aspects of the entry.</dd>
</dl> <dl> 
<dt>s</dt> 
<dd>Controls who can issue the <b>pts examine</b> command to display the entry.</dd> 
<dt>o</dt> 
<dd>Controls who can issue the <b>pts listowned</b> command to display the groups that a user or group owns.</dd> 
<dt>m</dt> 
<dd>Controls who can issue the <b>pts membership</b> command to display the groups a user or machine belongs to, or which users or machines belong to a group.</dd> 
<dt>a</dt> 
<dd>Controls who can issue the <b>pts adduser</b> command to add a user or machine to a group. It is meaningful only for groups, but a value must always be set for it even on user and machine entries.</dd> 
<dt>r</dt> 
<dd>Controls who can issue the <b>pts removeuser</b> command to remove a user or machine from a group. It is meaningful only for groups, but a value must always be set for it even on user and machine entries.</dd>
</dl> <p>Each flag can take three possible types of values to enable a different set of users to issue the corresponding command:</p>
<ul> <li>A hyphen (-) designates the members of the system:administrators group and the entry's owner. For user entries, it designates the user in addition.</li> <li>The lowercase version of the letter applies meaningfully to groups only, and designates members of the group in addition to the individuals designated by the hyphen.</li> <li>The uppercase version of the letter designates everyone.</li>
</ul> <p>For example, the flags &quot;SOmar&quot; on a group entry indicate that anyone can examine the group's entry and display the groups that it owns, and that only the group's members can display, add, or remove its members.</p>
<p>The default privacy flags for user and machine entries are &quot;S----&quot;, meaning that anyone can display the entry. The ability to perform any other functions is restricted to members of the system:administrators group and the entry's owner (as well as the user for a user entry).</p>
<p>The default privacy flags for group entries are &quot;S-M--&quot;, meaning that all users can display the entry and the members of the group, but only the entry owner and members of the system:administrators group can perform other functions. The defaults for the privacy flags may be changed by running <b>ptserver</b> with the <b>-default_access</b> option. See <b>ptserver</b>(8) for more discussion of the <b>-default_access</b> option.</p> <dl> 
<dt>group quota</dt> 
<dd>The number of additional groups the user is allowed to create. The <b>pts</b> <b>createuser</b> command sets it to 20 for both users and machines, but it has no meaningful interpretation for a machine, because it is not possible to authenticate as a machine. Similarly, it has no meaning in group entries that only deal with the local cell and the <b>pts creategroup</b> command sets it to 0 (zero); do not change this value. <p>When using cross-realm authentication, a special group of the form system:authuser@FOREIGN.REALM is created by an administrator and used. If the group quota for this special group is greater than zero, then aklog will automatically register foreign users in the local PTS database, add the foreign user to the system:authuser@FOREIGN.REALM, and decrement the group quota by one.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example displays the user entry for &quot;terry&quot; and the machine entry 158.12.105.44.</p>

<pre>   % pts examine terry 158.12.105.44
   Name: terry, id: 1045, owner: system:administrators, creator: admin,
     membership: 9, flags: S----, group quota: 15.
   Name: 158.12.105.44, id: 5151, owner: system:administrators,
     creator: byu, membership: 1, flags: S----, group quota: 20.
</pre>
<p>The following example displays the entries for the AFS groups with GIDs -673 and -674.</p>

<pre>   % pts examine -673 -674
   Name: terry:friends, id: -673, owner: terry, creator: terry,
     membership: 5, flags: S-M--, group quota: 0.
   Name: smith:colleagues, id: -674, owner: smith, creator: smith,
     membership: 14, flags: SOM--, group quota: 0.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The required privilege depends on the setting of the first privacy flag in the Protection Database entry of each entry specified by the <b>-nameorid</b> argument:</p>
<ul> <li>If it is lowercase &quot;s&quot;, members of the system:administrators group and the user associated with a user entry can examine it, and only members of the system:administrators group can examine a machine or group entry.</li> <li>If it is uppercase &quot;S&quot;, anyone who can access the cell's database server machines can examine the entry.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_adduser</b>(1), <b>pts_chown</b>(1), <b>pts_creategroup</b>(1), <b>pts_createuser</b>(1), <b>pts_listowned</b>(1), <b>pts_membership</b>(1), <b>pts_removeuser</b>(1), <b>pts_rename</b>(1), <b>pts_setfields</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
