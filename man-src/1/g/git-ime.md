---
title: "git-ime(1)"
name: "git-ime"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ime/"
description: "git-ime – An interactive git commit split helper tool"
---

<p>git-ime – An interactive git commit split helper tool</p> <h2>SYNOPSIS</h2>
<pre><code>git-ime [-a] [--auto] [-d] [--delete] [-n] [--notag] [-v] [--verbose] [-h] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This <b>git ime</b> is a simple shell wrapper script on <b>git</b> and <b>imediff</b> to split the latest commit from HEAD^ to HEAD on the current git repository into multiple commits.</p>
<p>If any staged changes or local uncommitted changes are found in the git repository, <b>git ime</b> immediately exits without changes to be on the safe side.</p>
<p>If the latest commit involves multiple files, <b>git ime</b> splits this big commit into multiple smaller commits involving a single file for each commit. When the first line of the commit message is &quot;-&quot;, each split commit message becomes just filename only.</p>
<p>If the latest commit involves only a single file, the commit is split into multiple smaller commits involving a set of meaningful partial changes selected by <b>imediff</b> interactively. The log of <b>imediff</b> is stored in the .git/imediff.log file</p>
<p>This <b>git-ime</b> is not only useful at the checked out branch head but also at &quot;edit&quot; prompt during the interactive execution of <b>git rebase -i </b><b></b><i>treeish</i>. Execute <b>git-ime</b> after committing the pending commit.</p>
<p>To preserve good accessibility to the original state, this <b>git-ime</b> tags the original commit with &quot;git-ime-aYYYYMMDD-HHMMSS&quot; if it hasn't been tagged. Also this <b>git-ime</b> tags its final commit with &quot;git-ime-zYYYYMMDD-HHMMSS&quot; for the convenience of subsequent operations such as <b>git-rebase</b>. This is not applicable during <b>git-rebase</b> .</p>
<p>Please note this <b>git-ime</b> creates or overwrites <i>file</i>.tmp_a and <i>file</i>.tmp_b files. So they should not exist before execution of this command.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--auto</b></p>
<p>When operating on a single file change commit, the <b>git ime</b> command executes <b>imediff</b> with <b>--macro &quot;Abw&quot;</b> to select a series of minimum partial changes automatically and repeatedly to create a series of commits, instead.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>The <b>git ime</b> command is executed with verbose console outputs.</p>
<p><b>-d</b>, <b>--delete</b></p>
<p>Delete all existing automatic tags (git-ime-*).</p>
<p><b>-n</b>, <b>--notag</b></p>
<p>Disable automatic tagging feature. Since the use of this option is desirable if this <b>git ime</b> command is used during the <b>git rebase</b> operation. In such case, this is automatically turned on as the default behavior.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>The <b>git ime</b> outputs help message.</p> <h2>SEE ALSO</h2>
<p>imediff(1), <a href="/docs/linux/man/1-git/">git</a>(1), and <a href="/docs/linux/man/1-git-rebase/">git-rebase</a>(1).</p> <h2>COPYRIGHT</h2>
<p>This manual page as well as the program itself was written by Osamu Aoki (&lt;osamu@debian.org&gt;). This document has been placed into the Public Domain.</p> <h2>AUTHOR</h2>
<p><b>Osamu Aoki</b></p>
<p>Original author of this script.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2025 Osamu Aoki &lt;osamu@debian.org&gt;</p>
