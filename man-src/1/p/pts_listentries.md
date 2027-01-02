---
title: "pts_listentries(1)"
name: "pts_listentries"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_listentries/"
description: "pts_listentries – Displays all users or groups in the Protection Database"
---

<p>pts_listentries – Displays all users or groups in the Protection Database</p> <h2>SYNOPSIS</h2>
<p>pts listentries [-users] [-groups] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts liste [-u] [-g] [-c &lt;cell name&gt;] [-n] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts listentries</b> command displays the name and AFS ID of all Protection Database entries of the indicated type. It also displays the AFS ID of each entry's owner and creator.</p>
<p>To display all user and machine entries, either include the <b>-users</b> flag or omit both it and the <b>-groups</b> flag. To display all group entries, include the <b>-groups</b> flag. To display all entries, provide both flags.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-users</b></dt> 
<dd>Displays user and machine entries.</dd> 
<dt><b>-groups</b></dt> 
<dd>Displays group entries.</dd> 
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
<p>The output includes a line for each entry, with information in four columns that have the following headers:</p>
<dl> 
<dt>Name</dt> 
<dd>The entry's name.</dd> 
<dt>ID</dt> 
<dd>The entry's AFS ID (AFS UID for a user or machine, negative AFS GID for a group).</dd> 
<dt>Owner</dt> 
<dd>The AFS ID of the user or group that owns the entry.</dd> 
<dt>Creator</dt> 
<dd>The AFS ID of the user who created the entry (the system:administrators group is listed as the creator of the entry for &quot;anonymous&quot; and the system groups, but it is not otherwise possible for a group to create groups).</dd>
</dl>
<p>In general, the entries appear in the order in which they were created.</p> <h2>EXAMPLES</h2>
<p>The following example displays both user and group entries.</p>

<pre>   % pts listentries -users -groups
   Name                          ID  Owner Creator
   system:administrators       -204   -204    -204
   system:anyuser              -101   -204    -204
   system:authuser             -102   -204    -204
   anonymous                  32766   -204    -204
   admin                          1   -204   32766
   pat                          100   -204       1
   smith                        101   -204       1
   pat:friends                 -206    100     100
   staff                       -207   -204       1
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must belong to the system:administrators group.</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_creategroup</b>(1), <b>pts_createuser</b>(1), <b>pts_examine</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
