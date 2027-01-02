---
title: "lamssi_cr(7)"
name: "lamssi_cr"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lamssi_cr/"
description: "lamssi_checkpoint_restart – overview of LAM's MPI checkpoint / restart SSI modules"
---

<p>lamssi_checkpoint_restart – overview of LAM's MPI checkpoint / restart SSI modules</p> <h2>DESCRIPTION</h2>
<p>The &quot;kind&quot; for checkpoint / restart SSI modules is &quot;cr&quot;. Specifically, the string &quot;cr&quot; (without the quotes) is the prefix that should be used with the <i>mpirun</i> command line with the <i>-ssi</i> switch. For example:</p>
<dl> 
<dt>mpirun -ssi cr blcr C my_mpi_program</dt> 

</dl>
<p>LAM/MPI can involuntarily checkpoint and restart parallel MPI jobs. Doing so requires that LAM/MPI was compiled with thread support and that back-end checkpointing systems are available at run-time. MPI jobs will have to run with at least MPI_THREAD_SERIALIZED support. If a job elects to run with checkpoint/restart support and an available cr module is found, the job's thread level will automatically be promoted to MPI_THREAD_SERIALIZED. See the User's Guide for more details.</p> <h3>Checkpoint Phases</h3>
<p>LAM defines three phases for checkpoint / restart support in each MPI process:</p>
<dl> 
<dt>Checkpoint.</dt> 
<dd>When the checkpoint request arrives, before the actual checkpoint occurs.</dd> 
<dt>Continue.</dt> 
<dd>After a checkpoint has successfully completed, in the same process as the checkpoint was invoked in.</dd> 
<dt>Restart</dt> 
<dd>After a checkpoint has successfully completed, in a new / restarted process.</dd>
</dl>
<p>The Continue and Restart phases are identical except for the process in which they are invoked -- the Continue phase is invoked in the same process as the Checkpoint phase was invoked. The Restart phase is only invoked in newly restarted processes.</p> <h2>AVAILABLE MODULES</h2>
<p>LAM currently has two cr modules: <i>blcr</i> and <i>self</i>. In order for an MPI job to be able to be checkpointed and restarted, all of its MPI SSI modules must support checkpoint/restart. Currently, this means using the <i>crtcp</i> RPI module or the <i>gm</i> RPI module when compiled with <i>gm_get()</i> support (see the User's Guide for more details).</p> <h3>blcr CR Module</h3>
<p>The Berkeley Lab Checkpoint/Restart (BLCR) single-node checkpointer is a software system from Lawrence Berkeley Labs. See the project web page for more details: <i>http://www.nersc.gov/research/ftg/checkpoint/</i>.</p>
<p>The <i>blcr</i> module has one SSI parameter:</p>
<dl> 
<dt>cr_blcr_priority</dt> 
<dd><i>blcr</i>'s default priority is 50.</dd>
</dl> <h3>self CR Module</h3>
<p>The <i>self</i> module, when used with checkpoint/restart SSI modules, will invoke the user-defined functions to save and restore checkpoints. It is simply a mechanism for user-defined functions to be invoked at LAM's Checkpoint, Continue, and Restart phases. Hence, the only data that is saved during the checkpoint is what is written in the user's checkpoint function. No MPI library state is saved at all.</p>
<p>As such, the model for the <i>self</i> module is slightly different than, for example, the <i>blcr</i> module. Specifically, the Restart function is not invoked in the same process image of the process that was checkpointed. The Restart phase is invoked during <b>MPI_INIT</b> of a new instance of the application (i.e., it starts over from main()).</p>
<p>Multiple SSI parameters are available:</p>
<dl> 
<dt>cr_self_user_prefix</dt> 
<dd>Specify a string prefix for the name of the checkpoint, continue, and restart functions that should be invoked by LAM. That is, specifying &quot;-ssi cr_self_user_prefix foo&quot; means that LAM expects to find three functions at run-time: int foo_checkpoint(), int foo_continue(), and int foo_restart(). This is a convenience parameter that can be used instead of the three parameters listed below.</dd> 
<dt>cr_self_user_checkpoint</dt> 
<dd>Name of the user function to invoke during the Checkpoint phase.</dd> 
<dt>cr_self_user_continue</dt> 
<dd>Name of the user function to invoke during the Continue phase.</dd> 
<dt>cr_self_user_restart</dt> 
<dd>Name of the user function to invoke during the Restart phase.</dd>
</dl>
<p>If none of these parameters are specified and the <i>self</i> module is selected, it will use the default prefix <i>lam_cr_self</i></p>
<p>Finally, the usual priority SSI parameter is also available:</p>
<dl> 
<dt>cr_self_priority</dt> 
<dd><i>self</i>'s default priority is 25.</dd>
</dl> <h2>SEE ALSO</h2>
<p>lamssi(7), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), LAM User's Guide</p>
