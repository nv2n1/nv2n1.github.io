---

title: "sge_intro(1)"
name: "sge_intro"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sge_intro/"
description: "sge_intro – Grid Engine, a facility for executing jobs on remote machines"
---

<p>sge_intro – Grid Engine, a facility for executing jobs on remote machines</p> <h2>DESCRIPTION</h2>
<p>Grid Engine is a facility for executing Unix-like batch jobs (shell scripts or binaries) on a pool of cooperating CPUs. Jobs are queued and executed remotely according to defined policies. The CPUs may be in desktop systems, with jobs run on them at times when they would otherwise be idle or only lightly loaded. The work load may be distributed according to the (generalized) load situation of each machine and the resource requirements of the jobs.</p>
<p>User level checkpointing programs are supported and a transparent checkpointing mechanism is provided (see <i><a href="/docs/linux/man/1-sge_ckpt/">sge_ckpt</a></i>(1)). Checkpointing jobs migrate from system to system without user intervention on load demand. In addition to simple batch jobs, interactive jobs and parallel jobs can also be submitted to Grid Engine.</p> <h2>USER INTERFACE</h2>
<p>The Grid Engine user interface consists of several programs which are described separately.</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-qacct/">qacct</a></i>(1)</dt> 
<dd><i>qacct</i> extracts arbitrary accounting information from the cluster logfile.</dd> 
<dt><i><a href="/docs/linux/man/1-qalter/">qalter</a></i>(1)</dt> 
<dd><i>qalter</i> changes the characteristics of already submitted jobs.</dd> 
<dt><i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1)</dt> 
<dd><i>qconf</i> provides the user interface for configuring, modifying, deleting and querying queues and the cluster configuration.</dd> 
<dt><i><a href="/docs/linux/man/1-qdel/">qdel</a></i>(1)</dt> 
<dd><i>qdel</i> provides the means for a user/operator/manager to cancel jobs.</dd> 
<dt><i><a href="/docs/linux/man/1-qevent/">qevent</a></i>(1)</dt> 
<dd><i>qevent</i> provides a means of watching Grid Engine events and acting on jobs finishing.</dd> 
<dt><i><a href="/docs/linux/man/1-qhold/">qhold</a></i>(1)</dt> 
<dd><i>qhold</i> holds back submitted jobs from execution.</dd> 
<dt><i><a href="/docs/linux/man/1-qhost/">qhost</a></i>(1)</dt> 
<dd><i>qhost</i> displays status information about Grid Engine execution hosts.</dd> 
<dt><i>qlogin</i>(1)</dt> 
<dd><i>qlogin</i> initiates a telnet or similar login session with automatic selection of a suitable host.</dd> 
<dt><i><a href="/docs/linux/man/1-qmake/">qmake</a></i>(1)</dt> 
<dd><i>qmake</i> is a replacement for the standard Unix <i>make</i> facility. It extends make with an ability to distribute independent make steps across a cluster of suitable machines.</dd> 
<dt><i><a href="/docs/linux/man/1-qmod/">qmod</a></i>(1)</dt> 
<dd><i>qmod</i> allows the owner(s) of a queue to suspend and enable queues, e.g. all queues associated with his machine (all currently active processes in this queue are also signaled) or to suspend and enable jobs executing in the queues.</dd> 
<dt><i><a href="/docs/linux/man/1-qmon/">qmon</a></i>(1)</dt> 
<dd><i>qmon</i> provides a Motif command interface to all Grid Engine functions. The status of all, or a private selection of, the configured queues is displayed on-line by changing colors at corresponding queue icons.</dd> 
<dt><i><a href="/docs/linux/man/1-qping/">qping</a></i>(1)</dt> 
<dd><i>qping</i> can be used to check the status of Grid Engine daemons.</dd> 
<dt><i><a href="/docs/linux/man/1-qquota/">qquota</a></i>(1)</dt> 
<dd><i>qquota</i> provides a status listing of all currently used resource quotas (see <i><a href="/docs/linux/man/5-sge_resource_quota/">sge_resource_quota</a></i>(5)).</dd> 
<dt><i>qresub</i>(1)</dt> 
<dd><i>qresub</i> creates new jobs by copying currently running or pending jobs.</dd> 
<dt><i><a href="/docs/linux/man/1-qrls/">qrls</a></i>(1)</dt> 
<dd><i>qrls</i> releases holds from jobs previously assigned to them e.g. via <i><a href="/docs/linux/man/1-qhold/">qhold</a></i>(1) (see above).</dd> 
<dt><i><a href="/docs/linux/man/1-qrdel/">qrdel</a></i>(1)</dt> 
<dd><i>qrdel</i> provides the means to cancel advance reservations.</dd> 
<dt><i>qrsh</i>(1)</dt> 
<dd><i>qrsh</i> can be used for various purposes such as providing remote execution of interactive applications via Grid Engine comparable to the standard Unix facility rsh, to allow for the submission of batch jobs which, upon execution, support terminal I/O (standard/error output and standard input) and terminal control, to provide a batch job submission client which remains active until the job has finished or to allow for the Grid Engine-controlled remote execution of the tasks of parallel jobs.</dd> 
<dt><i><a href="/docs/linux/man/1-qrstat/">qrstat</a></i>(1)</dt> 
<dd><i>qrstat</i> provides a status listing of all advance reservations in the cluster.</dd> 
<dt><i><a href="/docs/linux/man/1-qrsub/">qrsub</a></i>(1)</dt> 
<dd><i>qrsub</i> is the user interface for submitting an advance reservation to Grid Engine.</dd> 
<dt><i><a href="/docs/linux/man/1-qselect/">qselect</a></i>(1)</dt> 
<dd><i>qselect</i> prints a list of queue names corresponding to specified selection criteria. The output of <i>qselect</i> is usually fed into other Grid Engine commands to apply actions on a selected set of queues.</dd> 
<dt><i>qsh</i>(1)</dt> 
<dd><i>qsh</i> opens an interactive shell (in an <i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1)) on a low loaded host. Any kind of interactive job can be run in this shell.</dd> 
<dt><i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1)</dt> 
<dd><i>qstat</i> provides a status listing of all jobs and queues associated with the cluster.</dd> 
<dt><i><a href="/docs/linux/man/1-qtcsh/">qtcsh</a></i>(1)</dt> 
<dd><i>qtcsh</i> is a fully compatible replacement for the widely known and used Unix C-Shell (<i>csh</i>) derivative <i>tcsh</i>. It provides a command-shell with the extension of transparently distributing execution of designated applications to suitable and lightly loaded hosts via Grid Engine.</dd> 
<dt><i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1)</dt> 
<dd><i>qsub</i> is the user interface for submitting a job to Grid Engine.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_ckpt/">sge_ckpt</a></i>(1), <i><a href="/docs/linux/man/1-qacct/">qacct</a></i>(1), <i><a href="/docs/linux/man/1-qalter/">qalter</a></i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/1-qdel/">qdel</a></i>(1), <i><a href="/docs/linux/man/1-qhold/">qhold</a></i>(1), <i><a href="/docs/linux/man/1-qhost/">qhost</a></i>(1), <i>qlogin</i>(1), <i><a href="/docs/linux/man/1-qmake/">qmake</a></i>(1), <i><a href="/docs/linux/man/1-qmod/">qmod</a></i>(1), <i><a href="/docs/linux/man/1-qmon/">qmon</a></i>(1), <i>qresub</i>(1), <i><a href="/docs/linux/man/1-qrls/">qrls</a></i>(1), <i>qrsh</i>(1), <i><a href="/docs/linux/man/1-qselect/">qselect</a></i>(1), <i>qsh</i>(1), <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/1-qtcsh/">qtcsh</a></i>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright: 2008 by Sun Microsystems, Inc. Parts of the manual page texts are Copyright 2011 Univa Corporation, and various dates by other contributors. The manual pages are licensed under the Sun Industry Standards Source License, like the source, except where noted in some files by other contributors, which are under other free licences noted in their source.</p>
