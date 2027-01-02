---
title: "pts_setmax(1)"
name: "pts_setmax"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_setmax/"
description: "pts_setmax – Sets the value of the max group id or max user id counter"
---

<p>pts_setmax – Sets the value of the max group id or max user id counter</p> <h2>SYNOPSIS</h2>
<p>pts setmax [-group &lt;group max&gt;] [-user &lt;user max&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts setm [-g group max&gt;] [-u &lt;user max&gt;] [-c &lt;cell name&gt;] [-n] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts setmax</b> command sets the value of one or both counters that track the IDs the Protection Server allocates to new users, machines, or groups: the &quot;max user id&quot; counter for the AFS user IDs (AFS UIDs) assigned to users and machines, and the &quot;max group id&quot; counter for the AFS group IDs (AFS GIDs) assigned to groups.</p>
<p>Use the <b>pts listmax</b> command to display the current value of both counters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-group</b> &lt;<i>group max</i>&gt;</dt> 
<dd>Sets the &quot;max group id&quot; counter. Precede the value with a hyphen to indicate that it is negative. When an administrator next uses the <b>pts</b> <b>creategroup</b> command to create a group entry and does not include that command's <b>-id</b> argument, the Protection Server assigns the group an AFS GID one less (more negative) than this value.</dd> 
<dt><b>-user</b> &lt;<i>user max</i>&gt;</dt> 
<dd>Sets the &quot;max user id&quot; counter. When an administrator next uses the <b>pts</b> <b>createuser</b> command to create a user or machine entry and does not include that command's <b>-id</b> argument, the Protection Server assigns the group an AFS UID one greater than this value.</dd> 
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
<p>The following command sets the &quot;max group id&quot; counter to -500 and the &quot;max user id&quot; counter to 1000.</p>

<pre>   % pts setmax -group -500 -user 1000
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must belong to the system:administrators group.</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_creategroup</b>(1), <b>pts_createuser</b>(1), <b>pts_listmax</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
