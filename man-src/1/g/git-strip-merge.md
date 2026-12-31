---

title: "git-strip-merge(1)"
name: "git-strip-merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-strip-merge/"
description: "git-strip-merge – A git-merge wrapper that deletes files on a \"foreign\" branch before merging"
---

<p>git-strip-merge – A git-merge wrapper that deletes files on a &quot;foreign&quot; branch before merging</p> <h2>SYNOPSIS</h2>
<pre><code>git-strip-merge [git-merge options] [-M &lt;commitmsg&gt;] &lt;branch&gt; FILE...</code></pre><h2>DESCRIPTION</h2>
<p>git-merge that deletes files on &quot;foreign&quot; &lt;branch&gt; before merging.</p>
<p>Useful for ignoring a folder in &lt;branch&gt; before merging it with current branch. Works by deleting FILE(S) in a detached commit based on &lt;branch&gt;, and then performing the merge of this new commit in the current branch. Note that &lt;branch&gt; is not changed by this procedure. Also note that &lt;branch&gt; may actually be any reference, like a tag, or a remote branch, or even a commit SHA.</p>
<p>For more information, see &lt;http://stackoverflow.com/questions/3111515&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>-v</b>,<b> --verbose</b></dt> 
<dd>do not use -q to suppress normal output of internal steps from git checkout, rm, commit. By default, only git merge output is shown. Errors, however, are never suppressed.</dd> 
<dt><b>-M </b>&lt;message&gt;,<b> --msgcommit</b>=&lt;message&gt;</dt> 
<dd>message for the removal commit in &lt;branch&gt;. Not to be confused with the message of the merge commit, which is set by -m. Default message is: &quot;remove files from '&lt;branch&gt;' before merge&quot;.</dd> 
<dt><b>-m </b>&lt;message&gt;,<b> --message</b>=&lt;message&gt;</dt> 
<dd>message for the merge commit. Since we are not merging &lt;branch&gt; directly, but rather a detached commit based on it, we forge a message similar to git's default for a branch merge. Otherwise git would use in message the full and ugly SHA1 of our commit. Default message is: &quot;Merge stripped branch '&lt;branch&gt;'&quot;.</dd>
</dl>
<p>For both commit messages, the token &quot;&lt;branch&gt;&quot; is replaced for the actual &lt;branch&gt; name.</p>
<p>Additional options are passed unchecked to git merge.</p>
<p>All options must precede &lt;branch&gt; and FILE(s), except -h and --help that may appear anywhere on the command line.</p> <h2>EXAMPLE</h2>
<pre>git-strip-merge design &quot;photoshop/*&quot;</pre> <h2>SEE ALSO</h2>
<p><b>https://github.com/MestreLion/git-tools</b></p> <h2>AUTHOR</h2>
<p>Rodrigo Silva (MestreLion) linux@rodrigosilva.com</p>
