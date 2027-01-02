---
title: "pts_rename(1)"
name: "pts_rename"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_rename/"
description: "pts_rename – Changes the name of a Protection Database entry"
---

<p>pts_rename – Changes the name of a Protection Database entry</p> <h2>SYNOPSIS</h2>
<p>pts rename -oldname &lt;old name&gt; -newname &lt;new name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts ren -o &lt;old name&gt; -ne &lt;new name&gt; [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts rename</b> command changes the name of the user, machine, or group entry specified by the <b>-oldname</b> argument to the name specified by the <b>-newname</b> argument. It is not possible to change a user or machine entry's name to look like a regular group entry's name (have a colon in it).</p>
<p>Members of the system:administrators group can change a regular group name into a prefix-less name and vice versa. When changing a prefix-less group name into a regular group name or a regular group name to another regular group name, the owner field of the new name (the part before the colon) must correctly reflect the group's owner.</p>
<p>Changing a regular group's owner with the <b>pts chown</b> command automatically changes the owner field (the part before the colon) of the group's name, but does not change the owner field of any groups owned by the group. Use this command to rename those groups to a form that accurately reflects their ownership.</p> <h2>CAUTIONS</h2>
<p>By convention, many aspects of an AFS user account have the same name as the user's Protection Database entry, including the Authentication Database entry, volume, and mount point. When using this command to change a user name, also change the names of all related entities to maintain consistency. For instructions, see the chapter on user accounts in the <i>OpenAFS Administration Guide</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-oldname</b> &lt;<i>old name</i>&gt;</dt> 
<dd>Specifies the current full name of the entry.</dd> 
<dt><b>-newname</b> &lt;<i>new name</i>&gt;</dt> 
<dd>Specifies the new full name for the entry. For regular groups, the owner field (the part before the colon) of the new name must reflect the actual ownership of the group.</dd> 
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
<p>The following example changes the name of the group staff, owned by the privileged user &quot;admin&quot;, to &quot;admin:staff&quot;:</p>

<pre>   % pts rename -oldname staff -newname admin:staff
</pre>
<p>The following example changes the name of the group &quot;admin:finance&quot; to the group &quot;finance&quot;. The issuer must belong to the system:administrators group.</p>

<pre>   % pts rename -oldname admin:finance -newname finance
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>To change a regular group name to a prefix-less name or vice versa, or to change a user or machine entry's name, the issuer must belong to the system:administrators group.</p>
<p>To change a group name to a new name of the same type (regular or prefix-less), the issuer must own the group or belong to the system:administrators group.</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_chown</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
