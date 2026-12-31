---
title: "ap(8)"
name: "ap"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ap/"
description: "ap – nmh parser of RFC 822-style addresses"
---

<p>ap – nmh parser of RFC 822-style addresses</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/ap [-help] [-version] [-form formatfile] [-format string] [-width columns] addrs ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ap</b> is a program that parses addresses according to the ARPA Internet standard. It also understands many non-standard formats. It is useful for seeing how <b>nmh</b> will interpret an address.</p>
<p>The <b>ap</b> program treats each argument as one or more addresses, and prints those addresses out in the official RFC 822 format. Hence, it is usually best to enclose each argument in quotes for the shell.</p>
<p>To override the output format used by <b>ap</b>, the <b>-format</b> <i>string</i> or <b>-format</b> <i>file</i> switches are used. This permits individual fields of the address to be extracted with ease. The string is simply a format string, and the file is simply a format file. See <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for the details.</p>
<p>In addition to the standard escapes, <b>ap</b> also recognizes the following additional escape:</p>
 <pre><i>Escape	Returns	Description</i>
error	string	A diagnostic if the parse failed</pre> 
<p>Here is the default format string used by <b>ap</b>:</p>

<p>%&lt;{error}%{error}: %{text}%|%(putstr(proper{text}))%&gt;</p>
<p>which says that if an error was detected, print the error, a `:', and the address in error. Otherwise, output the RFC 822-proper format of the address.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd> 
<dt>/etc/nmh/mts.conf</dt> 
<dd>The mts configuration file.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fmttest/">fmttest</a></i>(1), <i><a href="/docs/linux/man/8-dp/">dp</a></i>(8)</p>
<p><i>Standard for the Format of ARPA Internet Text Messages</i> (RFC 822)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>-format</dt> 
<dd>As described above.</dd> 
<dt>-width</dt> 
<dd>The width of the terminal.</dd>
</dl> <h2>CONTEXT</h2>
<p>None</p>
