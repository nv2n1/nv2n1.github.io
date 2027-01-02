---
title: "pts_listmax(1)"
name: "pts_listmax"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_listmax/"
description: "pts_listmax – Displays the max user id and max group id counters"
---

<p>pts_listmax – Displays the max user id and max group id counters</p> <h2>SYNOPSIS</h2>
<p>pts listmax [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts listm [-c &lt;cell name&gt;] [-n] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts listmax</b> command displays the values of the &quot;max user id&quot; and &quot;max group id&quot; counters, which the Protection Server uses to track the AFS user IDs (AFS UIDs) it allocates to new users or machines, and the AFS group IDs (AFS GIDs) it allocates to new groups, respectively. When an administrator next issues the <b>pts createuser</b> command and does not include the <b>-id</b> argument, the new user or machine receives an AFS UID one greater than the &quot;max user id&quot; counter, and when a user issues the <b>pts creategroup</b> command and does not include the <b>-id</b> argument, the new group receives an AFS UID one less (more negative) than the &quot;max group id&quot; counter.</p>
<p>To reset one or both counters, members of the system:administrators group can issue the <b>pts setmax</b> command.</p> <h2>OPTIONS</h2>
<dl> 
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
<p>The command displays the counters in the following format:</p>

<pre>   Max user id is &lt;user_counter&gt; and max group id is &lt;group_counter&gt;.
</pre> <h2>EXAMPLES</h2>
<p>The following example displays the output of this command:</p>

<pre>   % pts listmax
   Max user name is 1271 and max group id is -382.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_setmax</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
