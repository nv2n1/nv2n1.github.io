---
title: "git-last-modified(1)"
name: "git-last-modified"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-last-modified/"
description: "git-last-modified – EXPERIMENTAL: Show when files were last modified"
---

<p>git-last-modified – EXPERIMENTAL: Show when files were last modified</p> <h2>SYNOPSIS</h2>
<pre><code>git last-modified [--recursive] [--show-trees] [--max-depth=&lt;depth&gt;] [-z]
                  [&lt;revision-range&gt;] [[--] &lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Shows which commit last modified each of the relevant files and subdirectories. A commit renaming a path, or changing it’s mode is also taken into account.</p>
<p>THIS COMMAND IS EXPERIMENTAL. THE BEHAVIOR MAY CHANGE.</p> <h2>OPTIONS</h2>
<p><b>-r</b>, <b>--recursive</b></p>
<p>Recursively traverse into all subtrees. By default, the command only shows tree entries matching the <i>&lt;pathspec&gt;</i>. With this option, it descends into subtrees and displays all entries within them. Equivalent to <b>--max-depth=-1</b>.</p>
<p><b>-t</b>, <b>--show-trees</b></p>
<p>Show tree entries even when recursing into them.</p>
<p><b>--max-depth=</b><i>&lt;depth&gt;</i></p>
<p>For each pathspec given on the command line, traverse at most <i>&lt;depth&gt;</i> levels into subtrees. A negative value means no limit. The default is 0, which shows all paths matching the pathspec without descending into subtrees.</p>
<p><b>-z</b></p>
<p>Terminate each line with a <i>NUL</i> character rather than a newline.</p>
<p><i>&lt;revision-range&gt;</i></p>
<p>Only traverse commits in the specified revision range. When no <i>&lt;revision-range&gt;</i> is specified, it defaults to <b>HEAD</b> (i.e. the whole history leading to the current commit). For a complete list of ways to spell <i>&lt;revision-range&gt;</i>, see the <i>Specifying Ranges</i> section of <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7).</p>
<p>[<b>--</b>] <i>&lt;pathspec&gt;</i>...</p>
<p>Show the commit that last modified each path matching <i>&lt;pathspec&gt;</i>. If no <i>&lt;pathspec&gt;</i> is given, all files and subdirectories are included. See <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7) for details on pathspec syntax.</p> <h2>OUTPUT</h2>
<p>The output is in the format:</p>
 <pre> &lt;oid&gt; TAB &lt;path&gt; LF</pre> 
<p>If a path contains any special characters, the path is C-style quoted. To avoid quoting, pass option <b>-z</b> to terminate each line with a NUL.</p>
 <pre> &lt;oid&gt; TAB &lt;path&gt; NUL</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1), <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
