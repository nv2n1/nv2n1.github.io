---
title: "blockdomains(5)"
name: "blockdomains"
section: "5"
letter: "b"
url: "/docs/linux/man/5-blockdomains/"
description: "blockdomains – block list file format"
---

<p>blockdomains – block list file format</p> <h2>SYNOPSIS</h2>
<p>/etc/blockdomains/acl/blocklist.acl</p><p>ln -s ../acl/blocklist.acl /etc/blockdomains/blocked/</p><h2>DESCRIPTION</h2>
<p><b>blockdomains</b> uses one or more block list files which contain declaratios of the domains to block, one domain per line that starts with any number of whitespace characters followed by a period (&quot;.&quot;) before the domain to block. The blocking applies to the domain and all its sub domains.</p>
 <p>Anything not starting with a period (&quot;.&quot;) is a comment and leading whitespace is ignored. Block list domains start with optional whitespace and a period, followed by the domain name to block, optionally followed by a whitespace and a comment. Like the following:</p> <p><b>Example of block list</b></p>
 <pre>  .bad.domain.com -- domain name up to whitespace is blocked
Blank lines are fine too; they treated as comments. The block list
domains don't need to be column aligned. So, here is another:
.another.domain.to.block
End of block list example.</pre> <h2>SEE ALSO</h2>
<p>blockdomains(8)</p> <h2>AUTHOR</h2>
<p>Ralph Ronnquist <i></i> &lt;rrq@rrq.au&gt;</p>
