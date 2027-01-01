---
title: "pacemaker-controld(7)"
name: "pacemaker-controld"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pacemaker-controld/"
description: "pacemaker-controld – Pacemaker controller options"
---

<p>pacemaker-controld – Pacemaker controller options</p> <h2>SYNOPSIS</h2>
<pre><code>[dc-version=string] [cluster-infrastructure=string] [cluster-name=string] [dc-deadtime=time] [cluster-recheck-interval=time] [fence-reaction=select] [election-timeout=time] [shutdown-escalation=time] [join-integration-timeout=time] [join-finalization-timeout=time] [transition-delay=time] [stonith-watchdog-timeout=time] [stonith-max-attempts=integer] [load-threshold=percentage] [node-action-limit=integer]</code></pre><h2>DESCRIPTION</h2>
<p>Cluster options used by Pacemaker's controller</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>dc-version</b> = string</p>
<p>Pacemaker version on cluster node elected Designated Controller (DC)</p><p>Includes a hash which identifies the exact revision the code was built from. Used for diagnostic purposes.</p> <p><b>cluster-infrastructure</b> = string</p>
<p>The messaging layer on which Pacemaker is currently running</p><p>Used for informational and diagnostic purposes.</p> <p><b>cluster-name</b> = string</p>
<p>An arbitrary name for the cluster</p><p>This optional value is mostly for users' convenience as desired in administration, but may also be used in Pacemaker configuration rules via the #cluster-name node attribute, and by higher-level tools and resource agents.</p> <p><b>dc-deadtime</b> = time [20s]</p>
<p>How long to wait for a response from other nodes during start-up</p><p>The optimal value will depend on the speed and load of your network and the type of switches used.</p> <p><b>cluster-recheck-interval</b> = time [15min]</p>
<p>Polling interval to recheck cluster state and evaluate rules with date specifications</p><p>Pacemaker is primarily event-driven, and looks ahead to know when to recheck cluster state for failure-timeout settings and most time-based rules. However, it will also recheck the cluster after this amount of inactivity, to evaluate rules with date specifications and serve as a fail-safe for certain types of scheduler bugs. A value of 0 disables polling. A positive value sets an interval in seconds, unless other units are specified (for example, &quot;5min&quot;).</p> <p><b>fence-reaction</b> = select [stop]</p>
<p>How a cluster node should react if notified of its own fencing</p><p>A cluster node may receive notification of a &quot;succeeded&quot; fencing that targeted it if fencing is misconfigured, or if fabric fencing is in use that doesn't cut cluster communication. Use &quot;stop&quot; to attempt to immediately stop Pacemaker and stay stopped, or &quot;panic&quot; to attempt to immediately reboot the local node, falling back to stop on failure. Allowed values: stop, panic</p> <p><b>election-timeout</b> = time [2min]</p>
<p>*** Advanced Use Only ***</p><p>Declare an election failed if it is not decided within this much time. If you need to adjust this value, it probably indicates the presence of a bug.</p> <p><b>shutdown-escalation</b> = time [20min]</p>
<p>*** Advanced Use Only ***</p><p>Exit immediately if shutdown does not complete within this much time. If you need to adjust this value, it probably indicates the presence of a bug.</p> <p><b>join-integration-timeout</b> = time [3min]</p>
<p>*** Advanced Use Only ***</p><p>If you need to adjust this value, it probably indicates the presence of a bug.</p> <p><b>join-finalization-timeout</b> = time [30min]</p>
<p>*** Advanced Use Only ***</p><p>If you need to adjust this value, it probably indicates the presence of a bug.</p> <p><b>transition-delay</b> = time [0s]</p>
<p>*** Advanced Use Only *** Enabling this option will slow down cluster recovery under all conditions</p><p>Delay cluster recovery for this much time to allow for additional events to occur. Useful if your configuration is sensitive to the order in which ping updates arrive.</p> <p><b>stonith-watchdog-timeout</b> = time [0]</p>
<p>How long before nodes can be assumed to be safely down when watchdog-based self-fencing via SBD is in use</p><p>If this is set to a positive value, lost nodes are assumed to achieve self-fencing using watchdog-based SBD within this much time. This does not require a fencing resource to be explicitly configured, though a fence_watchdog resource can be configured, to limit use to specific nodes. If this is set to 0 (the default), the cluster will never assume watchdog-based self-fencing. If this is set to a negative value, the cluster will use twice the local value of the `SBD_WATCHDOG_TIMEOUT` environment variable if that is positive, or otherwise treat this as 0. WARNING: When used, this timeout must be larger than `SBD_WATCHDOG_TIMEOUT` on all nodes that use watchdog-based SBD, and Pacemaker will refuse to start on any of those nodes where this is not true for the local value or SBD is not active. When this is set to a negative value, `SBD_WATCHDOG_TIMEOUT` must be set to the same value on all nodes that use SBD, otherwise data corruption or loss could occur.</p> <p><b>stonith-max-attempts</b> = integer [10]</p>
<p>How many times fencing can fail before it will no longer be immediately re-attempted on a target</p>
<p><b>load-threshold</b> = percentage [80%]</p>
<p>Maximum amount of system load that should be used by cluster nodes</p><p>The cluster will slow down its recovery process when the amount of system resources used (currently CPU) approaches this limit</p> <p><b>node-action-limit</b> = integer [0]</p>
<p>Maximum number of jobs that can be scheduled per node (defaults to 2x cores)</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
