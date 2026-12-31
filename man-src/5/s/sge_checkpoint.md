---
title: "sge_checkpoint(5)"
name: "sge_checkpoint"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_checkpoint/"
description: "checkpoint – Grid Engine checkpointing environment configuration file format"
---

<p>checkpoint – Grid Engine checkpointing environment configuration file format</p> <h2>DESCRIPTION</h2>
<p>Checkpointing is a facility to save the complete status of an executing program or job and to restore and restart from this so-called checkpoint at a later point of time if the original program or job was halted, e.g. through a system crash.</p>
<p>Grid Engine provides various levels of checkpointing support (see <i><a href="/docs/linux/man/1-sge_ckpt/">sge_ckpt</a></i>(1)). The checkpointing environment described here is a means to configure the different types of checkpointing in use for your Grid Engine cluster or parts thereof. For that purpose you can define the operations which have to be executed in initiating a checkpoint generation, a migration of a checkpoint to another host, or a restart of a checkpointed application.</p>
<p>Supporting different operating systems may easily force Grid Engine to introduce operating system dependencies for the configuration of the checkpointing configuration file and updates of the supported operating system versions may lead to frequently changing implementation details. Please refer to the &lt;sge_root&gt;/ckpt directory for more information.</p>
<p>Please use the <i>-ackpt</i>, <i>-dckpt</i>, <i>-mckpt</i> or <i>-sckpt</i> options to the <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) command to manipulate checkpointing environments from the command-line or use the corresponding <i><a href="/docs/linux/man/1-qmon/">qmon</a></i>(1) dialogue for X-Windows based interactive configuration.</p>
<p>Note, Grid Engine allows backslashes (\) be used to escape newline characters. The backslash and the newline are replaced with a space character before any interpretation.</p> <h2>FORMAT</h2>
<p>The format of a <i>checkpoint</i> file is defined as follows:</p> <h3><b>ckpt_name</b></h3>
<p>The name of the checkpointing environment in the format for <i>ckpt_name</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5). To be used in the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) <b>-ckpt</b> switch or for the <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) options mentioned above.</p> <h3><b>interface</b></h3>
<p>The type of checkpointing to be used. Currently, the following types are valid:</p>
<dl> 
<dt><i>hibernator</i></dt> 
<dd>The Hibernator kernel level checkpointing is interfaced.</dd> 
<dt><i>cpr</i></dt> 
<dd>The SGI kernel level checkpointing is used.</dd> 
<dt><i>transparent</i></dt> 
<dd>Grid Engine assumes that the jobs submitted with reference to this checkpointing interface use a checkpointing library such as provided by the free package <i>Condor</i>.</dd> 
<dt><i>userdefined</i></dt> 
<dd>Grid Engine assumes that the jobs submitted with reference to this checkpointing interface perform their private checkpointing method.</dd> 
<dt><i>application-level</i></dt> 
<dd>Uses all of the interface commands configured in the checkpointing object like in the case of one of the kernel level checkpointing interfaces (<i>cpr</i>, etc.) except for the <b>restart_command</b> (see below), which is not used (even if it is configured) but the job script is invoked in case of a restart instead.</dd>
</dl> <h3><b>ckpt_command</b></h3>
<p>A command-line type command string to be executed by Grid Engine in order to initiate a checkpoint. The following pseudo-variables are available to be substituted in the value:</p>
<dl> 
<dt><b>$host</b></dt> 
<dd>The name of the host on which the command is executed.</dd> 
<dt><b>$ja_task_id</b></dt> 
<dd>The array job task index (0 if not an array job).</dd> 
<dt><b>$job_owner</b></dt> 
<dd>The user name of the job owner.</dd> 
<dt><b>$job_id</b></dt> 
<dd>Grid Engine's unique job identification number.</dd> 
<dt><b>$job_name</b></dt> 
<dd>The name of the job.</dd> 
<dt><b>$queue</b></dt> 
<dd>The cluster queue name of the master queue instance, on which the command is started.</dd> 
<dt><b>$job_pid</b></dt> 
<dd>The process id of the job/task to checkpoint.</dd> 
<dt><b>$ckpt_dir</b></dt> 
<dd>See <b>ckpt_dir</b> below.</dd> 
<dt><b>$ckpt_signal</b></dt> 
<dd>See <b>signal</b> below.</dd> 
<dt><b>$sge_cell</b></dt> 
<dd>The SGE_CELL environment variable (useful for locating files).</dd> 
<dt><b>$sge_root</b></dt> 
<dd>The SGE_ROOT environment variable (useful for locating files).</dd>
</dl> <h3><b>migr_command</b></h3>
<p>A command-line type command string to be executed by Grid Engine during a migration of a checkpointing job from one host to another. The same pseudo-variables are available as for <b>ckpt_command</b>. Note that the command is expected to create a checkpoint itself - the checkpointing command isn't called automatically on migration.</p> <h3><b>restart_command</b></h3>
<p>A command-line type command string to be executed by Grid Engine when restarting a previously checkpointed application. The same pseudo-variables are available as for <b>ckpt_command</b>.</p> <h3><b>clean_command</b></h3>
<p>A command-line type command string to be executed by Grid Engine in order to cleanup after a checkpointed application has finished. The same pseudo-variables are available as for <b>ckpt_command</b>.</p> <h3><b>ckpt_dir</b></h3>
<p>A file system location to which checkpoints of potentially considerable size should be stored.</p> <h3><b>signal</b></h3>
<p>A Unix signal to be sent to a job by Grid Engine to initiate checkpoint generation. The value for this field can either be a symbolic name from the list produced by the <i>-l</i> option of the <i><a href="/docs/linux/man/1-kill/">kill</a></i>(1) command or an integer number which must be a valid signal on the systems used for checkpointing.</p> <h3><b>when</b></h3>
<p>The points of time when checkpoints are expected to be generated. Valid values for this parameter are composed from the letters <i>s</i>, <i>m</i>, <i>x</i>, <i>r</i>, and any combinations thereof without any separating character in between. The same letters are allowed for the <i>-c</i> option of the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) command which will overwrite the definitions in the checkpointing environment used. The meaning of the letters is as follows:</p>
<dl> 
<dt><i>s</i></dt> 
<dd>A job is checkpointed, aborted and, if possible, migrated if the corresponding <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) is shut down on the job's host. This operation is handled by the specified <b>migr_command</b>.</dd> 
<dt><i>m</i></dt> 
<dd>checkpoints are generated periodically at the <i>min_cpu_interval</i> interval defined by the queue (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5)) in which a job executes.</dd> 
<dt><i>x</i></dt> 
<dd>A job is checkpointed, aborted and, if possible, migrated as soon as the job gets suspended (manually as well as automatically). This operation is handled by the specified <b>migr_command</b>.</dd> 
<dt><i>r</i></dt> 
<dd>A job will be rescheduled (not checkpointed) when the host on which the job currently runs goes into the &quot;unknown&quot; state and the time interval <i>reschedule_unknown</i> (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)) defined in the global/local cluster configuration is exceeded.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>SGE_BINDING</b> and <b>SGE_CKPT_DIR</b> may be specified on job submission. See <i><a href="/docs/linux/man/1-submit/">submit</a></i>(1).</p> <h2>RESTRICTIONS</h2>
<p><b>Note</b> that the functionality of any checkpointing, migration or restart procedures provided by default with the Grid Engine distribution, as well as the way how they are invoked in the <i>ckpt_command</i>, <i>migr_command</i> or <i>restart_command</i> parameters of any default checkpointing environments, should not be changed; otherwise the functionality remains the full responsibility of the administrator configuring the checkpointing environment. Grid Engine will just invoke these procedures and evaluate their exit status. If the procedures do not perform their tasks properly, or are not invoked in a proper fashion, the checkpointing mechanism may behave unexpectedly; Grid Engine has no means to detect this - all exit codes are treated as successful operation except for the case of kernel checkpointing.</p>
<p>See also the restrictions in <i><a href="/docs/linux/man/5-sge_ckpt/">sge_ckpt</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-sge_ckpt/">sge_ckpt</a></i>(5), <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/1-qmod/">qmod</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
