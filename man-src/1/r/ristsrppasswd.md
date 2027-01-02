---
title: "ristsrppasswd(1)"
name: "ristsrppasswd"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ristsrppasswd/"
description: "ristsrppasswd – generate passwords for authenticating RIST streams"
---

<p>ristsrppasswd – generate passwords for authenticating RIST streams</p> <h2>SYNOPSIS</h2>
<pre><code>ristsrppasswd [username] [password]</code></pre><h2>DESCRIPTION</h2>
<p>Reliable Internet Stream Transport (RIST) is a transport protocol designed for reliable transmission of video over lossy networks (including the Internet) with low latency and high quality.</p>
<p>ristsrppasswd generates an SHA256 password hash to be used for authenticating RIST streams.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>username</b></dt> 
<dd>The name of the authenticating user</dd> 
<dt><b>password</b></dt> 
<dd>The plaintext password for the authenticating user</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ristsender</b>(1), <b>ristreceiver</b>(1), <b>https://code.videolan.org/rist/librist/-/wikis/LibRIST%20Documentation</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Florian Ernst &lt;florian@debian.org&gt;, for the Debian project (and may be used by others).</p>
