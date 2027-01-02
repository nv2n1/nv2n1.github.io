---
title: "rmtsysd(8)"
name: "rmtsysd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rmtsysd/"
description: "rmtsysd – Daemon to execute AFS-specific system calls for remote hosts"
---

<p>rmtsysd – Daemon to execute AFS-specific system calls for remote hosts</p> <h2>SYNOPSIS</h2>
<pre><code>rmtsysd</code></pre><h2>DESCRIPTION</h2>
<p><b>rmtsysd</b> is a daemon to execute AFS-specific system calls on behalf of NFS client machines. This daemon only needs to be started if the machine is an NFS/AFS translator server for users of NFS client machines who execute AFS commands.</p> <h2>CAUTIONS</h2>
<p>The protocol used by this daemon is not considered secure, so this should not be used in an environment where security is important.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 Steven Jenkins &lt;steven@endpoint.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Steven Jenkins for OpenAFS.</p>
