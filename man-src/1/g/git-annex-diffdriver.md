---
title: "git-annex-diffdriver(1)"
name: "git-annex-diffdriver"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-diffdriver/"
description: "git-annex-diffdriver – git diff driver"
---

<p>git-annex-diffdriver – git diff driver</p> <h2>SYNOPSIS</h2>
<p>git annex diffdriver [--get,--text] [-- --diffopts --]</p><p>git annex diffdriver -- cmd --cmdopts --</p><h2>DESCRIPTION</h2>
<p>Normally, <b>git diff</b> when run on annexed files displays the changes that are staged in git, eg annex symlinks and pointers. This command allows <b>git diff</b> to diff the content of annexed files instead.</p>
<p>This command can be used either as a simple text differ, or as a shim that runs an external git diff driver.</p>
<p>If some of your annexed files are textual in form, and can be usefully diffed with <a href="/docs/linux/man/1-diff/">diff</a>(1), you can configure git to use this command to diff them, by configuring <b>.gitattributes</b> to contain eg <b>*.txt diff=annextextdiff</b> and setting <b>git config diff.annextextdiff.command &quot;git annex diffdriver --text&quot;</b>.</p>
<p>If your annexed files are not textual in form, you will need an external diff driver program that is able to diff the file format(s) you use. See git's documentation of <b>GIT_EXTERNAL_DIFF</b> and <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5)'s documentation of external diff drivers.</p>
<p>Normally, when using <b>git diff</b> with an external diff driver, it will not see the contents of annexed files, since git passes to it the git-annex symlinks or pointer files. This command works around the problem, by running the real external diff driver, and passing it the paths to the annexed content. Configure git to use &quot;git-annex diffdriver -- cmd params --&quot; as the external diff driver, where cmd is the external diff driver you want it to run, and params are any extra parameters to pass to it. Note the trailing &quot;--&quot;, which is required.</p>
<p>For example, to use the j-c-diff program as the external diff driver, set <b>GIT_EXTERNAL_DIFF=&quot;git-annex diffdriver -- j-c-diff --&quot;</b></p> <h2>OPTIONS</h2>
<p>To get the contents of annexed files from remotes when they are not already present, use the <b>--get</b> option. The file contents will remain in the repository for later use until dropped in the usual ways.</p>
<p>To diff text files with <a href="/docs/linux/man/1-diff/">diff</a>(1), use the <b>--text</b> option. To pass additional options to <a href="/docs/linux/man/1-diff/">diff</a>(1), use eg &quot;--text -- --color --&quot;</p>
<p>To use an external diff driver command, the options must start with &quot;--&quot; followed by the diff driver command, its options, and another &quot;--&quot;</p>
<p>Also the git-annex-common-options(1) can be used.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
