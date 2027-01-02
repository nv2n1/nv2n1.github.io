---
title: "git-pw-patch(1)"
name: "git-pw-patch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-patch/"
description: "git-pw-patch – Interact with patches."
---

<p>git-pw-patch – Interact with patches.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw patch [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p>Interact with patches.</p>
<p> <br/> Patches are the central object in Patchwork structure. A patch <br/> contains both a diff and some metadata, such as the name, the <br/> description, the author, the version of the patch etc. Patchwork <br/> stores not only the patch itself but also various metadata <br/> associated with the email that the patch was parsed from, such as <br/> the message headers or the date the message itself was received.</p>
 <h2>COMMANDS</h2>
<p><b>apply</b> <br/> Apply patch. <br/> See <b>git-pw patch-apply(1)</b> for full documentation on the <b>apply</b> command.</p>
<p><b>show</b> <br/> Show information about patch. <br/> See <b>git-pw patch-show(1)</b> for full documentation on the <b>show</b> command.</p>
<p><b>download</b> <br/> Download patch in diff or mbox format. <br/> See <b>git-pw patch-download(1)</b> for full documentation on the <b>download</b> command.</p>
<p><b>update</b> <br/> Update one or more patches. <br/> See <b>git-pw patch-update(1)</b> for full documentation on the <b>update</b> command.</p>
<p><b>list</b> <br/> List patches. <br/> See <b>git-pw patch-list(1)</b> for full documentation on the <b>list</b> command.</p>
