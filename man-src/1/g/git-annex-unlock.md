---
title: "git-annex-unlock(1)"
name: "git-annex-unlock"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-unlock/"
description: "git-annex-unlock – unlock files for modification"
---

<p>git-annex-unlock – unlock files for modification</p> <h2>SYNOPSIS</h2>
<pre><code>git annex unlock [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Normally, the content of annexed files is protected from being changed. Unlocking an annexed file allows it to be modified. When no files are specified, all annexed files in the current directory are unlocked.</p>
<p>Unlocking a file changes how it is stored in the git repository (from a symlink to a pointer file), so this command will make a change that you can commit.</p>
<p>The content of an unlocked file is still stored in git-annex, not git, and when you commit modifications to the file, the modifications will also be stored in git-annex, with only the pointer file stored in git.</p>
<p>If you use <b>git add</b> to add a file to the annex, it will be added in unlocked form from the beginning. This allows workflows where a file starts out unlocked, is modified as necessary, and is locked once it reaches its final version.</p>
<p>Normally, unlocking a file requires a copy to be made of its content, so that its original content is preserved, while the copy can be modified. To use less space, annex.thin can be set to true; this makes a hard link to the content be made instead of a copy. (Only when supported by the file system.) While this can save considerable disk space, any modification made to a file will cause the old version of the file to be lost from the local repository. So, enable annex.thin with care.</p> <h2>EXAMPLES</h2><p> # git annex unlock disk-image <br/> # git commit -m &quot;unlocked to allow VM to make changes as it runs&quot;</p>
<p> <br/> # git annex unlock photo.jpg <br/> # gimp photo.jpg <br/> # git commit photo.jpg -m &quot;redeye removal&quot; <br/> # gimp photo.jpg <br/> # git commit photo.jpg -m &quot;fix oversaturation&quot; # git annex lock photo.jpg</p> <h2>OPTIONS</h2>
<dl> 
<dt>file matching options</dt> 
 
 
<dd>The git-annex-matching-options(1) can be used to specify files to unlock.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-edit(1)</p>
<p>git-annex-add(1)</p>
<p>git-annex-lock(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
