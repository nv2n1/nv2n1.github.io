---
title: "sge_qstat(5)"
name: "sge_qstat"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_qstat/"
description: "sge_qstat – Grid Engine default qstat file format"
---

<p>sge_qstat – Grid Engine default qstat file format</p> <h2>DESCRIPTION</h2>
<p><i>sge_qstat</i> defines the command line switches that will be used by qstat by default. If available, the default sge_qstat file is read and processed by <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1).</p>
<p>There is a cluster global and a user private sge_qstat file. The user private file has the highest precedence and is followed by the cluster global sge_qstat file. Command line switches used with <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1) override all switches contained in the user private or cluster global sge_qstat file.</p>
<p>The format of the default files is:</p>
<dl> 
<dt>•</dt> 
<dd>The default sge_qstat file may contain an arbitrary number of lines. Blank lines and lines with a '#' sign in the first column are skipped. Each line not to be skipped may contain any <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1) option. More than one option per line is allowed.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is a simple example of a default sge_qstat file:</p>

<pre>=====================================================
# Just show me my own running and suspended jobs
-s rs -u $user
=====================================================
</pre>
<p>Having defined a default sge_qstat file like this and using qstat as follows:</p>

<pre>qstat </pre>
<p>has the same effect as if qstat was executed with:</p>

<pre>qstat -s rs -u &lt;current_user&gt;</pre><p>(Note that -u $user is now the default behaviour.)</p><h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/sge_qstat</i> global defaults file
<i>$HOME/.sge_qstat</i>	user private defaults file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
