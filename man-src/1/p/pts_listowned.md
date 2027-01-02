---
title: "pts_listowned(1)"
name: "pts_listowned"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_listowned/"
description: "pts_listowned – Show the Protection Database groups owned by a user or group"
---

<p>pts_listowned – Show the Protection Database groups owned by a user or group</p> <h2>SYNOPSIS</h2>
<p>pts listowned -nameorid &lt;user or group name or id&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts listo -na &lt;user or group name or id&gt;+ [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts listowned</b> command lists the groups owned by each user or group specified by the <b>-nameorid</b> argument.</p>
<p>To list any <i>orphaned group</i>s, whose owners have themselves been deleted from the Protection Database, provide a value of 0 (zero) for the <b>-nameorid</b> argument. To change the owner to a user or group that still exists, use the <b>pts chown</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nameorid</b> &lt;<i>user or group name or id</i>&gt;+</dt> 
<dd>Specifies the name or AFS UID of each user, or the name or AFS GID of each group, for which to display the list of owned groups. It is acceptable to mix users and groups on the same command line, as well as names and IDs. Precede the GID of each group with a hyphen to indicate that it is negative. <p>A value of 0 (zero) lists group entries for groups whose owners no longer have entries in the Protection Database.</p> </dd> 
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
<p>The first line of the output indicates the name and AFS UID or AFS GID of each user or group for which ownership information is requested, in the following format:</p>

<pre>   Groups owned by &lt;name&gt; (id: &lt;ID&gt;) are:
</pre>
<p>A list of groups follows. The list does not include groups owned by groups that the user or group owns, or to which the user or group belongs. If the user or group does not own any groups, only the header line appears.</p>
<p>The following error message appears if the issuer is not privileged to view ownership information. By default, for both user and group entries the second privacy flag is the hyphen, which denies permission to anyone other than the user (for a user entry) and the members of the system:administrators group.</p>

<pre>   pts: Permission denied so failed to get owner list for &lt;name&gt; (id: &lt;ID&gt;)
</pre> <h2>EXAMPLES</h2>
<p>The following example lists the groups owned by user terry and shows that the group &quot;terry:friends&quot; does not own any groups:</p>

<pre>   % pts listowned terry terry:friends
   Groups owned by terry (id: 1045) are:
     terry:friends
     terry:project1
     terry:project2
   Groups owned by terry:friends (id: -673) are:
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The required privilege depends on the setting of the second privacy flag in the Protection Database entry of each user or group indicated by the <b>-nameorid</b> argument (use the <b>pts examine</b> command to display the flags):</p>
<ul> <li>If it is the hyphen and the <b>-nameorid</b> argument specifies a group, only the members of the system:administrators group and the owner of a group can list the groups it owns.</li> <li>If it is the hyphen and the <b>-nameorid</b> argument specifies a user, only the members of the system:administrators group and the associated user can list the groups he or she owns.</li> <li>If it is uppercase letter &quot;O&quot;, anyone who can access the cell's database server machines can list the groups owned by this user or group.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_chown</b>(1), <b>pts_examine</b>(1), <b>pts_setfields</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
