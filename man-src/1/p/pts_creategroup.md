---
title: "pts_creategroup(1)"
name: "pts_creategroup"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_creategroup/"
description: "pts_creategroup – Creates an (empty) Protection Database group entry"
---

<p>pts_creategroup – Creates an (empty) Protection Database group entry</p> <h2>SYNOPSIS</h2>
<p>pts creategroup -name &lt;group name&gt;+ [-owner &lt;owner of the group&gt;] [-id &lt;id (negated) for the group&gt;+] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts createg -na &lt;group name&gt;+ [-o &lt;owner of the group&gt;] [-i &lt;id (negated) for the group&gt;+] [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><p>pts cg -na &lt;group name&gt;+ [-o &lt;owner of the group&gt;] [-i &lt;id (negated) for the group&gt;+] [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts creategroup</b> command creates an entry in the Protection Database for each group specified by the <b>-name</b> argument. The entry records the issuer of the command as the group's creator, and as the group's owner unless the <b>-owner</b> argument names an alternate user or group as the owner.</p>
<p>There are two types of groups:</p>
<ul> <li><i>regular</i>, the names of which have two parts separated by a colon. The part before the colon names the group's owner. Any user can create such groups.</li> <li><i>prefix-less</i>, which do not have an owner prefix. Only members of the system:administrators group can create prefix-less groups.</li>
</ul>
<p>Creating a group lowers the issuer's group-creation quota by one. This is true even if the <b>-owner</b> argument is used to assign ownership to an alternate user or group. To display a user's group-creation quota, use the <b>pts examine</b> command; to set it, use the <b>pts setfields</b> command.</p>
<p>AFS group ID (AFS GID) numbers are negative integers and by default the Protection Server assigns a GID that is one less (more negative) than the current value of the &quot;max group id&quot; counter in the Protection Database, decrementing the counter by one for each group. Members of the system:administrators group can use the <b>-id</b> argument to assign specific AFS GID numbers. If any of the specified GIDs is lower (more negative) than the current value of the &quot;max group id&quot; counter, the counter is reset to that value. It is acceptable to specify a GID greater (less negative) than the current value of the counter, but the creation operation fails if an existing group already has it. To display or set the value of the &quot;max group id&quot; counter, use the <b>pts listmax</b> or <b>pts</b> <b>setmax</b> command, respectively.</p> <h2>OUTPUT</h2>
<p>The command generates the following string to confirm creation of each group:</p>

<pre>   group &lt;name&gt; has id &lt;AFS GID&gt;
</pre> <h2>CAUTIONS</h2>
<p>Although using the <b>-owner</b> argument to designate a machine entry as a group's owner does not generate an error, it is not recommended. The Protection Server does not extend the usual privileges of group ownership to users logged onto the machine.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>group name</i>&gt;</dt> 
<dd>Specifies the name of each group to create. Provide a string of up to 63 characters, which can include lowercase (but not uppercase) letters, numbers, and punctuation marks. A regular name includes a single colon (&quot;:&quot;) to separate the two parts of the name; the colon cannot appear in a prefix-less group name. <p>A regular group's name must have the following format:</p>  <pre>   &lt;owner_name&gt;:&lt;group_name&gt;
    </pre> <p>and the &lt;owner_name&gt; field must reflect the actual owner of the group, as follows:</p> </dd>
</dl> <ul> <li>If the optional <b>-owner</b> argument is not included, the field must match the AFS username under which the issuer is currently authenticated.</li> <li>If the <b>-owner</b> argument names an alternate AFS user, the field must match that AFS username.</li> <li>If the <b>-owner</b> argument names another regular group, the field must match the owning group's owner field (the part of its name before the colon). If the <b>-owner</b> argument names a prefix-less group, the field must match the owning group's complete name.</li>
</ul> 
<dl> 
<dt><b>-owner</b> &lt;<i>owner of the group</i>&gt;</dt> 
<dd>Specifies a user or group as the owner for each group, rather than the issuer of the command. Provide either an AFS username or the name of a regular or prefix-less group. An owning group must already have at least one member. This requirement prevents assignment of self-ownership to a group during its creation; use the <b>pts chown</b> command after issuing this command, if desired.</dd> 
<dt><b>-id</b> &lt;<i>id for the group</i>&gt;</dt> 
<dd>Specifies a negative integer AFS GID number for each group, rather than allowing the Protection Server to assign it. Precede the integer with a hyphen (&quot;-&quot;) to indicate that it is negative. <p>If this argument is used and the <b>-name</b> argument names multiple new groups, it is best to provide an equivalent number of AFS GIDs. The first GID is assigned to the first group, the second to the second group, and so on. If there are fewer GIDs than groups, the Protection Server assigns GIDs to the unmatched groups based on the &quot;max group id&quot; counter. If there are more GIDs than groups, the excess GIDs are ignored. If any of the GIDs is lower (more negative) than the current value of the &quot;max group id&quot; counter, the counter is reset to that value.</p> </dd> 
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
<p>In the following example, the user pat creates groups called &quot;pat:friends&quot; and &quot;pat:colleagues&quot;.</p>

<pre>   % pts creategroup -name pat:friends pat:colleagues
</pre>
<p>The following example shows a member of the system:administrators group creating the prefix-less group &quot;staff&quot; and assigning its ownership to the system:administrators group rather than to herself.</p>

<pre>   % pts creategroup -name staff -owner system:administrators
</pre>
<p>In the following example, the user pat creates a group called &quot;smith:team-members&quot;, which is allowed because the <b>-owner</b> argument specifies the required value (&quot;smith&quot;).</p>

<pre>   % pts creategroup -name smith:team-members -owner smith
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must belong to the system:administrators group to create prefix-less groups or include the <b>-id</b> argument.</p>
<p>To create a regular group, the issuer must</p>
<ul> <li>Be authenticated. The command fails if the <b>-noauth</b> flag is provided.</li> <li>Have a group-creation quota greater than zero. The <b>pts examine</b> command displays this quota.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_examine</b>(1), <b>pts_listmax</b>(1), <b>pts_setfields</b>(1), <b>pts_setmax</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
