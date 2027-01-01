---
title: "git-annex-transferkey(1)"
name: "git-annex-transferkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-transferkey/"
description: "git-annex-transferkey – transfers a key from or to a remote"
---

<p>git-annex-transferkey – transfers a key from or to a remote</p> <h2>SYNOPSIS</h2>
<pre><code>git annex transferkey key [--from=remote|--to=remote]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command is used to request a single key be transferred.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from=remote</b></dt> 
 
 
<dd>Download the content of the key from the remote.</dd> 
<dt><b>--to=remote</b></dt> 
<dd>Upload the content of the key to the remote.</dd> 
<dt><b>--file=name</b></dt> 
<dd>Provides a hint about the name of the file associated with the key. (This name is only used in progress displays.)</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
