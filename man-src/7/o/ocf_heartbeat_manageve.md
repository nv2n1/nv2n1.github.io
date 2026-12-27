---
title: "ocf_heartbeat_manageve(7)"
name: "ocf_heartbeat_manageve"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_manageve/"
description: "ocf_heartbeat_ManageVE – Manages an OpenVZ Virtual Environment (VE)"
---

<p>ocf_heartbeat_ManageVE – Manages an OpenVZ Virtual Environment (VE)</p> <h2>SYNOPSIS</h2>
<pre><code>ManageVE [start | stop | status | monitor | migrate_to | migrate_from | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This OCF compliant resource agent manages OpenVZ VEs and thus requires a proper OpenVZ installation including a recent vzctl util.</p>
<p>This resource agent may be configured for <i>native migration</i> if available in the cluster manager. For Pacemaker, the <i>allow-migrate=&quot;true&quot;</i> meta attribute enables native migration.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>veid</b></p>
<p>OpenVZ ID of virtual environment (see output of vzlist -a for all assigned IDs)</p><p>(required, integer, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 75s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 75s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>migrate_to</b></p>
<p>Executes steps necessary for migrating the resource <i>to</i> the node. Suggested minimum timeout: 75s.</p>
<p><b>migrate_from</b></p>
<p>Executes steps necessary for migrating the resource <i>away from</i> the node. Suggested minimum timeout: 75s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a ManageVE resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_ManageVE ocf:heartbeat:ManageVE \
  params \
    veid=<i>integer</i> \
  meta allow-migrate=&quot;true&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a ManageVE resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_ManageVE ocf:heartbeat:ManageVE \
  veid=<i>integer</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
