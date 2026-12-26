---

title: "git-pr(1)"
name: "git-pr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pr/"
description: "git-pr – Checks out a pull request locally"
---

<p><b>git-pr</b> - Checks out a pull request locally</p> <h2>SYNOPSIS</h2>
<pre><code>git-pr [-m|--merge] &lt;number&gt; [&lt;remote&gt;]
git-pr [-m|--merge] &lt;[remote]:number&gt;...
git-pr [-m|--merge] &lt;url&gt;...
git-pr clean</code></pre><h2>DESCRIPTION</h2>
<p>Creates a local branch based on a GitHub pull request number or URL, and switch to that branch afterwards.</p> <h2>OPTIONS</h2>
<p>&lt;remote&gt;</p>
<p>The name of the remote to fetch from. Defaults to <b>origin</b>.</p>
<p>&lt;url&gt;</p>
<p>GitHub pull request URL in the format <b>https://github.com/tj/git-extras/pull/453</b>.</p>

<p>Checkout a merge commit against the branch the pull request is targeting. Because this feature uses a private API with which GitHub checks the pull request's mergeability, it only works with the opened pull request. If the merge commit is not up-to-date, please visit the pull request web page to trigger the rebuild.</p> <h2>EXAMPLES</h2>
<p>This checks out the pull request <b>226</b> from <b>origin</b>:</p>
<dl> 
 
<dd> <pre>$ git pr 226
remote: Counting objects: 12, done.
remote: Compressing objects: 100% (9/9), done.
remote: Total 12 (delta 3), reused 9 (delta 3)
Unpacking objects: 100% (12/12), done.
From https://github.com/tj/git-extras
 * [new ref]         refs/pull/226/head -&gt; pr/226
Switched to branch 'pr/226'</pre> </dd> 
 

</dl>
<p>This pulls from a different remote:</p>
<dl> 
 
<dd> <pre>$ git pr 226 upstream</pre> </dd> 
 

</dl>
<p>This does the same thing as the command above:</p>
<dl> 
 
<dd> <pre>$ git pr upstream:226</pre> </dd> 
 

</dl>
<p>You can also checkout a pull request based on a GitHub URL:</p>
<dl> 
 
<dd> <pre>$ git pr https://github.com/tj/git-extras/pull/453
From https://github.com/tj/git-extras
 * [new ref]         refs/pull/453/head -&gt; pr/453
Switched to branch 'pr/453'</pre> </dd> 
 

</dl>
<p>You could even pull multiple pull requests via the GitHub URL or the ID <b>with remote specified</b>:</p>
<dl> 
 
<dd> <pre>$ git pr upstream:226 upstream:443
$ git pr upstream:443 https://github.com/tj/git-extras/pull/453</pre> </dd> 
 

</dl>
<p>Note that <b>git pr PR-A PR-B</b> is equal to:</p>
<dl> 
 
<dd> <pre>$ git pr PR-A
$ git pr PR-B</pre> </dd> 
 

</dl>
<p>Therefore, if one of the pull request is failed to pull, this command will still go ahead and pull the others. The final exit code will be decided by the result of the final pulling.</p>
<p>With <b>--merge</b> option, you could check out a merge commit:</p>
<dl> 
 
<dd> <pre>$ git pr origin:755 --merge
remote: Enumerating objects: 3, done.
remote: Counting objects: 100% (3/3), done.
remote: Compressing objects: 100% (3/3), done.
remote: Total 3 (delta 0), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (3/3), done.
From github.com:tj/git-extras
bf7dd69..de6e51c  refs/pull/755/merge -&gt; pr/755
Switched to branch 'pr/775'
$ git log pr/775 --oneline
de6e51c (pr/755) Merge bf7dd6...</pre> </dd> 
 

</dl>
<p>To clean up old branches:</p>
<dl> 
 
<dd> <pre>$ git pr clean
Deleted branch pr/226 (was b96a8c2).
Deleted branch pr/220 (was d34dc0f).
Deleted branch pr/775 (was de6e51c).</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Originally from https://gist.github.com/gnarf/5406589</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
