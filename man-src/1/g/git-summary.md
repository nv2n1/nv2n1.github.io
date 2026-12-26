---

title: "git-summary(1)"
name: "git-summary"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-summary/"
description: "git-summary – Show repository summary"
---

<p><b>git-summary</b> - Show repository summary</p> <h2>SYNOPSIS</h2>
<p>git-summary [--dedup-by-email] [--no-merges] [&lt;committish&gt;]</p><p>git-summary --line [&lt;path&gt;]</p><h2>DESCRIPTION</h2>
<p>Shows a summary of the repository or a path within it.</p> <h2>OPTIONS</h2>
<p>&lt;committish&gt;</p>
<p>Summarize only the range of commits included in the &lt;committish&gt;.</p>
<p>&lt;path&gt;</p>
<p>Summarize only the range of files included in the &lt;path&gt;.</p>
<p>--dedup-by-email</p>
<p>Remove duplicate authors who belong to the same email address. For example,</p>
<dl> 
 
<dd> <pre>$ git summary
...
133  TJ Holowaychuk            9.9%
115  Tj Holowaychuk            8.5%
$ git summary --dedup-by-email
...
248  TJ Holowaychuk            18.4%</pre> </dd> 
 

</dl>
<p>--no-merges</p>
<p>Exclude merge commits.</p>
<p>--full-path</p>
<p>Show the full path of the repository instead of its directory name.</p>
<p>--line</p>
<p>Summarize with lines other than commits. When <b>--line</b> is specified, the last argument is treated as &lt;path&gt;.</p>
<p>This option can not be used together with <b>--dedup-by-email</b> or <b>--no-merges</b>.</p>
<p>--output-style &lt;style&gt;</p>
<p>Summarizes the repository and print the output according to the specified style. Styles:</p>
<ul> <li><b>tabular</b>: Prints the summary in a tabular form having a header in the first line and the values in the second. Column separator is a <b>|</b> surrounded by at least one space on each side.</li> <li><b>oneline</b>: Prints the summary in a single line. Fields are separated by a <b>/</b> surrounded by one space on each side.</li>
</ul>
<dl> 
 

</dl>
<p>Some information like the authors cannot be displayed in this mode.</p> <h2>EXAMPLES</h2>
<p>Outputs a repo summary:</p>
<dl> 
 
<dd> <pre>$ git summary
project     : express
repo age    : 10 months ago
branch      : master
last active : 3 weeks ago
active on   : 93 days
commits     : 1893
files       : 111
uncommitted : 3
authors     :
 1285 visionmedia
  478 Tj Holowaychuk
   48 Aaron Heckmann
   34 csausdev
   26 ciaranj
    6 Guillermo Rauch
    3 Nick Poulden
    2 Brian McKinney
    2 Benny Wong
    1 Justin Lilly
    1 James Herdman
    1 Adam Sanderson
    1 Viktor Kelemen
    1 Gregory Ritter
    1 Greg Ritter
    1 ewoudj
    1 isaacs
    1 Matt Colyer</pre> </dd> 
 

</dl>
<p>This command can also take a committish, and will print a summary for the range of commits included in the committish:</p>
<dl> 
 
<dd> <pre>$ git summary v42..</pre> </dd> 
 

</dl>
<p>Outputs a repo summary by line:</p>
<dl> 
 
<dd> <pre>$ git summary --line
project  : git-extras
lines    : 26820
authors  :
  ...</pre> </dd> 
 

</dl>
<p>Filter with the path:</p>
<dl> 
 
<dd> <pre>$ git summary --line bin/
project  : git-extras
lines    : 4420
authors  :
  ...</pre> </dd> 
 

</dl>
<p>Tabular summary</p>
<dl> 
 
<dd> <pre>$ git summary --output-style tabular
# Repo     | Age       | Last active | Active on | Commits | Uncommitted | Branch
git-extras | 13 years  | 7 hours ago | 807 days  | 1703    | 3           | master</pre> </dd> 
 

</dl>
<p>Oneline summary</p>
<dl> 
 
<dd> <pre>$ git summary --output-style oneline
git-extras / age: 13 years / last active: 7 hours ago / active on 807 days / commits: 1703 / uncommitted: 3 / branch: master</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Tj Holowaychuk &lt;<i>tj@vision-media.ca</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
