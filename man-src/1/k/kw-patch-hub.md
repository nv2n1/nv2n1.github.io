---
title: "kw-patch-hub(1)"
name: "kw-patch-hub"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-patch-hub/"
description: "kw-patch-hub – Terminal UI to interact with patches from lore.kernel.org -"
---

<p>kw-patch-hub - Terminal UI to interact with patches from lore.kernel.org -</p> <h2>SYNOPSIS</h2>
<pre><code>kw patch-hub</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kw patch-hub</i> feature provides a TUI (<i>Terminal User Interface</i>) that streamlines the interaction of Linux developers with patches archived on lore.kernel.org. The feature can be used to just consult patchsets from a target list, but, as it integrates with other kw features, it simplifies the process of reviewing patchset, like:</p> <ul> <li>Applying a patchset to a git tree</li> <li>Building the patchset version of the Linux kernel</li> <li>Deploying the patchset version of the Linux kernel</li> <li>Replying with <i>Reviewed-by/Tested-by</i> tags</li>
</ul><p><i>kw patch-hub</i> is an integrated interface to automate and simplify these actions.</p>
<p><b>Note:</b></p> <p><i>patch-hub</i> is a standalone sub-project &lt;https://github.com/kworkflow/patch-hub&gt; from the kw organization and it is under heavy development. We welcome contributions!</p><h2>EXAMPLES</h2>
<p>To launch <i>kw patch-hub</i> simply run:</p> 
<pre>kw patch-hub
</pre>
