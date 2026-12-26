---

title: "git-squash(1)"
name: "git-squash"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-squash/"
description: "git-squash – squash N last changes up to a ref'ed commit"
---

<p><b>git-squash</b> - squash N last changes up to a ref'ed commit</p>  <h2>DESCRIPTION</h2>
<p>Squash the N last changes in the current branch, where N is the range of commits from the given ref up to HEAD.</p> <h2>OPTIONS</h2>
<p>&lt;source-branch&gt;</p>
<p>Branch to squash on the current branch.</p>
<p><i>sha</i>..HEAD will be squashed.</p>
<p>&lt;--squash-msg&gt;</p>
<p>Commit the squash result with the concatenated squashed committed messages. This option can not be used together with &lt;commit-message&gt;.</p>
<p>&lt;commit-message&gt;</p>
<p>If commit-message is given, commit the squashed result, otherwise the squash remains just added to the index and is not committed.</p> <h2>EXAMPLES</h2>
<pre># squash changes and follow up with separate commit step
$ git squash my-other-branch
Updating a2740f5..533b19c
Fast-forward
Squash commit -- not updating HEAD
 my-changed-file | 1 +
 1 file changed, 1 insertion(+)
$ git commit -m &quot;New commit without a real merge&quot;
# squash and commit with given message
$ git squash HEAD~3 &quot;Commit message&quot;
# squash and commit and concatenate all messages
$ git squash --squash-msg @~3</pre> <h2>AUTHOR</h2>
<p>Written by Jesús Espino &lt;<i>jespinog@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
