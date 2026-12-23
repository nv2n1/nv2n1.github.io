---

title: "gpgsplit(1)"
name: "gpgsplit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgsplit/"
description: "gpgsplit – Split an OpenPGP message into packets"
---

<p>gpgsplit – Split an OpenPGP message into packets</p>
 <h2>SYNOPSIS</h2>
<pre><code>gpgsplit [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gpgsplit</b> command.</p>
<p><b>gpgsplit</b> splits an OpenPGP message into packets.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>,<b>--verbose</b></dt> 
<dd>Verbose.</dd> 
<dt><b>-p</b>,<b>--prefix </b><i>STRING</i></dt> 
<dd>Prepend filenames with <i>STRING</i>.</dd> 
<dt><b>--uncompress</b></dt> 
<dd>Uncompress a packet.</dd> 
<dt><b>--secret-to-public</b></dt> 
<dd>Convert secret keys to public keys.</dd> 
<dt><b>--no-split</b></dt> 
<dd>Write to stdout and don't actually split.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2002 Free Software Foundation, Inc. Please report bugs to &lt;bug-gnupg@gnu.org&gt;.</p>
<p>This manpage was written by Francois Wendling &lt;frwendling@free.fr&gt;.</p>
