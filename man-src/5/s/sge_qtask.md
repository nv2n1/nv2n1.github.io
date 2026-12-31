---
title: "sge_qtask(5)"
name: "sge_qtask"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_qtask/"
description: "qtask – file format of the qtask file."
---

<p>qtask – file format of the qtask file.</p> <h2>DESCRIPTION</h2>
<p>A <i>qtask</i> file defines which commands are submitted to Grid Engine for remote execution by <i><a href="/docs/linux/man/1-qtcsh/">qtcsh</a></i>(1). The <i>qtask</i> file optionally may contain <i>qrsh</i>(1) command-line parameters. These parameters are passed to the <i>qrsh</i>(1) command being used by <i>qtcsh</i> to submit the commands.</p>
<p>Both a cluster global <i>qtask</i> file defining cluster wide defaults, and a user specific <i>qtask</i> file eventually overriding and enhancing those definitions, are supported. The cluster global file resides at &lt;sge_root&gt;/&lt;cell/common/qtask, while the user specific file can be found at ~/.qtask. An exclamation mark preceding command definitions in the cluster global file can be used by the administrator to deny overriding of such commands by users.</p> <h2>FORMAT</h2>
<p>The overall format of the <i>qtask</i> file is that of a tabulated list. Each line starting with a '#' character is a comment line. Each non-comment line defines a command to be started remotely.</p>
<p>Definition starts with the command name that must match exactly the name as typed in a <i><a href="/docs/linux/man/1-qtcsh/">qtcsh</a></i>(1) command-line. Pathnames are not allowed in <i>qtask</i> files. Hence absolute or relative pathnames in <i><a href="/docs/linux/man/1-qtcsh/">qtcsh</a></i>(1) command-lines always lead to local execution, even if the command itself is the same as defined in the <i>qtask</i> file.</p>
<p>The command name can be followed by an arbitrary number of <i>qrsh</i>(1) option arguments which are passed on to <i>qrsh</i>(1) by <i><a href="/docs/linux/man/1-qtcsh/">qtcsh</a></i>(1).</p>
<p>An exclamation mark prefixing the command in the cluster global <i>qtask</i> file prevents overriding by the user supplied <i>qtask</i> file.</p> <h2>EXAMPLES</h2>
<p>The following <i>qtask</i> file</p>
 <pre>firefox -l a=sol-sparc64 -v DISPLAY=myhost:0
grep -l h=filesurfer
verilog -l veri_lic=1</pre> 
<p>designates the applications firefox, grep and verilog for interactive remote execution through Grid Engine. Firefox is requested to run only on Solaris64 architectures with the DISPLAY environment variable set to 'myhost:0', grep only runs on the host named 'filesurfer', and verilog requests availability of a verilog license in order to get executed remotely.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qtcsh/">qtcsh</a></i>(1), <i>qrsh</i>(1).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
