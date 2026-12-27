---
title: "git-format-rev(1)"
name: "git-format-rev"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-format-rev/"
description: "git-format-rev – EXPERIMENTAL: Pretty format revisions on demand"
---

<p>git-format-rev – EXPERIMENTAL: Pretty format revisions on demand</p> <h2>SYNOPSIS</h2>
<pre><code>(EXPERIMENTAL!) git format-rev --stdin-mode=&lt;mode&gt; --format=&lt;pretty&gt; [--[no-]notes=&lt;ref&gt;] [-z] [--[no-]null-output] [--[no-]null-input]</code></pre><h2>DESCRIPTION</h2>
<p>Pretty format revisions from standard input.</p>
<p>THIS COMMAND IS EXPERIMENTAL. THE BEHAVIOR MAY CHANGE.</p> <h2>OPTIONS</h2>
<p><b>--stdin-mode=</b><i>&lt;mode&gt;</i></p>
<p>How to interpret standard input data:</p><p><b>revs</b></p>
<p>Each line or record (see the INPUT AND OUTPUT FORMATS section) is interpreted as a commit. Any kind of revision expression can be used (see <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7)). Annotated tags are peeled (see <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7)).</p><p>The argument <b>rev</b> is also accepted.</p> <p><b>text</b></p>
<p>Formats all commit object names found in freeform text. These must be full object names, i.e. abbreviated hexadecimal object names will not be interpreted.</p><p>Anything that is parsed as an object name but that is not found to be a commit object name is left alone (echoed).</p> <p><b>--format=</b><i>&lt;pretty&gt;</i></p>
<p>Pretty format string.</p>
<p><b>--notes=</b><i>&lt;ref&gt;</i>, <b>--no-notes</b></p>
<p>Custom notes ref. Notes are displayed when using the <b>%N</b> atom. See <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1).</p>
<p><b>-z</b>, <b>--null</b></p>
<p>Use <i>NUL</i> character to terminate both input and output instead of newline. This option cannot be negated.</p><p>This is useful if both the input and output could contain newlines or if the input to this command also uses <i>NUL</i> character termination; see the INPUT AND OUTPUT FORMATS section below.</p>
<p>The mode <b>--stdin-mode=text</b> can have use for this option when it needs to process input like for example <b>git</b> <b>last-modified</b> <b>-z</b>; see the EXAMPLES section below.</p> <p><b>--null-output</b>, <b>--no-null-output</b></p>
<p>Use <i>NUL</i> character to terminate output instead of newline. The default is <b>--no-null-output</b>.</p><p>This is useful if the output could contain newlines, for example if the <b>%n</b> (newline) atom is used.</p> <p><b>--null-input</b>, <b>--no-null-input</b></p>
<p>Use <i>NUL</i> character to terminate input instead of newline. The default is <b>--no-null-input</b>.</p><p>This is useful if the input revision expressions could contain newlines.</p> <h2>INPUT AND OUTPUT FORMAT</h2>
<p>The command uses newlines for both input and output termination by default. See the <b>-z</b>, <b>--null-output</b>, and <b>--null-input</b> options for using <i>NUL</i> character as the terminator.</p>
<p>The mode <b>--stdin-mode=revs</b> outputs one formatted commit followed by the terminator. This could either be called a <i>line</i> or a <i>record</i> in case &quot;line&quot; is too suggestive of newline termination.</p>
<p>Note that this means that the terminator character (newline or <i>NUL</i>) acts as a <i>terminator</i>, not a <i>separator</i>. In other words, the final line or record is also terminated by the terminator character.</p>
<p>The mode <b>--stdin-mode=text</b> replaces each object name with the formatted commit, i.e. the format <b>%s</b> would transform some commit object name to <i>&lt;subject&gt;</i> without any termination. Like this:</p>
 <pre>Did we not fix this in &quot;&lt;subject&gt;&quot;?</pre> 
<p>It is safe to interactively read and write from this command since each record is immediately flushed.</p> <h2>EXAMPLES</h2>
<p>The command <b>git-last-modified</b>(1) shows the commit that each file was last modified in.</p>
 <pre>$ git last-modified -- README.md Makefile
7798034171030be0909c56377a4e0e10e6d2df93        Makefile
c50fbb2dd225e7e82abba4380423ae105089f4d7        README.md</pre> 
<p>We can pipe the result to this command in order to replace the object name with the commit author.</p>
 <pre>$ git last-modified -- README.md Makefile |
    git format-rev --stdin-mode=text --format=%an
Junio C Hamano  Makefile
Todd Zullinger  README.md</pre> 
<p>Another example is <i>formatting commits in commit messages</i>. Given this commit message:</p>
 <pre>Fix off-by-one error
Fix off-by-one error introduced in
e83c5163316f89bfbde7d9ab23ca2e25604af290.
We thought we fixed this in 5569bf9bbedd63a00780fc5c110e0cfab3aa97b9 but
that only covered 1/3 of the faulty cases.</pre> 
<p>We can format the commits and use <a href="/docs/linux/man/1-par/">par</a>(1) to reflow the text, say in a <b>commit-msg</b> hook:</p>
 <pre>$ git config set hook.reference-commits.event commit-msg
$ git config set hook.reference-commits.command reference-commits
$ cat $(which reference-commits)
#/bin/sh
msg=&quot;$1&quot;
rewritten=$(mktemp)
git format-rev --stdin-mode=text --format=reference &lt;&quot;$msg&quot; |
    par &gt;&quot;$rewritten&quot;
mv &quot;$rewritten&quot; &quot;$msg&quot;</pre> 
<p>Which will produce something like this:</p>
 <pre>Fix off-by-one error
Fix off-by-one error introduced in e83c5163316 (Implement better memory
allocator, 2005-04-07).
We thought we fixed this in 5569bf9bbed (Fix memory allocator,
2005-06-22) but that only covered 1/3 of the faulty cases.</pre>  <h2>DISCUSSION</h2>
<p>This command lets you format any number of revisions in any order through one command invocation. Consider the <b>git-last-modified</b>(1) case from the EXAMPLES section above:</p>

<p>1.There might be hundreds of files</p>

<p>2.Commits can be repeated, i.e. two or more files were last modified in the same commit</p>
<p>Two widely-used commands which pretty formats commits are <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) and <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1). It turns out that they are not a good fit for the above use case.</p>

<p>•The output of <b>git-last-modified</b>(1) would have to be processed in stages since you need to transform the first column separately and then link the author to the filename. But this is surmountable.</p>

<p>•You can feed each commit to <b>git</b> <b>show</b> or <b>git</b> <b>log</b> <b>--no-walk</b> <b>-1</b>. But that means that you need to create a process for each line.</p>

<p>•Let’s say that you want to use one process, not one per line. So you want to feed all the commits to the command. Now you face the problem that you have to feed all the commits to the commands before you get any output (this is also the case for the <b>--stdin</b> modes). In other words, you cannot loop through each line, get the author for the commit, and output the author and the filename. You need to feed all the commits, get back all the output, and match the output with the filename.</p>

<p>•But the next problem is that commands will deduplicate the input and only output one commit one single time only. Thus you cannot make the output order match the input order, since a commit could have been repeated in the original input.</p>
<p>In short, it is straightforward to use these two commands if you use one process per line. It is much more work if you just want to use one process, but still doable. In contrast, this problem is solved with just another shell pipeline with this command.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-name-rev/">git-name-rev</a></b>(1), <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
