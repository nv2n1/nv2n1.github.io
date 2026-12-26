---

title: "git-mktag(1)"
name: "git-mktag"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-mktag/"
description: "git-mktag – Creates a tag object with extra validation"
---

<p>git-mktag – Creates a tag object with extra validation</p> <h2>SYNOPSIS</h2>
<pre><code>git mktag</code></pre><h2>DESCRIPTION</h2>
<p>Reads a tag’s contents on standard input and creates a tag object. The output is the new tag’s &lt;object&gt; identifier.</p>
<p>This command is mostly equivalent to <b><a href="/docs/linux/man/1-git-hash-object/">git-hash-object</a></b>(1) invoked with <b>-t</b> <b>tag</b> <b>-w</b> <b>--stdin</b>. I.e. both of these will create and write a tag found in <b>my-tag</b>:</p>
 <pre>git mktag &lt;my-tag
git hash-object -t tag -w --stdin &lt;my-tag</pre> <p>The difference is that mktag will die before writing the tag if the tag doesn’t pass a <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1) check.</p>
<p>The &quot;fsck&quot; check done by mktag is stricter than what <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1) would run by default in that all <b>fsck.</b><i>&lt;msg-id&gt;</i> messages are promoted from warnings to errors (so e.g. a missing &quot;tagger&quot; line is an error).</p>
<p>Extra headers in the object are also an error under mktag, but ignored by <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1). This extra check can be turned off by setting the appropriate <b>fsck.</b><i>&lt;msg-id&gt;</i> variable:</p>
 <pre>git -c fsck.extraHeaderEntry=ignore mktag &lt;my-tag-with-headers</pre> <h2>OPTIONS</h2>
<p>--strict</p>
<p>By default mktag turns on the equivalent of <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1) <b>--strict</b> mode. Use <b>--no-strict</b> to disable it.</p> <h2>TAG FORMAT</h2>
<p>A tag signature file, to be fed to this command’s standard input, has a very simple fixed format: four lines of</p>
 <pre>object &lt;hash&gt;
type &lt;typename&gt;
tag &lt;tagname&gt;
tagger &lt;tagger&gt;</pre> <p>followed by some <i>optional</i> free-form message (some tags created by older Git may not have a <b>tagger</b> line). The message, when it exists, is separated by a blank line from the header. The message part may contain a signature that Git itself doesn’t care about, but that can be verified with gpg.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
