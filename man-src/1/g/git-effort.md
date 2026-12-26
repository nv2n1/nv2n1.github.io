---

title: "git-effort(1)"
name: "git-effort"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-effort/"
description: "git-effort – Show effort statistics on file(s)"
---

<p><b>git-effort</b> - Show effort statistics on file(s)</p> <h2>SYNOPSIS</h2>
<pre><code>git-effort [--above &lt;value&gt;] [&lt;path&gt;...] [-- [&lt;log options&gt;...]]</code></pre><h2>DESCRIPTION</h2>
<p>Shows effort statistics about files in the repository.</p>
<p>Display includes:</p>
<ul> <li>Commits: number of commits per file - highlighting files with most activity.</li> <li>Active days: total number of days which contributed modifications to this file.</li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2>
<p>--above &lt;value&gt;</p>
<p>Ignore files with commits &lt;= a value.</p>
<p>&lt;path&gt;...</p>
<p>Only count commits that touches the given paths.</p>
<p>Note: <b>git-effort</b> does not accept revision ranges, but the underlying <b>git log</b> does (See the examples).</p>
<p>&lt;log options&gt;...</p>
<p>Options for <b>git log</b>. Note that you must use <b>--</b> to separate options to <b>git log</b> from options to <b>git effort</b>. This makes it possible to only count commits you are interested in. Not all options are relevant in the context of <b>git-effort</b>, but those that are is listed under the &quot;Commit Limiting&quot; section on the <b>git-log</b> manpages.</p> <h2>EXAMPLES</h2>
<p>Note: Output will first appear unsorted, then the screen is cleared and the sorted list is output. The initial unsorted list is not shown in the examples for brevity.</p>
<p>Displays &quot;effort&quot; statistics:</p>
<dl> 
 
<dd> <pre>$ git effort --above 5
  file                                          commits    active days
  git-extras                                    26         18
  git-release                                   13         13
  git-effort                                    13         2
  git-ignore                                    11         7
  git-changelog                                 11         8
  git-graft                                     9          6
  git-summary                                   8          6
  git-delete-branch                             8          6
  git-repl                                      7          5
$ git effort --above 5 bin/* -- --after=&quot;one year ago&quot; --author=&quot;Leila Muhtasib&quot;
  file                                          commits    active days
  git-extras                                    15         12
  git-release                                   6          4
  git-effort                                    6          2
  git-ignore                                    4          4
  git-changelog                                 3          2
  git-graft                                     2          2</pre> </dd> 
 

</dl>
<p>Showing statistics on directories is also possible:</p>
<dl> 
 
<dd> <pre>$ git effort bin man -- --after=&quot;one year ago&quot;
  file                                          commits    active days
  bin.......................................... 406        232
  man.......................................... 118        80</pre> </dd> 
 

</dl>
<p>Only count commits in the specified revision range:</p>
<p>$ git effort -- master..feature</p>
<dl> 
 
<dd> <pre>  file                                          commits    active days
  bin/git-effort............................... 3          2
  man/git-effort.md............................ 1          1</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Leila Muhtasib &lt;<i>muhtasib@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
