---

title: "git-cherry(1)"
name: "git-cherry"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-cherry/"
description: "git-cherry – Find commits yet to be applied to upstream"
---

<p>git-cherry – Find commits yet to be applied to upstream</p> <h2>SYNOPSIS</h2>
<pre><code>git cherry [-v] [&lt;upstream&gt; [&lt;head&gt; [&lt;limit&gt;]]]</code></pre><h2>DESCRIPTION</h2>
<p>Determine whether there are commits in <i>&lt;head&gt;</i><b>..</b><i>&lt;upstream&gt;</i> that are equivalent to those in the range <i>&lt;limit&gt;</i><b>..</b><i>&lt;head&gt;</i>.</p>
<p>The equivalence test is based on the diff, after removing whitespace and line numbers. git-cherry therefore detects when commits have been &quot;copied&quot; by means of <b><a href="/docs/linux/man/1-git-cherry-pick/">git-cherry-pick</a></b>(1), <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) or <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1).</p>
<p>Outputs the SHA1 of every commit in <i>&lt;limit&gt;</i><b>..</b><i>&lt;head&gt;</i>, prefixed with <b>-</b> for commits that have an equivalent in &lt;upstream&gt;, and <b>+</b> for commits that do not.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Show the commit subjects next to the SHA1s.</p>
<p>&lt;upstream&gt;</p>
<p>Upstream branch to search for equivalent commits. Defaults to the upstream branch of HEAD.</p>
<p>&lt;head&gt;</p>
<p>Working branch; defaults to HEAD.</p>
<p>&lt;limit&gt;</p>
<p>Do not report commits up to (and including) limit.</p> <h2>EXAMPLES</h2> <h3>Patch workflows</h3>
<p>git-cherry is frequently used in patch-based workflows (see <b><a href="/docs/linux/man/7-gitworkflows/">gitworkflows</a></b>(7)) to determine if a series of patches has been applied by the upstream maintainer. In such a workflow you might create and send a topic branch like this:</p>
 <pre>$ git checkout -b topic origin/master
# work and create some commits
$ git format-patch origin/master
$ git send-email ... 00*</pre> 
<p>Later, you can see whether your changes have been applied by saying (still on <b>topic</b>):</p>
 <pre>$ git fetch  # update your notion of origin/master
$ git cherry -v</pre>  <h3>Concrete example</h3>
<p>In a situation where topic consisted of three commits, and the maintainer applied two of them, the situation might look like:</p>
 <pre>$ git log --graph --oneline --decorate --boundary origin/master...topic
* 7654321 (origin/master) upstream tip commit
[... snip some other commits ...]
* cccc111 cherry-pick of C
* aaaa111 cherry-pick of A
[... snip a lot more that has happened ...]
| * cccc000 (topic) commit C
| * bbbb000 commit B
| * aaaa000 commit A
|/
o 1234567 branch point</pre> 
<p>In such cases, git-cherry shows a concise summary of what has yet to be applied:</p>
 <pre>$ git cherry origin/master topic
- cccc000... commit C
+ bbbb000... commit B
- aaaa000... commit A</pre> 
<p>Here, we see that the commits A and C (marked with <b>-</b>) can be dropped from your <b>topic</b> branch when you rebase it on top of <b>origin/master</b>, while the commit B (marked with <b>+</b>) still needs to be kept so that it will be sent to be applied to <b>origin/master</b>.</p> <h3>Using a limit</h3>
<p>The optional &lt;limit&gt; is useful in cases where your topic is based on other work that is not in upstream. Expanding on the previous example, this might look like:</p>
 <pre>$ git log --graph --oneline --decorate --boundary origin/master...topic
* 7654321 (origin/master) upstream tip commit
[... snip some other commits ...]
* cccc111 cherry-pick of C
* aaaa111 cherry-pick of A
[... snip a lot more that has happened ...]
| * cccc000 (topic) commit C
| * bbbb000 commit B
| * aaaa000 commit A
| * 0000fff (base) unpublished stuff F
[... snip ...]
| * 0000aaa unpublished stuff A
|/
o 1234567 merge-base between upstream and topic</pre> 
<p>By specifying <b>base</b> as the limit, you can avoid listing commits between <b>base</b> and <b>topic</b>:</p>
 <pre>$ git cherry origin/master topic base
- cccc000... commit C
+ bbbb000... commit B
- aaaa000... commit A</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-patch-id/">git-patch-id</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
