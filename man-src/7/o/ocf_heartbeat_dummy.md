---
title: "ocf_heartbeat_dummy(7)"
name: "ocf_heartbeat_dummy"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_dummy/"
description: "ocf_heartbeat_Dummy – Example stateless resource agent"
---

<p>ocf_heartbeat_Dummy – Example stateless resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>Dummy [start | stop | monitor | migrate_to | migrate_from | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a Dummy Resource Agent. It does absolutely nothing except keep track of whether its running or not. Its purpose in life is for testing and to serve as a template for RA writers.</p>
<p>NB: Please pay attention to the timeouts specified in the actions section below. They should be meaningful for the kind of resource the agent manages. They should be the minimum advised timeouts, but they shouldn't/cannot cover _all_ possible resource instances. So, try to be neither overly generous nor too stingy, but moderate. The minimum timeouts should never be below 10 seconds.</p>
<p>This resource agent may be configured for <i>native migration</i> if available in the cluster manager. For Pacemaker, the <i>allow-migrate=&quot;true&quot;</i> meta attribute enables native migration.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>state</b></p>
<p>Location to store the resource state in.</p><p>(unique, optional, string, default &quot;/run/resource-agents/Dummy-RESOURCE_ID.state&quot;)</p> <p><b>fake</b></p>
<p>Fake attribute that can be changed to cause a reload</p><p>(optional, string, default &quot;dummy&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 20s.</p>
<p><b>migrate_to</b></p>
<p>Executes steps necessary for migrating the resource <i>to</i> the node. Suggested minimum timeout: 20s.</p>
<p><b>migrate_from</b></p>
<p>Executes steps necessary for migrating the resource <i>away from</i> the node. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Dummy resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Dummy ocf:heartbeat:Dummy \
  meta allow-migrate=&quot;true&quot; \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Dummy resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Dummy ocf:heartbeat:Dummy \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
