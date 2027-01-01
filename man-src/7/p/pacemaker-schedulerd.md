---
title: "pacemaker-schedulerd(7)"
name: "pacemaker-schedulerd"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pacemaker-schedulerd/"
description: "pacemaker-schedulerd – Pacemaker scheduler options"
---

<p>pacemaker-schedulerd – Pacemaker scheduler options</p> <h2>SYNOPSIS</h2>
<pre><code>[no-quorum-policy=select] [shutdown-lock=boolean] [shutdown-lock-limit=time] [symmetric-cluster=boolean] [maintenance-mode=boolean] [start-failure-is-fatal=boolean] [enable-startup-probes=boolean] [fence-remote-without-quorum=boolean] [stonith-enabled=boolean] [stonith-action=select] [stonith-timeout=time] [have-watchdog=boolean] [concurrent-fencing=boolean] [startup-fencing=boolean] [priority-fencing-delay=time] [node-pending-timeout=time] [cluster-delay=time] [batch-limit=integer] [migration-limit=integer] [stop-all-resources=boolean] [stop-orphan-resources=boolean] [stop-orphan-actions=boolean] [pe-error-series-max=integer] [pe-warn-series-max=integer] [pe-input-series-max=integer] [node-health-strategy=select] [node-health-base=integer] [node-health-green=integer] [node-health-yellow=integer] [node-health-red=integer] [placement-strategy=select]</code></pre><h2>DESCRIPTION</h2>
<p>Cluster options used by Pacemaker's scheduler</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>no-quorum-policy</b> = select [stop]</p>
<p>What to do when the cluster does not have quorum</p><p>What to do when the cluster does not have quorum Allowed values: stop, freeze, ignore, demote, fence, suicide</p> <p><b>shutdown-lock</b> = boolean [false]</p>
<p>Whether to lock resources to a cleanly shut down node</p><p>When true, resources active on a node when it is cleanly shut down are kept &quot;locked&quot; to that node (not allowed to run elsewhere) until they start again on that node after it rejoins (or for at most shutdown-lock-limit, if set). Stonith resources and Pacemaker Remote connections are never locked. Clone and bundle instances and the promoted role of promotable clones are currently never locked, though support could be added in a future release.</p> <p><b>shutdown-lock-limit</b> = time [0]</p>
<p>Do not lock resources to a cleanly shut down node longer than this</p><p>If shutdown-lock is true and this is set to a nonzero time duration, shutdown locks will expire after this much time has passed since the shutdown was initiated, even if the node has not rejoined.</p> <p><b>symmetric-cluster</b> = boolean [true]</p>
<p>Whether resources can run on any node by default</p>
<p><b>maintenance-mode</b> = boolean [false]</p>
<p>Whether the cluster should refrain from monitoring, starting, and stopping resources</p>
<p><b>start-failure-is-fatal</b> = boolean [true]</p>
<p>Whether a start failure should prevent a resource from being recovered on the same node</p><p>When true, the cluster will immediately ban a resource from a node if it fails to start there. When false, the cluster will instead check the resource's fail count against its migration-threshold.</p> <p><b>enable-startup-probes</b> = boolean [true]</p>
<p>Whether the cluster should check for active resources during start-up</p>
<p><b>fence-remote-without-quorum</b> = boolean [false]</p>
<p>*** Advanced Use Only *** Whether remote nodes can be fenced without quorum</p><p>By default, an inquorate node can not fence Pacemaker Remote nodes that are part of its partition as long as the cluster thinks they can be restarted. If true, inquorate nodes will be able to fence remote nodes regardless.</p> <p><b>stonith-enabled</b> = boolean [true]</p>
<p>*** Advanced Use Only *** Whether nodes may be fenced as part of recovery</p><p>If false, unresponsive nodes are immediately assumed to be harmless, and resources that were active on them may be recovered elsewhere. This can result in a &quot;split-brain&quot; situation, potentially leading to data loss and/or service unavailability.</p> <p><b>stonith-action</b> = select [reboot]</p>
<p>Action to send to fence device when a node needs to be fenced</p><p>Action to send to fence device when a node needs to be fenced Allowed values: reboot, off</p> <p><b>stonith-timeout</b> = time [60s]</p>
<p>How long to wait for on, off, and reboot fence actions to complete by default</p>
<p><b>have-watchdog</b> = boolean [false]</p>
<p>Whether watchdog integration is enabled</p><p>This is set automatically by the cluster according to whether SBD is detected to be in use. User-configured values are ignored. The value `true` is meaningful if diskless SBD is used and `stonith-watchdog-timeout` is nonzero. In that case, if fencing is required, watchdog-based self-fencing will be performed via SBD without requiring a fencing resource explicitly configured.</p> <p><b>concurrent-fencing</b> = boolean [true]</p>
<p>*** Deprecated ***</p><p>Allow performing fencing operations in parallel</p> <p><b>startup-fencing</b> = boolean [true]</p>
<p>*** Advanced Use Only *** Whether to fence unseen nodes at start-up</p><p>Setting this to false may lead to a &quot;split-brain&quot; situation, potentially leading to data loss and/or service unavailability.</p> <p><b>priority-fencing-delay</b> = time [0]</p>
<p>Apply fencing delay targeting the lost nodes with the highest total resource priority</p><p>Apply specified delay for the fencings that are targeting the lost nodes with the highest total resource priority in case we don't have the majority of the nodes in our cluster partition, so that the more significant nodes potentially win any fencing match, which is especially meaningful under split-brain of 2-node cluster. A promoted resource instance takes the base priority + 1 on calculation if the base priority is not 0. Any static/random delays that are introduced by `pcmk_delay_base/max` configured for the corresponding fencing resources will be added to this delay. This delay should be significantly greater than, safely twice, the maximum `pcmk_delay_base/max`. By default, priority fencing delay is disabled.</p> <p><b>node-pending-timeout</b> = time [0]</p>
<p>How long to wait for a node that has joined the cluster to join the controller process group</p><p>Fence nodes that do not join the controller process group within this much time after joining the cluster, to allow the cluster to continue managing resources. A value of 0 means never fence pending nodes. Setting the value to 2h means fence nodes after 2 hours.</p> <p><b>cluster-delay</b> = time [60s]</p>
<p>Maximum time for node-to-node communication</p><p>The node elected Designated Controller (DC) will consider an action failed if it does not get a response from the node executing the action within this time (after considering the action's own timeout). The &quot;correct&quot; value will depend on the speed and load of your network and cluster nodes.</p> <p><b>batch-limit</b> = integer [0]</p>
<p>Maximum number of jobs that the cluster may execute in parallel across all nodes</p><p>The &quot;correct&quot; value will depend on the speed and load of your network and cluster nodes. If set to 0, the cluster will impose a dynamically calculated limit when any node has a high load.</p> <p><b>migration-limit</b> = integer [-1]</p>
<p>The number of live migration actions that the cluster is allowed to execute in parallel on a node (-1 means no limit)</p>
<p><b>stop-all-resources</b> = boolean [false]</p>
<p>Whether the cluster should stop all active resources</p>
<p><b>stop-orphan-resources</b> = boolean [true]</p>
<p>Whether to stop resources that were removed from the configuration</p>
<p><b>stop-orphan-actions</b> = boolean [true]</p>
<p>Whether to cancel recurring actions removed from the configuration</p>
<p><b>pe-error-series-max</b> = integer [-1]</p>
<p>The number of scheduler inputs resulting in errors to save</p><p>Zero to disable, -1 to store unlimited.</p> <p><b>pe-warn-series-max</b> = integer [5000]</p>
<p>The number of scheduler inputs resulting in warnings to save</p><p>Zero to disable, -1 to store unlimited.</p> <p><b>pe-input-series-max</b> = integer [4000]</p>
<p>The number of scheduler inputs without errors or warnings to save</p><p>Zero to disable, -1 to store unlimited.</p> <p><b>node-health-strategy</b> = select [none]</p>
<p>How cluster should react to node health attributes</p><p>Requires external entities to create node attributes (named with the prefix &quot;#health&quot;) with values &quot;red&quot;, &quot;yellow&quot;, or &quot;green&quot;. Allowed values: none, migrate-on-red, only-green, progressive, custom</p> <p><b>node-health-base</b> = integer [0]</p>
<p>Base health score assigned to a node</p><p>Only used when &quot;node-health-strategy&quot; is set to &quot;progressive&quot;.</p> <p><b>node-health-green</b> = integer [0]</p>
<p>The score to use for a node health attribute whose value is &quot;green&quot;</p><p>Only used when &quot;node-health-strategy&quot; is set to &quot;custom&quot; or &quot;progressive&quot;.</p> <p><b>node-health-yellow</b> = integer [0]</p>
<p>The score to use for a node health attribute whose value is &quot;yellow&quot;</p><p>Only used when &quot;node-health-strategy&quot; is set to &quot;custom&quot; or &quot;progressive&quot;.</p> <p><b>node-health-red</b> = integer [-INFINITY]</p>
<p>The score to use for a node health attribute whose value is &quot;red&quot;</p><p>Only used when &quot;node-health-strategy&quot; is set to &quot;custom&quot; or &quot;progressive&quot;.</p> <p><b>placement-strategy</b> = select [default]</p>
<p>How the cluster should allocate resources to nodes</p><p>How the cluster should allocate resources to nodes Allowed values: default, utilization, minimal, balanced</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
