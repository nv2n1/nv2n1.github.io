---
title: "ocf_linbit_drbd-attr(7)"
name: "ocf_linbit_drbd-attr"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_linbit_drbd-attr/"
description: "ocf_linbit_drbd-attr – import DRBD state change events as transient node attributes"
---

<p>ocf_linbit_drbd-attr – import DRBD state change events as transient node attributes</p> <h2>SYNOPSIS</h2>
<pre><code>drbd-attr [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This listens for DRBD state change events, and sets or deletes transient node attributes based on the &quot;promotion_score&quot; and &quot;may_promote&quot; values as presented by the DRBD events2 interface.</p>
<p>Optionally using a dampening delay, see attrd_updater for details.</p>
<p>To be used as a clone on all DRBD nodes. The idea is to start DRBD outside of pacemaker, use DRBD auto-promote, and add location constraints for the Filesystem or other resource agents which are using DRBD.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>dampening_delay</b></p>
<p>To be used as dampening delay in attrd_updater.</p><p>(optional, integer, default 5)</p> <p><b>attr_name_prefix</b></p>
<p>The attributes will be named &quot;*prefix*-drbd_resource_name&quot;. You can chose that prefix here.</p><p>(optional, string, default &quot;drbd-promotion-score&quot;)</p> <p><b>record_event_details</b></p>
<p>It may be convenient to know which event lead to the current score. This setting toggles the recording of the event. The attributes will be named &quot;*prefix*:event-details-drbd_resource_name&quot;.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a drbd-attr resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_drbd-attr ocf:linbit:drbd-attr \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a drbd-attr resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_drbd-attr ocf:linbit:drbd-attr \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; depth=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>https://docs.linbit.com/</b>, <b>https://clusterlabs.org/</b>, <b>https://www.linbit.com/drbd-community/</b></p> <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH</b></p>
