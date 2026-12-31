---
title: "sge_aliases(5)"
name: "sge_aliases"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_aliases/"
description: "sge_aliases – Grid Engine path aliases file format"
---

<p>sge_aliases – Grid Engine path aliases file format</p> <h2>DESCRIPTION</h2>
<p>The Grid Engine path aliasing facility provides administrators and users with the means to reflect complicated and inhomogeneous file system structures in distributed environments (such as user home directories mounted under different paths on different hosts) and to ensure that Grid Engine is able to locate the appropriate working directories for executing batch jobs.</p>
<p>There is a system global path aliasing file and a user-local file. <i>sge_aliases</i> defines the format of both:</p>
<ul> <li>Blank lines, and lines with a '#' sign in the first column, are skipped.</li> <li>Each line other than a blank line or a line with a leading '#' has to contain four strings separated by any number of blanks or tabs.</li> <li>The first string specifies a source path, the second a submit host, the third an execution host, and the fourth the source path replacement.</li> <li>Both the submit and the execution host entries may consist of only a '*' sign which matches any host.</li>
</ul>
<p>If the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) <br/> <i>-cwd</i> flag is specified (and only if - otherwise the user's home directory on the execution host is selected to execute the job), the path aliasing mechanism is activated, and the files are processed as follows:</p>
<ul> <li>After <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) has retrieved the physical current working directory path, the cluster global path aliasing file is read, if present. The user path aliases file is read afterwards as if it were appended to the global file.</li> <li>Lines not to be skipped are read from the top of the file one by one while the translations specified by those lines are stored if necessary.</li> <li>A translation is stored only if the submit host entry matches the host <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) is executed on and if the source path forms the initial part of either the current working directory or of the source path replacements already stored.</li> <li>As soon as both files are read the stored, path aliasing information is passed along with the submitted job.</li> <li>On the execution host, the aliasing information will be evaluated. The leading part of the current working directory will be replaced by the source-path replacement if the execution-host entry of the path alias matches the executing host. <b>Note:</b> The current working directory string will be changed in this case, and subsequent path aliases must match the replaced working directory path to be applied.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following is a simple example of a path aliasing file resolving problems with inhomogeneous paths if <i><a href="/docs/linux/man/8-automount/">automount</a></i>(8) is used:</p>

<pre>=====================================================
# Path Aliasing File
# src-path   sub-host   exec-host   replacement
/tmp_mnt/    *          *           /
# replaces any occurrence of /tmp_mnt/ by /
# if submitting or executing on any host.
# Thus paths on nfs server and clients are the same
=====================================================
</pre> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/sge_aliases</i>
	global aliases file
<i>$HOME/.sge_aliases</i>	user local aliases file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
