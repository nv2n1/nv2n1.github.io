---

title: "git-check-ignore(1)"
name: "git-check-ignore"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-check-ignore/"
description: "git-check-ignore – Debug gitignore / exclude files"
---

<p>git-check-ignore – Debug gitignore / exclude files</p> <h2>SYNOPSIS</h2>
<pre><code>git check-ignore [&lt;options&gt;] &lt;pathname&gt;...
git check-ignore [&lt;options&gt;] --stdin</code></pre><h2>DESCRIPTION</h2>
<p>For each pathname given via the command-line or from a file via <b>--stdin</b>, check whether the file is excluded by .gitignore (or other input files to the exclude mechanism) and output the path if it is excluded.</p>
<p>By default, tracked files are not shown at all since they are not subject to exclude rules; but see ‘--no-index’.</p> <h2>OPTIONS</h2>
<p>-q, --quiet</p>
<p>Don’t output anything, just set exit status. This is only valid with a single pathname.</p>
<p>-v, --verbose</p>
<p>Instead of printing the paths that are excluded, for each path that matches an exclude pattern, print the exclude pattern together with the path. (Matching an exclude pattern usually means the path is excluded, but if the pattern begins with &quot;!&quot; then it is a negated pattern and matching it means the path is NOT excluded.)</p><p>For precedence rules within and between exclude sources, see <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5).</p> <p>--stdin</p>
<p>Read pathnames from the standard input, one per line, instead of from the command-line.</p>
<p>-z</p>
<p>The output format is modified to be machine-parsable (see below). If <b>--stdin</b> is also given, input paths are separated with a NUL character instead of a linefeed character.</p>
<p>-n, --non-matching</p>
<p>Show given paths which don’t match any pattern. This only makes sense when <b>--verbose</b> is enabled, otherwise it would not be possible to distinguish between paths which match a pattern and those which don’t.</p>
<p>--no-index</p>
<p>Don’t look in the index when undertaking the checks. This can be used to debug why a path became tracked by e.g. <b>git</b> <b>add</b> . and was not ignored by the rules as expected by the user or when developing patterns including negation to match a path previously added with <b>git</b> <b>add</b> <b>-f</b>.</p> <h2>OUTPUT</h2>
<p>By default, any of the given pathnames which match an ignore pattern will be output, one per line. If no pattern matches a given path, nothing will be output for that path; this means that path will not be ignored.</p>
<p>If <b>--verbose</b> is specified, the output is a series of lines of the form:</p>
<p>&lt;source&gt; &lt;COLON&gt; &lt;linenum&gt; &lt;COLON&gt; &lt;pattern&gt; &lt;HT&gt; &lt;pathname&gt;</p>
<p>&lt;pathname&gt; is the path of a file being queried, &lt;pattern&gt; is the matching pattern, &lt;source&gt; is the pattern’s source file, and &lt;linenum&gt; is the line number of the pattern within that source. If the pattern contained a &quot;!&quot; prefix or &quot;<b>/</b>&quot; suffix, it will be preserved in the output. &lt;source&gt; will be an absolute path when referring to the file configured by <b>core.excludesFile</b>, or relative to the repository root when referring to <b>.git/info/exclude</b> or a per-directory exclude file.</p>
<p>If <b>-z</b> is specified, the pathnames in the output are delimited by the null character; if <b>--verbose</b> is also specified then null characters are also used instead of colons and hard tabs:</p>
<p>&lt;source&gt; &lt;NULL&gt; &lt;linenum&gt; &lt;NULL&gt; &lt;pattern&gt; &lt;NULL&gt; &lt;pathname&gt; &lt;NULL&gt;</p>
<p>If <b>-n</b> or <b>--non-matching</b> are specified, non-matching pathnames will also be output, in which case all fields in each output record except for &lt;pathname&gt; will be empty. This can be useful when running non-interactively, so that files can be incrementally streamed to STDIN of a long-running check-ignore process, and for each of these files, STDOUT will indicate whether that file matched a pattern or not. (Without this option, it would be impossible to tell whether the absence of output for a given file meant that it didn’t match any pattern, or that the output hadn’t been generated yet.)</p>
<p>Buffering happens as documented under the <b>GIT_FLUSH</b> option in <b><a href="/docs/linux/man/1-git/">git</a></b>(1). The caller is responsible for avoiding deadlocks caused by overfilling an input buffer or reading from an empty output buffer.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>One or more of the provided paths is ignored.</p>
<p>1</p>
<p>None of the provided paths are ignored.</p>
<p>128</p>
<p>A fatal error was encountered.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5) <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) <b><a href="/docs/linux/man/1-git-ls-files/">git-ls-files</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
