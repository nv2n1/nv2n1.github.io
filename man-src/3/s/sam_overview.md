---
title: "sam_overview(3)"
name: "sam_overview"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_overview/"
description: "sam_overview – Overview of the Simple Availability Manager"
---

<p>sam_overview – Overview of the Simple Availability Manager</p>
 <h2>OVERVIEW</h2>
<p>The SAM library provide a tool to check the health of an application. The main purpose of SAM is to restart a local process when it fails to respond to a healthcheck request in a configured time interval.</p>

<p>During <b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a>(3)</b>, a duplicate copy of the process is created using the <b><a href="/docs/linux/man/3-fork/">fork</a>(3)</b> system call. This duplicate process copy contains the logic for executing the SAM server. The SAM server is responsible for requesting healthchecks from the active process, and controlling the lifecycle of the active process when it fails. If the active process fails to respond to the healthcheck request sent by the SAM server, it will be sent a user configurable signal (default SIGTERM) to request shutdown of the application. After a configured time interval, the process will be forcibly killed by being sent a SIGKILL signal. Once the active process terminates, the SAM server will create a new active process.</p>

<p>The Simple Availability Manager is meant to be used in conjunction with the cpg service. Used together, it is possible to restart a cpg process that fails healthchecking during operation.</p>

<p>The main features of SAM include:</p>
 <ul> <li>A configurable recovery policy.</li> <li>A configurable time interval for health check operations.</li> <li>A notification via signal before recovery action is taken.</li> <li>A mechanism to indicate to the application the number of times an active process has been created by the SAM server.</li> <li>Both application driven health checking and event driven health checking.</li>
</ul>  <h2>Initializing SAM</h2>
<p>The SAM library is initialized by <b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a>(3)</b>. <b>sam_initalize(3)</b> may only be called once per process. Calling it more then once has undefined results and is not recommended or tested.</p>
 <h2>Setting warning callback</h2>
<p>User configurable signal (default <i>SIGTERM</i>) is sent to the application when a recovery action is planned. The application can use the <b><a href="/docs/linux/man/3-signal/">signal</a>(3)</b> system call to monitor for this signal.</p>

<p>There are no special constraints on what SAM apis may be called in a warning callback. After <i>time_interval</i> expires, a SIGKILL signal is sent to the active process to force its termination.</p>
 <h2>Registering the active process</h2>
<p>The active process is registered with SAM by calling <b><a href="/docs/linux/man/3-sam_register/">sam_register</a>(3)</b>. This function should only be called one time in a process. After a recovery action is taken, the new active process will begin execution at the next line of code in a user process after <b><a href="/docs/linux/man/3-sam_register/">sam_register</a>(3)</b>.</p>
 <h2>Enabling event driven healthchecking</h2>
<p>Two types of healthchecking are available to the user. The first model is one where the user application healthchecks during its normal operation. It is never requested to healtcheck, and if the active process doesn't respond within the time interval, the process will be restarted.</p>

<p>A more useful mechanism for healthchecking is event driven healthchecking. Because this model is directed by the SAM server, It isn't necessary to guess or add timers to the active process to signal a healthcheck operation is successful. To use event driven healthchecking, the <b><a href="/docs/linux/man/3-sam_hc_callback_register/">sam_hc_callback_register</a>(3)</b> function should be executed.</p>
 <h2>Quorum integration</h2>
<p>SAM has special policies (<i>SAM_RECOVERY_POLICY_QUIT</i> and <i>SAM_RECOVERY_POLICY_RESTART</i>) for integration with quorum service. This policies changes SAM behaviour in two aspects.</p> <ul> <li>Call of <b><a href="/docs/linux/man/3-sam_start/">sam_start</a>(3)</b> blocks until corosync becomes quorate</li> <li>User selected recovery action is taken immediately after lost of quorum.</li>
</ul>  <h2>Storing user data</h2>
<p>Sometimes there is need to store some data, which survives between instances. One can in such case use files, databases, ... or much simpler in memory solution presented by <b><a href="/docs/linux/man/3-sam_data_store/">sam_data_store</a>(3)</b>, <b><a href="/docs/linux/man/3-sam_data_restore/">sam_data_restore</a>(3)</b> and <b><a href="/docs/linux/man/3-sam_data_getsize/">sam_data_getsize</a>(3)</b> functions.</p>
 <h2>Confdb integration</h2>
<p>SAM has policy flag used for confdb system integration (<i>SAM_RECOVERY_POLICY_CONFDB</i>). If process is registered with this flag, new confdb object PROCESS_NAME:PID is created with following keys:</p> <ul> <li><i>recovery</i> - will be quit or restart depending on policy</li> <li><i>poll_period</i> - period of health checking in milliseconds</li> <li><i>last_updated</i> - Timestamp (in nanoseconds) of the last health check.</li> <li><i>state</i> - state of process (can be one of registered, started, failed, waiting for quorum)</li>
</ul> 
<p>Object is automatically deleted if process exits with stopped health checking.</p>

<p>Confdb integration with corosync watchdog can be used in implicit and explicit way.</p>

<p>Implicit way is achieved by setting recovery policy to QUIT and let process exit with started health checking. If this happened, object is not deleted and corosync watchdog will take required action.</p>

<p>Explicit way is useful for situations, when developer can deal with some non-fatal fall of application. This mode is achieved by setting policy to RESTART and using SAM same as without Confdb integration. If real fail is needed (like too many restarts at all, per/sec, ...), it's possible to use <b><a href="/docs/linux/man/3-sam_mark_failed/">sam_mark_failed</a>(3)</b> and let corosync watchdog take required action.</p>
  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a></b>(3), <b><a href="/docs/linux/man/3-sam_data_getsize/">sam_data_getsize</a></b>(3), <b><a href="/docs/linux/man/3-sam_data_restore/">sam_data_restore</a></b>(3), <b><a href="/docs/linux/man/3-sam_data_store/">sam_data_store</a></b>(3), <b><a href="/docs/linux/man/3-sam_finalize/">sam_finalize</a></b>(3), <b><a href="/docs/linux/man/3-sam_mark_failed/">sam_mark_failed</a></b>(3), <b><a href="/docs/linux/man/3-sam_start/">sam_start</a></b>(3), <b><a href="/docs/linux/man/3-sam_stop/">sam_stop</a></b>(3), <b><a href="/docs/linux/man/3-sam_register/">sam_register</a></b>(3), <b><a href="/docs/linux/man/3-sam_warn_signal_set/">sam_warn_signal_set</a></b>(3), <b><a href="/docs/linux/man/3-sam_hc_send/">sam_hc_send</a></b>(3), <b><a href="/docs/linux/man/3-sam_hc_callback_register/">sam_hc_callback_register</a></b>(3)</p>
