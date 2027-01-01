---
title: "git-annex-renameremote(1)"
name: "git-annex-renameremote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-renameremote/"
description: "git-annex-renameremote – changes name of a special remote"
---

<p>git-annex-renameremote – changes name of a special remote</p> <h2>SYNOPSIS</h2>
<pre><code>git annex renameremote name|uuid|desc newname</code></pre><h2>DESCRIPTION</h2>
<p>Changes the name that is used to enable a special remote.</p>
<p>Normally the current name is used to identify the special remote to rename, but its uuid or description can also be used.</p>
<p>This is especially useful when an old special remote used a name, and now you want to use that name for a new special remote. <b>git annex initremote</b> won't let you create a remote with a conflicting name, so rename the old remote first.</p>
<p> <br/> git annex renameremote phone lost-phone <br/> git annex initremote phone ...</p>
<p>This only updates the name that git-annex has stored for use by <b>git annex enableremote</b>. It does not update the git config stanza for the special remote to use the new name, but of course you can edit the git config if you want to rename it there.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-initremote(1)</p>
<p>git-annex-enableremote(1)</p>
<p>git-annex-configremote(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
