---
title: "getsubids(1)"
name: "getsubids"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getsubids/"
description: "getsubids – get the subordinate id ranges for a user"
---

<p>getsubids – get the subordinate id ranges for a user</p> <h2>SYNOPSIS</h2>
<pre><code>getsubids [options] USER</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getsubids</b> command lists the subordinate user ID ranges for a given user. The subordinate group IDs can be listed using the <b>-g</b> option.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>getsubids</b> command are:</p>
<p><b>-g</b></p>
<p>List the subordinate group ID ranges.</p>
<p><b>-h</b></p>
<p>Display help message and exit.</p> <h2>EXAMPLE</h2>
<p>For example, to obtain the subordinate UIDs of the testuser:</p>
 <pre>$ getsubids testuser
0: testuser 100000 65536</pre> <p>This command output provides (in order from left to right) the list index, username, UID range start, and number of UIDs in range.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-login-defs/">login.defs</a></b>(5), <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1), <b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1), <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5), <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8). <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8),</p>
