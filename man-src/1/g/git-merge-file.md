---

title: "git-merge-file(1)"
name: "git-merge-file"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-merge-file/"
description: "git-merge-file – Run a three-way file merge"
---

<p>git-merge-file – Run a three-way file merge</p> <h2>SYNOPSIS</h2>
<pre><code>git merge-file [-L &lt;current-name&gt; [-L &lt;base-name&gt; [-L &lt;other-name&gt;]]]
        [--ours|--theirs|--union] [-p|--stdout] [-q|--quiet] [--marker-size=&lt;n&gt;]
        [--[no-]diff3] [--object-id] &lt;current&gt; &lt;base&gt; &lt;other&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Given three files <i>&lt;current&gt;</i>, <i>&lt;base&gt;</i> and <i>&lt;other&gt;</i>, <i>git merge-file</i> incorporates all changes that lead from <i>&lt;base&gt;</i> to <i>&lt;other&gt;</i> into <i>&lt;current&gt;</i>. The result ordinarily goes into <i>&lt;current&gt;</i>. <i>git merge-file</i> is useful for combining separate changes to an original. Suppose <i>&lt;base&gt;</i> is the original, and both <i>&lt;current&gt;</i> and <i>&lt;other&gt;</i> are modifications of <i>&lt;base&gt;</i>, then <i>git merge-file</i> combines both changes.</p>
<p>A conflict occurs if both <i>&lt;current&gt;</i> and <i>&lt;other&gt;</i> have changes in a common segment of lines. If a conflict is found, <i>git merge-file</i> normally outputs a warning and brackets the conflict with lines containing &lt;&lt;&lt;&lt;&lt;&lt;&lt; and &gt;&gt;&gt;&gt;&gt;&gt;&gt; markers. A typical conflict will look like this:</p>
 <pre>&lt;&lt;&lt;&lt;&lt;&lt;&lt; A
lines in file A
=======
lines in file B
&gt;&gt;&gt;&gt;&gt;&gt;&gt; B</pre> <p>If there are conflicts, the user should edit the result and delete one of the alternatives. When <b>--ours</b>, <b>--theirs</b>, or <b>--union</b> option is in effect, however, these conflicts are resolved favouring lines from <i>&lt;current&gt;</i>, lines from <i>&lt;other&gt;</i>, or lines from both respectively. The length of the conflict markers can be given with the <b>--marker-size</b> option.</p>
<p>If <b>--object-id</b> is specified, exactly the same behavior occurs, except that instead of specifying what to merge as files, it is specified as a list of object IDs referring to blobs.</p>
<p>The exit value of this program is negative on error, and the number of conflicts otherwise (truncated to 127 if there are more than that many conflicts). If the merge was clean, the exit value is 0.</p>
<p><i>git merge-file</i> is designed to be a minimal clone of RCS <i>merge</i>; that is, it implements all of RCS <i>merge</i>'s functionality which is needed by <b><a href="/docs/linux/man/1-git/">git</a></b>(1).</p> <h2>OPTIONS</h2>
<p>--object-id</p>
<p>Specify the contents to merge as blobs in the current repository instead of files. In this case, the operation must take place within a valid repository.</p><p>If the <b>-p</b> option is specified, the merged file (including conflicts, if any) goes to standard output as normal; otherwise, the merged file is written to the object store and the object ID of its blob is written to standard output.</p> <p>-L &lt;label&gt;</p>
<p>This option may be given up to three times, and specifies labels to be used in place of the corresponding file names in conflict reports. That is, <b>git</b> <b>merge-file</b> <b>-L</b> <b>x</b> <b>-L</b> <b>y</b> <b>-L</b> <b>z</b> <b>a</b> <b>b</b> <b>c</b> generates output that looks like it came from files x, y and z instead of from files a, b and c.</p>
<p>-p</p>
<p>Send results to standard output instead of overwriting <i>&lt;current&gt;</i>.</p>
<p>-q</p>
<p>Quiet; do not warn about conflicts.</p>
<p>--diff3</p>
<p>Show conflicts in &quot;diff3&quot; style.</p>
<p>--zdiff3</p>
<p>Show conflicts in &quot;zdiff3&quot; style.</p><p>The <b>--diff3</b> and <b>--zdiff3</b> options default to the value of the <b>merge.conflictStyle</b> configuration variable (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p> <p>--ours, --theirs, --union</p>
<p>Instead of leaving conflicts in the file, resolve conflicts favouring our (or their or both) side of the lines.</p>
<p>--diff-algorithm={patience|minimal|histogram|myers}</p>
<p>Use a different diff algorithm while merging. The current default is &quot;myers&quot;, but selecting more recent algorithm such as &quot;histogram&quot; can help avoid mismerges that occur due to unimportant matching lines (such as braces from distinct functions). See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--diff-algorithm</b>.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>merge-file</b> <b>README.my</b> <b>README</b> <b>README.upstream</b></p>
<p>combines the changes of README.my and README.upstream since README, tries to merge them and writes the result into README.my.</p>
<p><b>git</b> <b>merge-file</b> <b>-L</b> <b>a</b> <b>-L</b> <b>b</b> <b>-L</b> <b>c</b> <b>tmp/a123</b> <b>tmp/b234</b> <b>tmp/c345</b></p>
<p>merges tmp/a123 and tmp/c345 with the base tmp/b234, but uses labels <b>a</b> and <b>c</b> instead of <b>tmp/a123</b> and <b>tmp/c345</b>.</p>
<p><b>git</b> <b>merge-file</b> <b>-p</b> <b>--object-id</b> <b>abc1234</b> <b>def567</b> <b>890abcd</b></p>
<p>combines the changes of the blob abc1234 and 890abcd since def567, tries to merge them and writes the result to standard output</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
