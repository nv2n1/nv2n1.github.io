---
title: "newnet(1)"
name: "newnet"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newnet/"
description: "newnet – launch a command in a new PID and network namespace"
---

<p>newnet – launch a command in a new PID and network namespace</p> <h2>SYNOPSIS</h2>
<pre><code>newnet command</code></pre><h2>DESCRIPTION</h2>
<p><b>newnet</b> is a wrapper around <b>newpid -inu</b> for use in situations where only a simple executable without options can be used, e.g. in <b>sbuild</b>'s <b>$build_env_cmnd</b><b></b> setting.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>EXAMPLE</h2>
<pre> .sbuildrc:
 $build_env_cmnd = 'newnet';
 1;
</pre> <h2>SEE ALSO</h2>
<p><b>newpid</b>(1).</p> <h2>AUTHOR</h2>
<p>Christoph Berg &lt;myon@debian.org&gt;</p>
