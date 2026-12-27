---
title: "zgenhostid(8)"
name: "zgenhostid"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zgenhostid/"
description: "zgenhostid – generate host ID into /etc/hostid"
---

<p><code>zgenhostid</code> – generate host ID into /etc/hostid</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zgenhostid</code></td> <td>[<code>-f</code>] [<code>-o</code> <var>filename</var>] [<var>hostid</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Creates /etc/hostid file and stores the host ID in it. If <var>hostid</var> was provided, validate and store that value. Otherwise, randomly generate an ID.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display a summary of the command-line options.</dd> 
<dt><code>-f</code></dt> 
<dd>Allow output overwrite.</dd> 
<dt><code>-o</code> <var>filename</var></dt> 
<dd>Write to filename instead of the default /etc/hostid.</dd> 
<dt><var>hostid</var></dt> 
<dd>Specifies the value to be placed in /etc/hostid. It should be a number with a value between 1 and 2^32-1. If <b>0</b>, generate a random ID. This value <i>must</i> be unique among your systems. It <i>must</i> be an 8-digit-long hexadecimal number, optionally prefixed by &quot;0x&quot;.</dd>
</dl> <h2>FILES</h2>
<p>/etc/hostid</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Generate a random hostid and store it</dt> 
<dd> <p><code># <code>zgenhostid</code></code></p> </dd> 
<dt>Record the libc-generated hostid in /etc/hostid</dt> 
<dd> <p><code># <code>zgenhostid</code> &quot;$(<code>hostid</code>)&quot;</code></p> </dd> 
<dt>Record a custom hostid (<var>0xdeadbeef</var>) in /etc/hostid</dt> 
<dd> <p><code># <code>zgenhostid</code> <var>deadbeef</var></code></p> </dd> 
<dt>Record a custom hostid (<var>0x01234567</var>) in /tmp/hostid and overwrite the file if it exists</dt> 
<dd> <p><code># <code>zgenhostid</code> <code>-f</code> <code>-o</code> <var>/tmp/hostid 0x01234567</var></code></p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-genhostid/">genhostid</a>(1), <a href="/docs/linux/man/1-hostid/">hostid</a>(1), <a href="/docs/linux/man/3-sethostid/">sethostid</a>(3), spl(4)</p> <h2>HISTORY</h2>
<p><code>zgenhostid</code> emulates the <a href="/docs/linux/man/1-genhostid/">genhostid</a>(1) utility and is provided for use on systems which do not include the utility or do not provide the <a href="/docs/linux/man/3-sethostid/">sethostid</a>(3) function.</p>
