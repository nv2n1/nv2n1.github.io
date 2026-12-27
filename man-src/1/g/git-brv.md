---
title: "git-brv(1)"
name: "git-brv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-brv/"
description: "git-brv – List branches sorted by their last commit date"
---

<p><b>git-brv</b> - List branches sorted by their last commit date</p>  <h2>DESCRIPTION</h2>
<p>Pretty listing of branches sorted by the date of their last commit.</p> <h2>OPTIONS</h2>
<p>Reverses the output to put the most recent branch at the bottom of the list. This is useful when there are large amount of branches as the most recent branch is shown just above the next prompt. This can be configured as the default by setting <b>git-extras.brv.reverse</b> to true in your git options.</p> <h2>EXAMPLES</h2>
<p>Simply run <b>git brv</b></p>
<dl> 
 
<dd> <pre>$ git brv
2020-01-14 adds-git-brv fork/adds-git-brv 1ca0d76 Fixes #700: Adds git-brv
2020-01-08 master       origin/master     265b03e Merge pull request #816 from spacewander/git-sed-pathspec</pre> </dd> 
 

</dl>
<p>To display the rows in reverse order: <b>git brv --reverse</b></p>
<dl> 
 
<dd> <pre>$ git brv --reverse
2020-01-08 master       origin/master     265b03e Merge pull request #816 from spacewander/git-sed-pathspec
2020-01-14 adds-git-brv fork/adds-git-brv 1ca0d76 Fixes #700: Adds git-brv</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Øsse &lt;<i>https://github.com/Osse</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
