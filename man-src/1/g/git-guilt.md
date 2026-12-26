---

title: "git-guilt(1)"
name: "git-guilt"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-guilt/"
description: "git-guilt – calculate change between two revisions"
---

<p><b>git-guilt</b> - calculate change between two revisions</p> <h2>SYNOPSIS</h2>
<pre><code>git guilt [&lt;option&gt;]
git guilt [&lt;option&gt;] &lt;since&gt; [&lt;until&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>In the first form, shows total blame count for files with unstaged changes.</p>
<p>In the second form, calculates the change in blame between two revisions. If not specified, &lt;until&gt; will default to HEAD.</p> <h2>OPTIONS</h2>
<p>-h</p>
<p>Output usage information</p>
<p>-e, --email</p>
<p>Display author emails instead of names</p>
<p>-w, --ignore-whitespace</p>
<p>Ignore whitespace only changes when attributing blame</p>
<p>-d, --debug</p>
<p>Output debug information</p> <h2>Examples</h2>
<p>Find blame on unstaged modified files:</p>
<dl> 
 
<dd> <pre>$ git guilt      (1)
spacewander                   ++++
(1) There is only one modified file and it is not staged. The four
pluses means that the file has four lines, all contributed by spacewander.</pre> </dd> 
 

</dl>
<p>Find blame delta between two commits:</p>
<dl> 
 
<dd> <pre>$ git guilt HEAD~3 HEAD^
spacewander                   +++++++++++++++++++++++++++++++++++++++++++++(115)
Jesse Sipprell                -</pre> </dd> 
 

</dl>
<p>Find blame delta over the last three weeks:</p>
<dl> 
 
<dd> <pre>$ git guilt `git log --until=&quot;3 weeks ago&quot; --format=&quot;%H&quot; -n 1`
Paul Schreiber                +++++++++++++++++++++++++++++++++++++++++++++(349)
spacewander                   +++++++++++++++++++++++++++++++++++++++++++++(113)
Mark Eissler                  ++++++++++++++++++++++++++
CJ                            +++++
nickl-                        -
Jesse Sipprell                -
Evan Grim                     -
Ben Parnell                   -
hemanth.hm                    --</pre> </dd> 
 

</dl>
<p>Since git 1.8.5, the above can also be written as:</p>
<p>$ git guilt @{3.weeks.ago}</p>
<p>Find blame delta for a topic branch:</p>
<dl> 
 
<dd> <pre>$ git guilt `git merge-base master git-guilt` git-guilt
spacewander                   +++++++++++++++++++++++++++++++++++++++++++++(112)</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by spacewander &lt;<i>spacewanderlzx@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
