---
title: "pts_chown(1)"
name: "pts_chown"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_chown/"
description: "pts_chown – Changes the owner of a Protection Database entry"
---

<p>pts_chown – Changes the owner of a Protection Database entry</p> <h2>SYNOPSIS</h2>
<p>pts chown -name &lt;group name&gt; -owner &lt;new owner&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts cho -na &lt;group name&gt; -o &lt;new owner&gt; [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts chown</b> command designates the user or group named by the <b>-owner</b> argument as the owner of the group named by the <b>-name</b> argument, and records the new owner in the owner field of the group's Protection Database entry.</p>
<p>In the case of regular groups, this command automatically changes the group name's owner prefix (the part of the group name before the colon) to match the new owner. If the new owner is itself a group, then only its owner prefix, not its complete name, becomes the owner prefix in the new name. The change to the owner prefix does not propagate to any groups owned by the group, however. To make the owner prefix of such group-owned groups reflect the new owning group, use the <b>pts rename</b> command.</p>
<p>It is not possible to change a user or machine entry's owner from the default set at creation time, the system:administrators group.</p> <h2>CAUTIONS</h2>
<p>While designating a machine as a group's owner does not cause an error, it is not recommended. The Protection Server does not extend the usual privileges of group ownership to users logged onto the machine.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>group name</i>&gt;</dt> 
<dd>Specifies the current name of the group to which to assign a new owner.</dd> 
<dt><b>-owner</b> &lt;<i>new owner</i>&gt;</dt> 
<dd>Names the user or group to become the group's owner.</dd> 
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
<p>The following example changes the owner of the group &quot;terry:friends&quot; from the user &quot;terry&quot; to the user &quot;pat&quot;. A side effect is that the group name changes to &quot;pat:friends&quot;.</p>

<pre>   % pts chown -name terry:friends -owner pat
</pre>
<p>The following example changes the owner of the group &quot;terry:friends&quot; from the user &quot;terry&quot; to the group &quot;pat:buddies&quot;. A side effect is that the group name changes to &quot;pat:friends&quot;.</p>

<pre>   % pts chown -name terry:friends -owner pat:buddies
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must belong to the system:administrators group or currently own the group.</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_rename</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
