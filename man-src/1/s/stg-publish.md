---

title: "stg-publish(1)"
name: "stg-publish"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-publish/"
description: "stg-publish – Push the stack changes to a merge-friendly branch"
---

<p> stg-publish &#8211; Push the stack changes to a merge-friendly branch </p>
<h2>SYNOPSIS</h2>
<pre><code>
stg publish[options][--][branch]
</code></pre>
<h2>DESCRIPTION</h2>
<p> This command commits a set of changes on a separate (called public) branch based on the modifications of the given or current stack. The history of the public branch is not re-written, making it merge-friendly and feasible for publishing. The heads of the stack and public branch may be different but the corresponding tree objects are always the same. </p>
<p> If the trees of the stack and public branch are different (otherwise the command has no effect), StGit first checks for a rebase of the stack since the last publishing. If a rebase is detected, StGit creates a commit on the public branch corresponding to a merge between the new stack base and the latest public head. </p>
<p> If no rebasing was detected, StGit checks for new patches that may have been created on top of the stack since the last publishing. If new patches are found and are not empty, they are checked into the public branch keeping the same commit information (e.g. log message, author, committer, date). </p>
<p> If the above tests fail (e.g. patches modified or removed), StGit creates a new commit on the public branch having the same tree as the stack but the public head as its parent. The editor will be invoked if no &quot;&#8211;message&quot; option is given. </p>
<p> It is recommended that stack modifications falling in different categories as described above are separated by a publish command in order to keep the public branch history cleaner (otherwise StGit would generate a big commit including several stack modifications). </p>
<p> The <i>--unpublished</i> option can be used to check if there are applied patches that have not been published to the public branch. This is done by trying to revert the patches in the public tree (similar to the <i>push --merged</i> detection). The <i>--last</i> option tries to find the last published patch by checking the SHA1 of the patch tree agains the public tree. This may fail if the stack was rebased since the last publish command. </p>
<p> The public branch name can be set via the branch.&lt;branch&gt;.public configuration variable (defaulting to &quot;&lt;branch&gt;.public&quot;).</p>
<h2>OPTIONS</h2>
<p> -b BRANCH, --branch BRANCH</p>
<dl>
<dd> Use BRANCH instead of the default branch.</dd></dl>
<p> -l, --last</p>
<dl>
<dd> Show the last published patch.</dd></dl>
<p> -u, --unpublished</p>
<dl>
<dd> Show applied patches that have not been published.</dd></dl>
<p> --author &quot;NAME &lt;EMAIL&gt;&quot;</p>
<dl>
<dd> Set the author details.</dd></dl>
<p> --authname NAME</p>
<dl>
<dd> Set the author name.</dd></dl>
<p> --authemail EMAIL</p>
<dl>
<dd> Set the author email.</dd></dl>
<p> --authdate DATE</p>
<dl>
<dd> Set the author date.</dd></dl>
<p> -m MESSAGE, --message MESSAGE</p>
<dl>
<dd> Use MESSAGE instead of invoking the editor.</dd></dl>
<p> -f FILE, --file FILE</p>
<dl>
<dd> Use the contents of FILE instead of invoking the editor. (If FILE is &quot;-&quot;, write to stdout.)</dd></dl>
<p> --sign</p>
<dl>
<dd> Add a &quot;Signed-off-by:&quot; to the end of the patch.</dd></dl>
<p> --ack</p>
<dl>
<dd> Add an &quot;Acked-by:&quot; line to the end of the patch.</dd></dl>
<h2>STGIT</h2>
<p> Part of the StGit suite &#8211; see <code><a href="/docs/linux/man/1-stg/">stg</a></code>(1) </p>
