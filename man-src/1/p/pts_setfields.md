---
title: "pts_setfields(1)"
name: "pts_setfields"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_setfields/"
description: "pts_setfields – Sets privacy flags or quota for a Protection Database entry"
---

<p>pts_setfields – Sets privacy flags or quota for a Protection Database entry</p> <h2>SYNOPSIS</h2>
<p>pts setfields -nameorid &lt;user or group name or id&gt;+ [-access &lt;set privacy flags&gt;] [-groupquota &lt;set limit on group creation&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts setf -na &lt;user or group name or id&gt;+ [-ac &lt;set privacy flags&gt;] [-g &lt;set limit on group creation&gt;] [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-au] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts setfields</b> command sets the group-creation quota, the privacy flags, or both, associated with each user, machine, or group entry specified by the <b>-nameorid</b> argument.</p>
<p>To examine the current quota and privacy flags, use the <b>pts examine</b> command.</p> <h2>CAUTIONS</h2>
<p>Changing a machine or group's group-creation quota is allowed, but not recommended. The concept is meaningless for machines and groups, because it is impossible to authenticate as a group or machine.</p>
<p>Similarly, some privacy flag settings do not have a sensible interpretation. &quot;OPTIONS&quot; specifies the appropriate settings.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nameorid</b> &lt;<i>user or group name or id</i>&gt;+</dt> 
<dd>Specifies the name or AFS UID of each user, the IP address (complete or wildcard-style) of each machine, or the name or AFS GID of each machine for which to set privacy flags or group-creation quota. It is acceptable to mix users, machines, and groups on the same command line, as well as names (IP addresses for machines) and IDs. Precede the GID of each group with a hyphen to indicate that it is negative.</dd> 
<dt><b>-access</b> &lt;<i>privacy flags</i>&gt;</dt> 
<dd>Specifies the privacy flags to apply to each entry. Provide a string of five characters, one for each of the permissions. If this option is omitted, the current setting remains unchanged. <p>Set each flag to achieve the desired combination of permissions. If the following list does not mention a certain setting, it is not acceptable. For further discussion of the privacy flags, see <b>pts_examine</b>(1).</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The first flag determines who can use the <b>pts examine</b> command to display information from a user, machine or group's Protection Database entry.</dd>
</dl> <ul> <li>Set it to lowercase &quot;s&quot; to permit the members of the system:administrators group to display a user, machine, or group entry, the associated user to display a user entry, and the owner or members of a group to display the group entry.</li> <li>Set it to uppercase &quot;S&quot; to permit anyone who can access the cell's database server machines to display a user, machine, or group entry.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>The second flag determines who can use the <b>pts listowned</b> command to list the groups that a user or group owns.</dd>
</dl> <ul> <li>Set it to the hyphen (&quot;-&quot;) to permit the members of the system:administrators group and a user to list the groups he or she owns, or to permit the members of the system:administrators group and a group's owner to list the groups that a group owns.</li> <li>Set it to uppercase letter &quot;O&quot; to permit anyone who can access the cell's database server machines to list the groups owned by a machine or group entry.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>The third flag determines who can use the <b>pts membership</b> command to list the groups to which a user or machine belongs, or the users and machines that belong to a group.</dd>
</dl> <ul> <li>Set it to the hyphen (&quot;-&quot;) to permit the members of the system:administrators group and a user to list the groups he or she belongs to, to permit the members of the <b>system:administrators</b> group to list the groups a machine belongs to, or to permit the members of the system:administrators group and a group's owner to list the users and machines that belong to it.</li> <li>Set it to lowercase &quot;m&quot; to permit members of a group to list the other members. (For user and machine entries, this setting is equivalent to the hyphen.)</li> <li>Set it to uppercase &quot;M&quot; to permit anyone who can access the cell's database server machines to list membership information for a user, machine or group.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>The fourth flag determines who can use the <b>pts adduser</b> command to add users and machines as members of a group. This flag has no sensible interpretation for user and machine entries, but must be set nonetheless, preferably to the hyphen.</dd>
</dl> <ul> <li>Set it to the hyphen (&quot;-&quot;) to permit the members of the system:administrators group and the owner of the group to add members.</li> <li>Set it to lowercase &quot;a&quot; to permit members of a group to add other members.</li> <li>Set it to uppercase &quot;A&quot; to permit anyone who can access the cell's database server machines to add members to a group.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>The fifth flag determines who can use the <b>pts removeuser</b> command to remove users and machines from membership in a group. This flag has no sensible interpretation for user and machine entries, but must be set nonetheless, preferably to the hyphen.</dd>
</dl> <ul> <li>Set it to the hyphen (&quot;-&quot;) to permit the members of the system:administrators group and the owner of the group to remove members.</li> <li>Set it to lowercase &quot;r&quot; to permit members of a group to remove other members.</li>
</ul>  
<dl> 
<dt><b>-groupquota</b> &lt;<i>group creation quota</i>&gt;</dt> 
<dd>Specifies the number of additional groups a user can create (it does not matter how many he or she has created already). Do not include this argument for a group or machine entry.</dd> 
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
<p>The following example changes the privacy flags on the group &quot;operators&quot;, retaining the default values of the first, second and third flags, but setting the fourth and fifth flags to enable the group's members to add and remove other members.</p>

<pre>   % pts setfields -nameorid operators -access S-Mar
</pre>
<p>The following example changes the privacy flags and sets group quota on the user entry &quot;admin&quot;. It retains the default values of the first, fourth, and fifth flags, but sets the second and third flags, to enable anyone to list the groups that &quot;admin&quot; owns and belongs to. Users authenticated as &quot;admin&quot; can create an additional 50 groups.</p>

<pre>   % pts setfields -nameorid admin -access SOM-- -groupquota 50
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>To edit group entries or set the privacy flags on any type of entry, the issuer must own the entry or belong to the system:administrators group. To set group-creation quota on a user entry, the issuer must belong to the system:administrators group.</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_adduser</b>(1), <b>pts_examine</b>(1), <b>pts_listowned</b>(1), <b>pts_membership</b>(1), <b>pts_removeuser</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
