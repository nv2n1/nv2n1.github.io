---
title: "ostree-admin-cleanup(1)"
name: "ostree-admin-cleanup"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-cleanup/"
description: "ostree-admin-cleanup – Delete untagged deployments and repository objects"
---

<p>ostree-admin-cleanup – Delete untagged deployments and repository objects</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin cleanup</code></pre><h2>DESCRIPTION</h2>
<p>OSTree sysroot cleans up other bootversions and old deployments. If/when a pull or deployment is interrupted, a partially written state may remain on disk. This command cleans up any such partial states.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin cleanup</b></p>
