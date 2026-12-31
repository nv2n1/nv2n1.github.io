---

title: "condor_drain(1)"
name: "condor_drain"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_drain/"
description: "Control draining of an execute machine"
---

<p>condor_drain – HTCondor Manual</p>
<p>Control draining of an execute machine</p>
 <h2>SYNOPSIS</h2>
<p>condor_drain [-help ]</p><p>condor_drain [-debug ] [-pool pool-name] [-graceful | -quick | -fast] [-reason reason-text] [-resume-on-completion | -restart-on-completion | -reconfig-on-completion | -exit-on-completion] [-check expr] [-start expr] machine-name</p><p>condor_drain [-debug ] [-pool pool-name] -cancel [-request-id id] machine-name</p><h2>DESCRIPTION</h2>
<p><i>condor_drain</i> is an administrative command used to control the draining of all slots on an execute machine. When a machine is draining, it will not accept any new jobs unless the <b>-start</b> expression specifies otherwise. Which machine to drain is specified by the argument <i>machine-name</i>, and will be the same as the machine ClassAd attribute <b>Machine</b>.</p>
<p>How currently running jobs are treated depends on the draining schedule that is chosen with a command-line option:</p> <dl> 
<dt><b>-graceful</b></dt> 
<dd>Initiate a graceful eviction of the job. This means all promises that have been made to the job are honored, including <b>MaxJobRetirementTime</b>. The eviction of jobs is coordinated to reduce idle time. This means that if one slot has a job with a long retirement time and the other slots have jobs with shorter retirement times, the effective retirement time for all of the jobs is the longer one. If no draining schedule is specified, <b>-graceful</b> is chosen by default.</dd> 
<dt><b>-quick</b></dt> 
<dd><b>MaxJobRetirementTime</b> is not honored. Eviction of jobs is immediately initiated. Jobs are given time to shut down according to the usual policy, that is, given by MachineMaxVacateTime &lt;href=&quot;../admin-manual/configuration/startd.html#MachineMaxVacateTime&quot;&gt;.</dd> 
<dt><b>-fast</b></dt> 
<dd>Jobs are immediately hard-killed, with no chance to gracefully shut down.</dd>
</dl>
<p>If you specify <b>-graceful</b>, you may also specify <b>-start</b>. On a gracefully-draining machine, some jobs may finish retiring before others. By default, the resources used by the newly-retired jobs do not become available for use by other jobs until the machine exits the draining state (see below). The <b>-start</b> expression you supply replaces the draining machine's normal START &lt;href=&quot;../admin-manual/configuration/startd.html#START&quot;&gt; expression for the duration of the draining state, potentially making those resources available. See the admin-manual/ep-policy-configuration:*condor_startd* Policy Configuration section for more information.</p>
<p>Once draining is complete, the machine will enter the Drained/Idle state. To resume normal operation (negotiation) at that time or any previous time during draining, the <b>-cancel</b> option may be used. The <b>-resume-on-completion</b> option results in automatic resumption of normal operation once draining has completed, and may be used when initiating draining. This is useful for forcing a machine with a partitionable slots to join all of the resources back together into one machine, facilitating de-fragmentation and whole machine negotiation.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print the request ID assigned to the drain request after it is submitted. The request ID can later be passed to <b>-cancel</b> via <b>-request-id</b> to cancel a specific draining request.</dd> 
<dt><b>-pool</b> <i>pool-name</i></dt> 
<dd>Specify an alternate HTCondor pool, if the default one is not desired.</dd> 
<dt><b>-graceful</b></dt> 
<dd>(the default) Honor the maximum vacate and retirement time policy.</dd> 
<dt><b>-quick</b></dt> 
<dd>Honor the maximum vacate time, but not the retirement time policy.</dd> 
<dt><b>-fast</b></dt> 
<dd>Honor neither the maximum vacate time policy nor the retirement time policy.</dd> 
<dt><b>-reason</b> <i>reason-text</i></dt> 
<dd>Set the drain reason to <i>reason-text</i>. While the <i>condor_startd</i> is draining it will advertise the given reason. If this option is not used the reason defaults to the name of the user that started the drain.</dd> 
<dt><b>-resume-on-completion</b></dt> 
<dd>When done draining, resume normal operation, such that potentially the whole machine could be claimed.</dd> 
<dt><b>-restart-on-completion</b></dt> 
<dd>When done draining, restart the <i>condor_startd</i> daemon so that configuration changes will take effect.</dd> 
<dt><b>-reconfig-on-completion</b></dt> 
<dd>When done draining, reconfig and then resume normal operation. A reconfig will not change the resources assigned to slots, but most other configuration changes will be applied, including changes to the START &lt;href=&quot;../admin-manual/configuration/startd.html#START&quot;&gt; expression and to offline GPUs and universes.</dd> 
<dt><b>-exit-on-completion</b></dt> 
<dd>When done draining, shut down the <i>condor_startd</i> daemon and tell the <i>condor_master</i> not to restart it automatically.</dd> 
<dt><b>-check</b> <i>expr</i></dt> 
<dd>Abort draining, if <b>expr</b> is not true for all slots to be drained.</dd> 
<dt><b>-start</b> <i>expr</i></dt> 
<dd>The START &lt;href=&quot;../admin-manual/configuration/startd.html#START&quot;&gt; expression to use while the machine is draining. You can't reference the machine's existing START &lt;href=&quot;../admin-manual/configuration/startd.html#START&quot;&gt; expression.</dd> 
<dt><b>-cancel</b></dt> 
<dd>Cancel a prior draining request, to permit the <i>condor_negotiator</i> to use the machine again.</dd> 
<dt><b>-request-id</b> <i>id</i></dt> 
<dd>Specify a specific draining request to cancel, where <i>id</i> is given by the DrainingRequestId &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#DrainingRequestId&quot;&gt; machine ClassAd attribute.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_drain</i> will exit with a non-zero status value if it fails and zero status if it succeeds.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
