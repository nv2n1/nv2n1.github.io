---
title: "sge_request(5)"
name: "sge_request"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_request/"
description: "sge_request – Grid Engine default request definition file format"
---

<p>sge_request – Grid Engine default request definition file format</p> <h2>DESCRIPTION</h2>
<p><i>sge_request</i> reflects the format of the files defining default request profiles. These apply to <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i>qsh</i>(1), <i>qrsh</i>(1), and <i>qlogin</i>(1), but for convenience, only qsub is mentioned below. If available, default request files are read and processed during job submission, before any submit options embedded in the job script, and before any options in the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) command-line are considered. Thus, the command-line and embedded script options may overwrite the settings in the default request files (see <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) for details). However, where options may be repeated and accumulated, typically they are collected into a list from the various sources, which may not be what you want.</p>
<p>There is a cluster global, a user private, and a working directory local default request definition file. The working directory local default request file has the highest precedence and is followed by the user private and then the cluster global default request file.</p>
<p><b>Note</b>, that the <i>-clear</i> option to <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) can be used to discard any previous settings at any time in a default request file, in the embedded script flags or in a <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) command-line option.</p>
<p>The format of the default request definition files is:</p>
<ul> <li>The default request files may contain an arbitrary number of lines. Blank lines, and lines with a '#' sign in the first column, are skipped.</li> <li>Each line not to be skipped may contain any <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) option. More than one option per line is allowed. The batch script file and argument options to the batch script are not considered as <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) options and thus are not allowed in a default request file.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following is a simple example of a default request definition file:</p>

<pre>=====================================================
# Default Requests File
# request group to be sun4 and a CPU-time of 5hr
-l arch=sun4,s_cpu=5:0:0
# don't restart the job in case of system crashes
-r n
=====================================================
</pre>
<p>Having defined a default request definition file like this, submitting a job as follows:</p>

<pre>qsub test.sh</pre>
<p>would have precisely the same effect as if the job was submitted with:</p>

<pre>qsub -l arch=sun4,s_cpu=5:0:0 -r n test.sh</pre> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/sge_request</i>
	global defaults file
<i>$HOME/.sge_request</i>	user private defaults file
<i>$cwd/.sge_request</i>	cwd directory defaults file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
