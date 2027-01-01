---
title: "git-annex-dead(1)"
name: "git-annex-dead"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-dead/"
description: "git-annex-dead – hide a lost repository or key"
---

<p>git-annex-dead – hide a lost repository or key</p> <h2>SYNOPSIS</h2>
<pre><code>git annex dead [repository ...] [--key somekey ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command exists to deal with situations where data has been lost, and you know it has, and you want to stop being reminded of that fact.</p>
<p>When a repository is specified, indicates that the repository has been irretrievably lost, so it will not be listed in eg, <b>git annex whereis</b>. Repositories can be specified using their remote name, their description, or their UUID. (To undo, use <b>git-annex semitrust</b>.)</p>
<p>When a key is specified, indicates that the content of that key has been irretrievably lost. This makes the key be skipped when operating on all keys with eg <b>--all</b>. (To undo, add the key's content back to the repository, by using eg, <b>git-annex reinject</b>.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--key=somekey</b></dt> 
 
 
<dd>Use to specify a key that is dead.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-trust(1)</p>
<p>git-annex-semitrust(1)</p>
<p>git-annex-untrust(1)</p>
<p>git-annex-renameremote(1)</p>
<p>git-annex-expire(1)</p>
<p>git-annex-fsck(1)</p>
<p>git-annex-reinject(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
