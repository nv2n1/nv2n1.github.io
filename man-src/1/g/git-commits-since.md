---

title: "git-commits-since(1)"
name: "git-commits-since"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-commits-since/"
description: "git-commits-since – Show commit logs since some date"
---

<p><b>git-commits-since</b> - Show commit logs since some date</p>  <h2>DESCRIPTION</h2>
<p>List of commits since the given <i>date</i> or <i>ref</i>.</p> <h2>OPTIONS</h2>
<p>&lt;date&gt;</p>
<p>Show commits more recent than &lt;date&gt;. By default, the command shows the commit logs since &quot;last week&quot;.</p>
<p>-r, --ref &lt;ref&gt;</p>
<p>Show commits since the given ref (tag, branch, or commit). When specified, the command uses <b>ref..HEAD</b> instead of date-based filtering.</p> <h2>EXAMPLES</h2>
<p>It is really flexible and these are only 3 of the options, go ahead give it a try:</p>
<dl> 
 
<dd> <pre>$ git commits-since yesterday
aa084d9 TweeKane - Add global gitignore to git-ignore output
515e94a TJ Holowaychuk - Merge pull request #128 from nickl-/git-extras-html-hyperlinks
5f86b54 TJ Holowaychuk - Merge pull request #129 from nickl-/develop
7398d10 nickl- - Fix #127 git-ignore won't add duplicates.
$ git commits-since 3 o clock pm
aa084d9 TweeKane - Add global gitignore to git-ignore output
$ git commits-since 2 hour ago
aa084d9 TweeKane - Add global gitignore to git-ignore output
515e94a TJ Holowaychuk - Merge pull request #128 from nickl-/git-extras-html-hyperlinks
5f86b54 TJ Holowaychuk - Merge pull request #129 from nickl-/develop
$ git commits-since --ref 7.4.0
6ed2643 John Bachir - ability to specify command when hitting enter (#1223)
b9bd309 John Bachir - Improve `git-repl` prompt (#1224)
6f4cf0c johnpyp - feat: `delete-branch` multiple unique branch names completions (#1221)
...
215382b 罗泽轩 - Bump version to 7.5.0-dev (#1207)</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Tj Holowaychuk &lt;<i>tj@vision-media.ca</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
