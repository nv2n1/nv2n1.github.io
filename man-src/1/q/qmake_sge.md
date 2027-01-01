---
title: "qmake_sge(1)"
name: "qmake_sge"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmake_sge/"
description: "qmake – distributed parallel make, scheduling by Grid Engine."
---

<p>qmake – distributed parallel make, scheduling by Grid Engine.</p> <h2>SYNTAX</h2>
<p><b>qmake</b> [<i>options</i>] -- [<i>gmake options</i>]</p> <h2>DESCRIPTION</h2>
<p><i>Qmake</i> is a parallel, distributed <i><a href="/docs/linux/man/1-make/">make</a></i>(1) utility. Scheduling of the parallel <i>make</i> tasks is done by Grid Engine. It is based on GNU make, version 3.82 (&quot;<i>gmake</i>). Both Grid Engine and GNU make command line options can be specified. They are separated by &quot;--&quot;.</p>
<p>All Grid Engine options valid with <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) or <i>qrsh</i>(1) can be specified with <i>qmake</i>. See <i><a href="/docs/linux/man/1-submit/">submit</a></i>(1) for a description of all Grid Engine command line options. The GNU Make manual (via <i>info</i>) or the <i><a href="/docs/linux/man/1-make/">make</a></i>(1) manual page describes the <i>gmake</i> command line syntax.</p>
<p>The syntax of <i>qmake</i> makefiles corresponds to <i>gmake</i> and is described in the &quot;GNU Make Manual&quot;.</p>
<p>A typical qmake call will use the Grid Engine command line options <b>-cwd</b> to have a scheduled make started in the current working directory on the execution host, <b>-v PATH</b> if the Grid Engine environment is not set up in the user's <i>.cshrc</i> Or <i>.profile</i> shell resource file, and also request slots in a parallel environment (see <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5)).</p>
<p>If no resource request (Grid Engine command line option <b>-l</b>) is specified, <i>qmake</i> will use the environment variable SGE_ARCH to request the same architecture as the submit host for task execution. If SGE_ARCH is set, the architecture specified in SGE_ARCH will be requested by inserting the option <b>-l arch=$SGE_ARCH</b> into the command line options. If SGE_ARCH is not set, the make tasks can be executed on any available architecture. As this is critical for typical make (compile) jobs, a warning will be output.</p>
<p><i>qmake</i> has two different modes for allocating Grid Engine resources for the parallel execution of tasks:</p>
<dl> 
<dt>1.</dt> 
<dd>Allocation of resources using a parallel environment. If the <b>-pe</b> option is used on the qmake command line, a parallel job is scheduled by Grid Engine. The make rules are executed as tasks within this parallel job.</dd> 
<dt>2.</dt> 
<dd>Dynamic allocation of resources. If no parallel environment is requested when submitting a qmake job, each make rule will generate an individual Grid Engine qrsh job. All resource requests given to <i>qmake</i> will be inherited by the jobs processing the make rules.</dd>
</dl>
<p>In dynamic allocation mode, additional resource requests for individual rules can be specified by preceding the rule by the definition of an environment variable SGE_RREQ. The rule then takes the form</p>
<p>SGE_RREQ=&quot;<i>request</i>&quot; <i>rule</i></p><p>e.g.</p><p>SGE_RREQ=&quot;-l lic=1&quot; cc -c ...</p><p>If such makefile rules are executed in a make utility other than <i>qmake</i>, the environment variable SGE_RREQ will be set in the environment established for the rule's execution - presumably without any effect.</p><h2>EXAMPLES</h2> <pre>qmake -cwd -v PATH -pe compiling 1-10 --</pre> 
<p>will request between 1 and 10 slots in parallel environment &quot;compiling&quot;. If the SGE_ARCH environment variable is set to the machine architecture, a resource request will be inserted into the qmake command line to start the qmake job on the same architecture as the submit host. The <i>make</i> tasks will inherit the complete environment of the calling shell, and as as many parallel tasks will execute as slots have been granted by Grid Engine.</p>
 <pre>qmake -l arch=sol-sparc -cwd -v PATH -- -j 4</pre> 
<p>will submit each make rule as an individual qrsh job. A maximum of 4 tasks will be processed in parallel. The qmake job will be started on a machine of architecture sol-sparc. This resource request will also be inherited by the make tasks, i.e. all jobs created for the execution of make tasks will request the architecture sol-sparc.</p>
<p>If the following Makefile is submitted with the above command line, additional resource requests will be made for individual rules: For the compile and link rules, compiler licenses (comp) and linker licenses (link) will be requested, in addition to the resource request made for the whole job (-l arch=sol-sparc) on the command line.</p>
 <pre>all: test
clean:
	rm -f test main.o functions.o
test: main.o functions.o
	SGE_RREQ=&quot;-l link=1&quot; ld -o test main.o functions.o
main.o: main.c
	SGE_RREQ=&quot;-l comp=1&quot; cc -c -DALIASPATH=
functions.o: functions.c
	SGE_RREQ=&quot;-l comp=1&quot; cc -c -DALIASPATH=</pre> 
<p>The command line</p> <pre>qmake -cwd -v PATH -l arch=sol-sparc64 -pe make 3 --</pre> 
<p>will request 3 parallel <i>make</i> tasks to be executed on hosts of architecture &quot;sol-sparc64&quot;. The submit may be done on a host of any architecture.</p>
<p>The shell script</p>
 <pre>#!/bin/sh
qmake -inherit --</pre> 
<p>can be submitted by</p>
 <pre>qsub -cwd -v PATH -pe make 1-10 [further sge options] &lt;script&gt;</pre> 
<p><i>Qmake</i> will inherit the resources granted for the job submitted above under parallel environment &quot;make&quot;.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qmake</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_ARCH</b></dt> 
<dd>The architecture of the submit host. If this variable is set in the submission environment, qmake will request the given architecture for job execution (see DESCRIPTION above).</dd>
</dl> <h2>KNOWN PROBLEMS</h2> <h3>Slow NFS server</h3>
<p>Very low file server performance may lead to problems on dependent files.</p>
<p>Example: Host a compiles a.c to a.o, host b compiles b.c to b.o, host c shall link program c from a.o and b.o. In case of very bad NFS performance, host c might not yet see files a.o and b.o.</p> <h3>Multiple commands in one rule</h3>
<p>If multiple commands are executed in one rule, the makefile has to ensure that they are handled as one command line.</p>
<p>Example:</p>
 <pre>libx.a:</pre> <pre>cc -c x.c
ar ru libx.a x.o</pre> 
<p>Building libx.a will fail if the commands are executed in parallel (and possibly on different hosts). Write the following instead:</p>
 <pre>libx.a:</pre> <pre>cc -c x.c ; ar ru libx.a x.o</pre> 
<p>or</p>
 <pre>libx.a:</pre> <pre>cc -c x.c ; \
ar ru libx.a x.o</pre>  <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-submit/">submit</a></i>(1), <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5), as well as <i><a href="/docs/linux/man/1-make/">make</a></i>(1) (GNU make manpage) and <i>The</i>GNU<i>Make</i>Manual via <i><a href="/docs/linux/man/1-info/">info</a></i>(1).</p> <h2>COPYRIGHT</h2>
<p><i>Qmake</i> Is based on GNU Make (<i>gmake</i>), which is copyright by the Free Software Foundation, Inc., Boston, MA, and is protected by the GNU General Public License. <br/> See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) and the information provided in <i>&lt;sge_root&gt;/doc/LICENCES</i> for a statement of further rights and permissions.</p>
