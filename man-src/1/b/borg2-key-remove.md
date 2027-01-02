---
title: "borg2-key-remove(1)"
name: "borg2-key-remove"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-key-remove/"
description: "borg-key-remove – Remove a borg key from the repository."
---

<p>borg-key-remove - Remove a borg key from the repository.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key remove [options]</code></pre><h2>DESCRIPTION</h2>
<p>Remove a borg key from the repository.</p>
<p>The borg key to remove is selected by exactly one of: <b>--label</b> (its label), <b>--key</b> (its key id or a unique prefix, see <b>borg key list</b>), or <b>--passphrase</b> (remove the borg key that was used to unlock the repository now).</p>
<p>The <b>admin</b> borg key is protected and cannot be removed, and the last remaining borg key of a repository cannot be removed either.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--label</b><i> LABEL</i></dt> 
<dd>remove the borg key with this label</dd> 
<dt><b>--key</b><i> ID</i></dt> 
<dd>remove the borg key with this id (or unique id prefix)</dd> 
<dt><b>--passphrase</b></dt> 
<dd>remove the borg key that was used to unlock the repository</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
