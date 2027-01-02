---
title: "pts_createuser(1)"
name: "pts_createuser"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_createuser/"
description: "pts_createuser – Creates a user or machine entry in the Protection Database"
---

<p>pts_createuser – Creates a user or machine entry in the Protection Database</p> <h2>SYNOPSIS</h2>
<p>pts createuser -name &lt;user name&gt;+ [-id &lt;user id&gt;+] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts createu -na &lt;user name&gt;+ [-i &lt;user id&gt;+] [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><p>pts cu -na &lt;user name&gt;+ [-i &lt;user id&gt;+] [-c &lt;cell name&gt;] [-no] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts createuser</b> command creates an entry in the Protection Database for each user or machine specified by the <b>-name</b> argument. A user entry name becomes the user's AFS username (the one to provide when authenticating with the AFS Authentication Server). A machine entry's name is the machine's IP address or a wildcard notation that represents a range of consecutive IP addresses (a group of machines on the same network). It is not possible to authenticate as a machine, but a group to which a machine entry belongs can appear on a directory's access control list (ACL), thereby granting the indicated permissions to any user logged on to the machine.</p>
<p>AFS user IDs (AFS UIDs) are positive integers and by default the Protection Server assigns an AFS UID that is one greater than the current value of the &quot;max user id&quot; counter in the Protection Database, incrementing the counter by one for each user. To assign a specific AFS UID, use the <b>-id</b> argument. If any of the specified AFS UIDs is greater than the current value of the &quot;max user id&quot; counter, the counter is reset to that value. It is acceptable to specify an AFS UID smaller than the current value of the counter, but the creation operation fails if an existing user or machine entry already has it. To display or set the value of the &quot;max user id&quot; counter, use the <b>pts listmax</b> or <b>pts setmax</b> command, respectively.</p>
<p>The issuer of the <b>pts createuser</b> command is recorded as the entry's creator and the group system:administrators as its owner.</p> <h2>CAUTIONS</h2>
<p>The Protection Server reserves several AFS UIDs, including 0 (zero) and 32766 (anonymous) for internal use, and returns an error if the <b>-id</b> argument has a reserved value.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>user name</i>&gt;+</dt> 
<dd>Specifies either a username for a user entry, or an IP address (complete or wildcarded) for a machine entry:</dd>
</dl> <ul> <li>A username can include up to 63 numbers and lowercase letters, but it is best to make it shorter than eight characters, because many application programs cannot handle longer names. Also, it is best not to include shell metacharacters or other punctuation marks. In particular, the colon (&quot;:&quot;) and at-sign (&quot;@&quot;) characters are not acceptable. The period is generally used only in special administrative names, to separate the username and an <i>instance</i>, as in the example &quot;pat.admin&quot;.</li> <li>A machine identifier is its IP address in dotted decimal notation (for example, 192.12.108.240), or a wildcard notation that represents a set of IP addresses (a group of machines on the same network). The following are acceptable wildcard formats. The letters &quot;W&quot;, &quot;X&quot;, &quot;Y&quot; and &quot;Z&quot; each represent an actual number from the range 1 through 255.</li>
</ul> <ul> <li>W.X.Y.Z represents a single machine, for example 192.12.108.240.</li> <li>W.X.Y.0 matches all machines whose IP addresses start with the first three numbers. For example, 192.12.108.0 matches both 192.12.108.119 and 192.12.108.120, but does not match 192.12.105.144.</li> <li>W.X.0.0 matches all machines whose IP addresses start with the first two numbers. For example, the address 192.12.0.0 matches both 192.12.106.23 and 192.12.108.120, but does not match 192.5.30.95.</li> <li>W.0.0.0 matches all machines whose IP addresses start with the first number in the specified address. For example, the address 192.0.0.0 matches both 192.5.30.95 and 192.12.108.120, but does not match 138.255.63.52.</li>
</ul> <p>Do not define a machine entry with the name 0.0.0.0 to match every machine. The system:anyuser group is equivalent.</p> 
<dl> 
<dt><b>-id</b> &lt;<i>user id</i>&gt;+</dt> 
<dd>Specifies an AFS UID for each user or machine entry, rather than allowing the Protection Server to assign it. Provide a positive integer. <p>If this argument is used and the <b>-name</b> argument names multiple new entries, it is best to provide an equivalent number of AFS UIDs. The first UID is assigned to the first entry, the second to the second entry, and so on. If there are fewer UIDs than entries, the Protection Server assigns UIDs to the unmatched entries based on the &quot;max user id&quot; counter. If there are more UIDs than entries, the excess UIDs are ignored. If any of the UIDs is greater than the current value of the &quot;max user id&quot; counter, the counter is reset to that value.</p> </dd> 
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
<p>The command generates the following string to confirm creation of each user:</p>

<pre>   User &lt;name&gt; has id &lt;id&gt;
</pre> <h2>EXAMPLES</h2>
<p>The following example creates a Protection Database entry for the user &quot;johnson&quot;.</p>

<pre>   % pts createuser -name johnson
</pre>
<p>The following example creates three wildcarded machine entries in the Example Corporation cell. The three entries encompass all of the machines on the company's networks without including machines on other networks:</p>

<pre>   % pts createuser -name 138.255.0.0 192.12.105.0 192.12.106.0
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must belong to the system:administrators group.</p> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_listmax</b>(1), <b>pts_setmax</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
