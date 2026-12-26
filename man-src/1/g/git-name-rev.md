---

title: "git-name-rev(1)"
name: "git-name-rev"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-name-rev/"
description: "git-name-rev – Find symbolic names for given revs"
---

<p>git-name-rev – Find symbolic names for given revs</p> <h2>SYNOPSIS</h2>
<pre><code>git name-rev [--tags] [--refs=&lt;pattern&gt;]
               ( --all | --annotate-stdin | &lt;commit-ish&gt;... )</code></pre><h2>DESCRIPTION</h2>
<p>Finds symbolic names suitable for human digestion for revisions given in any format parsable by <i>git rev-parse</i>.</p> <h2>OPTIONS</h2>
<p>--tags</p>
<p>Do not use branch names, but only tags to name the commits</p>
<p>--refs=&lt;pattern&gt;</p>
<p>Only use refs whose names match a given shell pattern. The pattern can be a branch name, a tag name, or a fully qualified ref name. If given multiple times, use refs whose names match any of the given shell patterns. Use <b>--no-refs</b> to clear any previous ref patterns given.</p>
<p>--exclude=&lt;pattern&gt;</p>
<p>Do not use any ref whose name matches a given shell pattern. The pattern can be one of branch name, tag name or fully qualified ref name. If given multiple times, a ref will be excluded when it matches any of the given patterns. When used together with --refs, a ref will be used as a match only when it matches at least one --refs pattern and does not match any --exclude patterns. Use <b>--no-exclude</b> to clear the list of exclude patterns.</p>
<p>--all</p>
<p>List all commits reachable from all refs</p>
<p>--annotate-stdin</p>
<p>Transform stdin by substituting all the 40-character SHA-1 hexes (say $hex) with &quot;$hex ($rev_name)&quot;. When used with --name-only, substitute with &quot;$rev_name&quot;, omitting $hex altogether. This option was called <b>--stdin</b> in older versions of Git.</p><p>For example:</p>
 <pre>$ cat sample.txt
An abbreviated revision 2ae0a9cb82 will not be substituted.
The full name after substitution is 2ae0a9cb8298185a94e5998086f380a355dd8907,
while its tree object is 70d105cc79e63b81cfdcb08a15297c23e60b07ad
$ git name-rev --annotate-stdin &lt;sample.txt
An abbreviated revision 2ae0a9cb82 will not be substituted.
The full name after substitution is 2ae0a9cb8298185a94e5998086f380a355dd8907 (master),
while its tree object is 70d105cc79e63b81cfdcb08a15297c23e60b07ad
$ git name-rev --name-only --annotate-stdin &lt;sample.txt
An abbreviated revision 2ae0a9cb82 will not be substituted.
The full name after substitution is master,
while its tree object is 70d105cc79e63b81cfdcb08a15297c23e60b07ad</pre>  <p>--name-only</p>
<p>Instead of printing both the SHA-1 and the name, print only the name. If given with --tags the usual tag prefix of &quot;tags/&quot; is also omitted from the name, matching the output of <b>git-describe</b> more closely.</p>
<p>--no-undefined</p>
<p>Die with error code != 0 when a reference is undefined, instead of printing <b>undefined</b>.</p>
<p>--always</p>
<p>Show uniquely abbreviated commit object as fallback.</p> <h2>EXAMPLES</h2>
<p>Given a commit, find out where it is relative to the local refs. Say somebody wrote you about that fantastic commit 33db5f4d9027a10e477ccf054b2c1ab94f74c85a. Of course, you look into the commit, but that only tells you what happened, but not the context.</p>
<p>Enter <i>git name-rev</i>:</p>
 <pre>% git name-rev 33db5f4d9027a10e477ccf054b2c1ab94f74c85a
33db5f4d9027a10e477ccf054b2c1ab94f74c85a tags/v0.99~940</pre> 
<p>Now you are wiser, because you know that it happened 940 revisions before v0.99.</p>
<p>Another nice thing you can do is:</p>
 <pre>% git log | git name-rev --annotate-stdin</pre>  <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
