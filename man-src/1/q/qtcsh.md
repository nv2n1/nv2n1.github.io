---

title: "qtcsh(1)"
name: "qtcsh"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qtcsh/"
description: "qtcsh – tcsh with transparent remote execution by use of qrsh"
---

<p>qtcsh – tcsh with transparent remote execution by use of qrsh</p> <h2>SYNTAX</h2>
<p><b>qtcsh</b> [ <b>tcsh options</b> | <b>-ABLR</b> ]</p> <h2>DESCRIPTION</h2>
<p><i>Qtcsh</i> is an extension to the popular <i><a href="/docs/linux/man/1-csh/">csh</a></i>(1) derivative <i>tcsh</i>. It allows the transparent remote execution of commands entered in <i>qtcsh</i> controlled via Grid Engine. <i>Qtcsh</i> can be used as interactive command interpreter as well as for the processing of <i>tcsh</i> shell scripts.</p>
<p>When invoked, <i>qtcsh</i> identifies which commands are to be run remotely and which are not. For this purpose the files &lt;sge_root&gt;/&lt;cell&gt;/common/qtask and ~/.qtask are processed. Each line in these files defines a command that is intended to be run remotely (see <i><a href="/docs/linux/man/5-qtask/">qtask</a></i>(5) for a definition of the file format). The .qtask file in the user's home directory contains the user's remote task specification, while the file in the common directory is maintained by the administrator and defines a cluster-wide default behavior. The contents of the administrator supplied <i><a href="/docs/linux/man/5-qtask/">qtask</a></i>(5) file are completely overridden in case there is an appropriate entry in the users <i><a href="/docs/linux/man/5-qtask/">qtask</a></i>(5) file. This is prevented in case an exclamation mark is prefixed to the command name in the administrators qtask file.</p>
<p><i>Qtcsh</i> always attempts to start the designated tasks remotely via <i>qrsh</i>(1). Exceptions are</p>
<ul> <li>if the user enters such commands via a relative or absolute pathname instead of the stand-alone command name (see <i><a href="/docs/linux/man/5-qtask/">qtask</a></i>(5) for more information);</li> <li>if the environment variable JOB_ID is set and thus <i>qtcsh</i> assumes that execution already happens remotely within a Grid Engine job and thus executes tasks locally. This avoids unwanted recursions but can be overridden by the command-line option <b>-R</b> and the built-in command <i>qrshmode -R</i> (see corresponding descriptions below);</li> <li>if <i>qtcsh</i> cannot establish a connection of Grid Engine during start-up. This allows using <i>qtcsh</i> as a login shell without the danger of being blocked when no Grid Engine service is available.</li>
</ul>
<p><i>Qtcsh</i> can operate in three different modes determining whether</p>
<ul> <li>tasks are executed remotely;</li> <li>immediate or batch execution is requested;</li> <li>status output is verbose or only in case of any errors.</li>
</ul>
<p>These modes either can be controlled by the command-line switches described below during <i>qtcsh</i> invocation or within an executing <i>qtcsh</i> via the built-in command <i>qrshmode</i>, as described in section <b>BUILT-IN COMMANDS</b>.</p> <h2>OPTIONS</h2>
<p>The options listed below are specific to <i>qtcsh</i>. The user is referred to the <i><a href="/docs/linux/man/1-tcsh/">tcsh</a></i>(1) documentation for the explanation of further options.</p>

<dl> 
<dt><b>-A</b></dt> 
<dd>Switches <i>qtcsh</i> into verbose mode, causing diagnostic output in case of remote execution.</dd> 
<dt><b>-B</b></dt> 
<dd>Switches remote task execution into batch mode. Tasks submitted to Grid Engine will be queued if they cannot start immediately. As a consequence, <i>qtcsh</i> may block until the queued task can be started by Grid Engine. While this behavior probably is undesirable during an interactive session, it may be very useful for execution of shell scripts through <i>qtcsh</i>, as it avoids failure of the scripts due to temporarily unavailable resources for particular tasks.</dd> 
<dt><b>-L</b></dt> 
<dd>Switches off the default behavior of remote execution of commands. Causes all commands to be executed locally even if they are contained in one of the <i><a href="/docs/linux/man/5-qtask/">qtask</a></i>(5) files.</dd> 
<dt><b>-R</b></dt> 
<dd>Enforces remote execution of commands even if JOB_ID is set as environment variable.</dd>
</dl> <h2>BUILT-IN COMMANDS</h2>
<p>This section only describes additional shell builtin commands which are not available in standard <i><a href="/docs/linux/man/1-tcsh/">tcsh</a></i>(1).</p>

<dl> 
<dt><b>qrshmode</b> [<b>-ANBILR</b>]</dt> 
<dd>Without options, the current operational mode of <i>qtcsh</i> is displayed. The options have the following effect:  <pre>-A	switch to verbose output mode
-N	switch to non-verbose output mode
-B	switch to batch execution mode
-I	switch to immediate execution mode
-L	always execute commands locally
-R	execute configured commands remotely</pre>  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qtcsh</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd> 
<dt><b>JOB_ID</b></dt> 
<dd>If set when starting <i>qtcsh</i> the local operation mode is activated implicitly as if the <b>-L</b> option was specified.</dd>
</dl> <h2>FILES</h2>
<pre><i>~/.qtask</i>	user qtask file.
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/qtask</i>
	cluster qtask file.</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i>qrsh</i>(1), <i><a href="/docs/linux/man/5-qtask/">qtask</a></i>(5) as well as <i><a href="/docs/linux/man/1-tcsh/">tcsh</a></i>(1).</p> <h2>COPYRIGHT</h2>
<p><i>Qtcsh</i> is an adaptation of <i>tcsh</i> which is copyrighted by The Regents of the University of California.</p>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) and the information provided in &lt;sge_root&gt;/doc/LICENCES for a statement of further rights and permissions.</p>
