---

title: "git-fmt-merge-msg(1)"
name: "git-fmt-merge-msg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-fmt-merge-msg/"
description: "git-fmt-merge-msg – Produce a merge commit message"
---

<p>git-fmt-merge-msg – Produce a merge commit message</p> <h2>SYNOPSIS</h2>
<pre><code>git fmt-merge-msg [-m &lt;message&gt;] [--into-name &lt;branch&gt;] [--log[=&lt;n&gt;] | --no-log]
git fmt-merge-msg [-m &lt;message&gt;] [--log[=&lt;n&gt;] | --no-log] -F &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Takes the list of merged objects on stdin and produces a suitable commit message to be used for the merge commit, usually to be passed as the <i>&lt;merge-message&gt;</i> argument of <i>git merge</i>.</p>
<p>This command is intended mostly for internal use by scripts automatically invoking <i>git merge</i>.</p> <h2>OPTIONS</h2>
<p>--log[=&lt;n&gt;]</p>
<p>In addition to branch names, populate the log message with one-line descriptions from the actual commits that are being merged. At most &lt;n&gt; commits from each merge parent will be used (20 if &lt;n&gt; is omitted). This overrides the <b>merge.log</b> configuration variable.</p>
<p>--no-log</p>
<p>Do not list one-line descriptions from the actual commits being merged.</p>
<p>--summary, --no-summary</p>
<p>Synonyms to --log and --no-log; these are deprecated and will be removed in the future.</p>
<p>-m &lt;message&gt;, --message &lt;message&gt;</p>
<p>Use &lt;message&gt; instead of the branch names for the first line of the log message. For use with <b>--log</b>.</p>
<p>--into-name &lt;branch&gt;</p>
<p>Prepare the merge message as if merging to the branch <i>&lt;branch&gt;</i>, instead of the name of the real branch to which the merge is made.</p>
<p>-F &lt;file&gt;, --file &lt;file&gt;</p>
<p>Take the list of merged objects from &lt;file&gt; instead of stdin.</p> <h2>CONFIGURATION</h2>
<p><b>merge.branchdesc</b></p>
<p>In addition to branch names, populate the log message with the branch description text associated with them. Defaults to false.</p>
<p><b>merge.log</b></p>
<p>In addition to branch names, populate the log message with at most the specified number of one-line descriptions from the actual commits that are being merged. Defaults to false, and true is a synonym for 20.</p>
<p><b>merge.suppressDest</b></p>
<p>By adding a glob that matches the names of integration branches to this multi-valued configuration variable, the default merge message computed for merges into these integration branches will omit &quot;into <i>&lt;branch-name&gt;</i>&quot; from its title.</p><p>An element with an empty value can be used to clear the list of globs accumulated from previous configuration entries. When there is no <b>merge.suppressDest</b> variable defined, the default value of <b>master</b> is used for backward compatibility.</p> <p>merge.summary</p>
<p>Synonym to <b>merge.log</b>; this is deprecated and will be removed in the future.</p> <h2>EXAMPLES</h2> <pre>$ git fetch origin master
$ git fmt-merge-msg --log &lt;$GIT_DIR/FETCH_HEAD</pre> 
<p>Print a log message describing a merge of the &quot;master&quot; branch from the &quot;origin&quot; remote.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
