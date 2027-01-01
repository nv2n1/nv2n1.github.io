---
title: "git-annex-filter-process(1)"
name: "git-annex-filter-process"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-filter-process/"
description: "git-annex-filter-process – long running git filter process for git-annex"
---

<p>git-annex-filter-process – long running git filter process for git-annex</p> <h2>SYNOPSIS</h2>
<pre><code>git annex filter-process</code></pre><h2>DESCRIPTION</h2>
<p>When this is not enabled, each file that git wants to filter involves starting up a new <b>git-annex smudge</b> process. Starting many such processes for many files can be slow, and can make commands like <b>git checkout</b> and <b>git add</b> slow when they are operating on a lot of files. (A lot of locked annexed files do not make <b>git checkout</b> slow, but unlocked files and non-annexed files do slow it down.)</p>
<p>On the other hand when this is enabled, <b>git add</b> of a large file does an unnecessary extra read of the file, and pipes its contents into git-annex. So when this is enabled, it will be faster to use <b>git-annex add</b> to add large files to the annex, rather than <b>git add</b>. Other commands that add files, like <b>git commit -a</b>, are also impacted by this.</p>
<p>This is used by default in git-annex repositories v9 and above, while v8 repositories use <b>git-annex smudge</b> for backwards compatability with older versions of git-annex.</p>
<p>To enable this in a v8 repository, run:</p>
<p> <br/> git config filter.annex.process 'git-annex filter-process'</p>
<p>To disable it, you can just unset the config:</p>
<p> <br/> git config --unset filter.annex.process</p>
<p>There will be no visible difference in behavior between enabling this and not, besides changes in speed and memory use when using git.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1) git-annex-smudge(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
