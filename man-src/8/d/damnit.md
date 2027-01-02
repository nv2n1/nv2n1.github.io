---
title: "damnit(8)"
name: "damnit"
section: "8"
letter: "d"
url: "/docs/linux/man/8-damnit/"
description: "damnit – DAtabase MaNagement InTerface"
---

<p>damnit – DAtabase MaNagement InTerface</p>
 <h2>SYNOPSIS</h2>
<pre><code>damnit [-h] [-d &lt;file&gt; &lt;value&gt;] [-a &lt;file&gt; &lt;value&gt;] [-f &lt;string&gt;] [-l &lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>damnit</b> is the database management tool for <b>gnarwl(8)</b> . It allows systemadministrators to list and/or manipulate <b>gnarwl's</b> database files. It is not intented to be employed by the average user, who should use LDAP as the only interface to <b>gnarwl(8)</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage information  </dd> 
<dt>-f &lt;string&gt;</dt> 
<dd>Select output format for database listing (only meaningful with -l). &lt;string&gt; is the template for what the output should look like. The following macros are recognized: %entry, %time, %tstamp, \en and \et. Translating to the entry itself, the entrytime (in human readable form), the entrytime (as timestamp), a newline character, and a tab character. The default format is: &quot;%time -&gt; %entry\en&quot;. Don't forget the trailing newline.  </dd> 
<dt>-d &lt;file&gt; [&lt;value&gt;]</dt> 
<dd>Delete &lt;value&gt; from &lt;file&gt;. If &lt;value&gt; is omited, damnit will read &lt;value&gt; from stdin (one per line), until either EOF or an empty line is detected.  </dd> 
<dt>-a &lt;file&gt; [&lt;value&gt;]</dt> 
<dd>Add &lt;value&gt; to &lt;file&gt;. If &lt;value&gt; is already stored in &lt;file&gt;, damnit will only update the timestamp. If &lt;value&gt; is omited, damnit will read &lt;value&gt; from stdin (one per line), until either EOF or an empty line is detected.  </dd> 
<dt>-l &lt;file&gt;</dt> 
<dd>List database file specified by &lt;file&gt;.  </dd>
</dl> <h2>DATABASE FILES</h2>
<p><b>gnarwl</b> uses hashfiles for storing information on disk. Meaning, all datasets consist of key and value pairs. The key is always a NULL terminated character string, while the value contains the timestamp, when the key was entered (last time) into the file. This timestamp is of type time_t (as returned by <a href="/docs/linux/man/2-time/">time</a>(2)) and therefore, <b>gnarwl's</b> database files are not copyable between different system architectures.</p>
 <h2>AUTHOR</h2>
<p>Patrick Ahlbrecht &lt;p.ahlbrecht@billiton.de&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>gnarwl(8)</b></p>
 <h2>FILES</h2>
<p><i>/var/lib/gnarwl/block/*</i></p>
<p>Every file in this directory represents an emailaddress, <b>gnarwl</b> (already) received a mail for. Every time, gnarwl sends out an autorreply for an address, the recipient of that mail is locked into the according file. <b>gnarwl</b> will not send any further autoreplies for this sender/receiver combo, until the timeout specified in gnarwl.cfg expires.</p>
<p><i>/var/lib/gnarwl/blacklist.db</i></p>
<p>Emailaddresses listed as keys in this file are not subject to autoresponding (the addresses of root, postmaster, webmaster and the like should be put herin). Note: The complete mailaddress, as it would appear in an email, must be specified here, as <b>gnarwl</b> checks these &quot;as-is&quot;.</p>
<p><i>/var/lib/gnarwl/badheaders.db</i></p>
<p>Each entry in this file represent a line that may not occur in the header of a received email. That is, <b>gnarwl</b> won't reply to any mail, it is able to match a headerline with an entry in this file.</p>
