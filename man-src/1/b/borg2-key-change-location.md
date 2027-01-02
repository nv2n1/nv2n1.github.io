---
title: "borg2-key-change-location(1)"
name: "borg2-key-change-location"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-key-change-location/"
description: "borg-key-change-location – Changes the location of the borg key used to unlock this repository."
---

<p>borg-key-change-location - Changes the location of the borg key used to unlock this repository.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key change-location [options] KEY_LOCATION</code></pre><h2>DESCRIPTION</h2>
<p>Change the location of a Borg key. The key can be stored at different locations:</p> <ul> <li>keyfile: locally, usually in the home directory</li> <li>repokey: inside the repository</li>
</ul><p>Please note:</p>
<p>This command does NOT change the crypto algorithms, just the key location, thus you must ONLY give the key location (keyfile or repokey).</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>KEY_LOCATION</b></dt> 
<dd>select key location</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--keep</b></dt> 
<dd>keep the key also at the current location (default: remove it)</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
