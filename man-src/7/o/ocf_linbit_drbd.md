---
title: "ocf_linbit_drbd(7)"
name: "ocf_linbit_drbd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_linbit_drbd/"
description: "ocf_linbit_drbd – Manages a DRBD device as a Master/Slave resource"
---

<p>ocf_linbit_drbd – Manages a DRBD device as a Master/Slave resource</p> <h2>SYNOPSIS</h2>
<pre><code>drbd [start | stop | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent manages a DRBD resource as a master/slave resource. DRBD is a shared-nothing replicated storage device.</p>
<p>NOTE: To avoid data-divergence, you should enable either DRBD &quot;quorum&quot; and &quot;on-no-quorum io-error&quot; (recommended), or configure proper fencing policies in both DRBD *and* Pacemaker (fencing resource-and-stonith). This cannot be done from this resource agent alone.</p>
<p>See the DRBD User's Guide for more information. https://docs.linbit.com/</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>drbd_resource</b></p>
<p>The name of the drbd resource from the drbd.conf file.</p><p>(unique, required, string, no default)</p> <p><b>drbdconf</b></p>
<p>Full path to the drbd.conf file.</p><p>(optional, string, default &quot;/etc/drbd.conf&quot;)</p> <p><b>adjust_master_score</b></p>
<p>Space separated list of four master score adjustments for different scenarios: - only access to 'consistent' data - only remote access to 'uptodate' data - currently Secondary, local access to 'uptodate' data, but remote is unknown - local access to 'uptodate' data, and currently Primary or remote is known</p><p>Numeric values are expected to be non-decreasing.</p>
<p>The first value is 0 by default to prevent pacemaker from trying to promote while it is unclear whether the data is really the most recent copy. (DRBD knows it is &quot;consistent&quot;, but is unsure about &quot;uptodate&quot;ness). Please configure proper fencing methods both in DRBD (fencing resource-and-stonith; appropriate (un)fence-peer handlers) AND in Pacemaker to make this work reliably.</p>
<p>Advanced use: Adjust the other values to better fit into complex dependency score calculations.</p>
<p>Intentionally diskless nodes (&quot;Diskless Clients&quot;) with access to good data via some (or all) their peers will use the 3rd or 4th value (minus one) when they are (Secondary, not all peers up-to-date) or (ALL peers are up-to-date, or they are Primary themselves). This may need to change if this should become a frequent use case.</p>
<p>Special considerations:</p>
<p>If a Secondary DRBD is connected to a peer in Primary role, but Pacemaker does not know about any Primary (using crm_resource --locate), we conclude that there likely is a cluster-split-brain, and may try to &quot;help&quot; Pacemaker by removing the master-score. Also see &quot;remove_master_score_if_peer_primary&quot;.</p>
<p>(optional, string, default &quot;0 10 1000 10000&quot;)</p> <p><b>stop_outdates_secondary</b></p>
<p>Recommended setting: leave at default (disabled).</p><p>Note that this feature depends on the passed in information in OCF_RESKEY_CRM_meta_notify_master_uname to be correct, which unfortunately is not reliable for pacemaker versions up to at least 1.0.10 / 1.1.4.</p>
<p>If a Secondary is stopped (unconfigured), it may be marked as outdated in the drbd meta data, if we know there is still a Primary running in the cluster. Note that this does not affect fencing policies set in drbd config, but is an additional safety feature of this resource agent only. You can enable this behaviour by setting the parameter to true.</p>
<p>If this feature seems to not do what you expect, make sure you have defined fencing policies in the drbd configuration as well.</p>
<p>(optional, boolean, default false)</p> <p><b>ignore_missing_notifications</b></p>
<p>Some setups do not benefit from notifications. Allow to disable notifications without patching this resource agent.</p><p>(optional, boolean, default false)</p> <p><b>wfc_timeout</b></p>
<p>Unless set to the empty string or any non-digits, wait (at most) this many seconds for the connection(s) to be established after bringing them up during &quot;start&quot;.</p><p>(optional, integer, default 5)</p> <p><b>remove_master_score_if_peer_primary</b></p>
<p>See also &quot;adjust_master_score&quot; and &quot;fail_promote_early_if_peer_primary&quot;.</p><p>To prevent a potentially failed promotion attempt in case of cluster split-brain (Pacemaker communication loss) while DRBD is still connected to a Primary, you can request to remove any master score while DRBD is connected to a Primary (and that Primary peer looks like it has all disks up-to-date).</p>
<p>This may delay legitimate failovers after Primary crash by up to some TCP timeout (until DRBD realizes that the Primary is gone) plus one monitoring interval.</p>
<p>This parameter is interpreted almost as an &quot;ocf boolean&quot;, with the exception of a literal &quot;unexpected&quot;, that is:</p>
<p>- (yes|true|1) [actually, according to the OCF spec, also (YES|TRUE|True|ja|ON), but please don't go there]: is &quot;true&quot;: remove (or never assign) master scores, if DRBD appears to see a (healthy) Primary</p>
<p>- &quot;unexpected&quot;: assign master scores as described under &quot;adjust_master_score&quot;, while removing it if DRBD appears to see a (healthy) Primary that Pacemaker does not know about (as determined by crm_resource --locate).</p>
<p>- everything else is &quot;false&quot;: ignore the peer role while assigning master scores.</p>
<p>(optional, string, default &quot;false&quot;)</p> <p><b>fail_promote_early_if_peer_primary</b></p>
<p>See also &quot;adjust_master_score&quot; and &quot;remove_master_score_if_peer_primary&quot;.</p><p>To avoid a useless retry loop during promotion attempts in case of cluster split-brain (Pacemaker communication loss) while DRBD is still connected to a Primary, you can chose to give up after the first try if this situation is detected.</p>
<p>If a Primary &quot;vanishes&quot;, TCP may not immediately detect this, and an idle DRBD may take some time until it does in-DRBD-protocol &quot;pings&quot;. Pacemaker may well detect Primary loss earlier than DRBD, and try to promote while DRBD thinks it can still see a Primary. Which means, in general, trying to promote at least once is necessary, as that implies an in-DRBD-protocol &quot;peer alive&quot; check.</p>
<p>But if that does not succeed, re-trying until we hit the operation timeout may not be desired, so you can disable it.</p>
<p>(optional, boolean, default false)</p> <p><b>unfence_if_all_uptodate</b></p>
<p>If all volumes of this resource report to be UpToDate, call an unfence script hook, just in case some stale fencing constraint or similar is still around.</p><p>- With DRBD utils version &lt;= 8.9.4, this is hardcoded to /usr/lib/drbd/crm-unfence-peer.sh -r $DRBD_RESOURCE</p>
<p>- With DRBD utils version &gt;= 8.9.5, this is dispatched to $DRBDADM unfence-peer $DRBD_RESOURCE</p>
<p>In any case, the hook itself is responsible to fetch $OCF_RESKEY_unfence_extra_args from its environment.</p>
<p>(optional, boolean, default false)</p> <p><b>unfence_extra_args</b></p>
<p>This may be used to pass extra hints to the unfence hook. See description of unfence_if_all_uptodate.</p><p>(optional, boolean, default --quiet --flock-required --flock-timeout 0 --unfence-only-if-owner-match)</p> <p><b>require_drbd_module_version_ge</b></p>
<p>Use this you want to force failure of this resource agent if the detected DRBD kernel (module) driver version is lower than a required minimum.</p><p>Example: use require_drbd_module_version_ge=9.0.16 to fail unless DRBD module version &gt;= 9.0.16 is available (effectively requires DRBD 9).</p>
<p>The intention of this is to give a more useful failure message after accidentally downgrading the DRBD version by installing/upgrading a new kernel.</p>
<p>Note: &quot;ge&quot;, &quot;greater-or-equal&quot;, inclusive. Required format: x.y.z</p>
<p>Set empty to skip this check.</p>
<p>(optional, string, default &quot;8.0.0&quot;)</p> <p><b>require_drbd_module_version_lt</b></p>
<p>Use this you want to force failure of this resource agent if the detected DRBD kernel (module) driver version is higher than a required maximum.</p><p>Example: use require_drbd_module_version_lt=9.0.0 to fail unless DRBD module version &lt; 9.0 is available (effectively requires DRBD 8.4).</p>
<p>Note: &quot;lt&quot;, &quot;less-than&quot;, exclusive. Required format: x.y.z</p>
<p>Set empty to skip this check.</p>
<p>(optional, string, default &quot;10.0.0&quot;)</p> <p><b>connect_only_after_promote</b></p>
<p>This may be useful for &quot;stacked&quot; setups without proper fencing on the lower layer (which we obviously do not recommend), to avoid some of the ugly side effects that may arise after resolving a split-brain on the lower layer.</p><p>Keep this DRBD instance disconnected until it is promoted. After promotion we issue an additional &quot;adjust&quot;, which is supposed to initiate the connection attempts.</p>
<p>This causes a new data generation identifier (&quot;current uuid&quot;) to be generated after the failover of a &quot;healthy&quot; DRBD.</p>
<p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 240.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 30.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 90.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 90.</p>
<p><b>notify</b></p>
<p>Suggested minimum timeout: 90.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 100.</p>
<p><b>monitor (Slave role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20. Suggested interval: 20.</p>
<p><b>monitor (Master role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20. Suggested interval: 10.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a drbd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_drbd ocf:linbit:drbd \
  params \
    drbd_resource=<i>string</i> \
  op monitor timeout=&quot;20&quot; interval=&quot;20&quot; role=&quot;Slave&quot; \
  op monitor timeout=&quot;20&quot; interval=&quot;10&quot; role=&quot;Master&quot; </pre>  <pre>ms ms_drbd p_drbd \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a drbd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_drbd ocf:linbit:drbd \
  drbd_resource=<i>string</i> \
  op monitor timeout=&quot;20&quot; interval=&quot;20&quot; role=&quot;Slave&quot; \
  op monitor timeout=&quot;20&quot; interval=&quot;10&quot; role=&quot;Master&quot; --master</pre> <h2>SEE ALSO</h2>
<p><b>https://docs.linbit.com/</b>, <b>https://clusterlabs.org/</b>, <b>https://www.linbit.com/drbd-community/</b></p> <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH</b></p>
