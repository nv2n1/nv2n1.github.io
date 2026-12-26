---

title: "git-standup(1)"
name: "git-standup"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-standup/"
description: "git-standup – Recall the commit history"
---

<p><b>git-standup</b> - Recall the commit history</p> <h2>SYNOPSIS</h2>
<pre><code>git-standup [-a author] [-w weekstart-weekend|-d days-ago] [-m depth] [-D date format] [-L] [-f] [-B] [-n number of commits] [-F gpg|authordate]
git-standup -h</code></pre><h2>DESCRIPTION</h2>
<p>Recall what you did on the last working day ..or be nosy and find what someone else did.</p> <h2>OPTIONS</h2>
<p>-a author</p>
<p>The author of commits. Use &quot;all&quot; means specifying &quot;all authors&quot;. Defaults to <b>$(git config user.name)</b>.</p>
<p>-m depth</p>
<p>The depth of recursive directory search. Defaults to 1.</p>
<p>-L</p>
<p>Enable the inclusion of symbolic links in recursive directory search.</p>
<p>-d days-ago</p>
<p>The start of commit history. Defaults to 1, means &quot;1 days ago&quot;.</p>
<p>-w <i>weekstart-weekend</i></p>
<p>Limit the search range to weekdays. If <i>weekstart</i> and/or <i>weekend</i> are missing they default to Mon and Fri. If the current day is <i>weekstart</i>, commits made on <i>weekend</i> will be included. I.e. calling <b>git standup -w -</b> on a Monday will include commits made on the last Friday.</p>
<p>-D relative</p>
<p>The date format displayed in commit history. Defaults to &quot;relative&quot;.</p>
<p>-h</p>
<p>Display help message.</p>
<p>-f</p>
<p>Fetch the latest commits before showing commit history.</p>
<p>The former version of <b>git standup</b> accepted <b>&lt;author&gt; &lt;since&gt; &lt;until&gt;</b> as options. This interface is deprecated now, and please avoid to use it!</p>
<p>-B</p>
<p>Display the commits in branch groups.</p>
<p>-n number-of-commits</p>
<p>Limit the number of commits displayed per group. By default, the limitation is applied in the repository level. For example, if you have 3 repositories under the current directory, <b>git standup ... -n 1</b> will show you 3 commits at most. When <b>-B</b> is specific, the limitation is applied in the branch level. For instance, if each of your 3 repositories have 2 branches, <b>git standup ... -B -n 1</b> will display 6 commits at most.</p>
<p>-F <i>gpg|authordate</i></p>
<p>Change how the commits are formatted. Takes an argument, can be specified multiple times.</p>
<ul> <li><b>-F gpg</b>: Display if commit is GPG signed (G) or not (N).</li> <li><b>-F authordate</b>: Print the author date instead of the commit date.</li>
</ul>
<dl> 
 

</dl> <h2>GIT CONFIGS</h2>
<p>You can configure a implicit -w <i>weekstart-weekend</i>, which is superseded if -w or -d is given on the command line. Note that the <i>weekstart-weekend</i> must be specified, they don't have any default values as the <b>-w</b> flag has.</p>
<dl> 
 
<dd> <pre>$ git config --global git-extras.standup.implicit-week &quot;Mon-Fri&quot;</pre> </dd> 
 

</dl> <h2>EXAMPLES</h2>
<p>This shows your commits since yesterday:</p>
<dl> 
 
<dd> <pre>$ git standup
a26d1f9 - add profile hook (69 minutes ago) &lt;spacewander&gt;</pre> </dd> 
 

</dl>
<p>This shows the author's commits since last week:</p>
<dl> 
 
<dd> <pre>$ git standup -a spacewander -d 7
a26d1f9 - add profile hook (70 minutes ago) &lt;spacewander&gt;
4e19859 - fix getTotalSize return value error (6 days ago) &lt;spacewander&gt;
36da84e - fix rename over bound (7 days ago) &lt;spacewander&gt;
8e4182a - add watermark.png (7 days ago) &lt;spacewander&gt;
46fef1d - use tinyXML to configure (7 days ago) &lt;spacewander&gt;</pre> </dd> 
 

</dl>
<p>If current directory is not a git repo, git-standup will fetch data from all top-level git repos under it:</p>
<dl> 
 
<dd> <pre>$ cd ..
$ git standup -a spacewander -d 7
someProject/
4e19859 - fix getTotalSize return value error (6 days ago) &lt;spacewander&gt;
36da84e - fix rename over bound (7 days ago) &lt;spacewander&gt;
8e4182a - add watermark.png (7 days ago) &lt;spacewander&gt;
46fef1d - use tinyXML to configure (7 days ago) &lt;spacewander&gt;</pre> </dd> 
 

</dl>
<p>By specifying the <b>-B</b> option, git-standup will group the commits in branches:</p>
<dl> 
 
<dd> <pre>$ git standup -B -a spacewander -d 7
git-summary-cleanup
f788c78 - git-summary: clean up other shellcheck warnings (23 hours ago) &lt;spacewander&gt;
3e8c3ab - git-summary: fix incorrect active days when commits range is given (23 hours ago) &lt;spacewander&gt;
ff991ac - git-summary: remove useless result function. (23 hours ago) &lt;spacewander&gt;
203f5b4 - git-summary: add --dedup-by-email to remove duplicate users (5 days ago) &lt;spacewander&gt;
master
203f5b4 - git-summary: add --dedup-by-email to remove duplicate users (5 days ago) &lt;spacewander&gt;</pre> </dd> 
 

</dl>
<p>Note that the same commit can be seen in different branches.</p> <h2>AUTHOR</h2>
<p>Originally from https://github.com/kamranahmedse/git-standup</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
