---
title: "ocf_heartbeat_gcp-vpc-move-route(7)"
name: "ocf_heartbeat_gcp-vpc-move-route"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_gcp-vpc-move-route/"
description: "ocf_heartbeat_gcp-vpc-move-route – Move IP within a GCP VPC"
---

<p>ocf_heartbeat_gcp-vpc-move-route – Move IP within a GCP VPC</p> <h2>SYNOPSIS</h2>
<pre><code>gcp-vpc-move-route [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent that can move a floating IP addresse within a GCP VPC by changing an entry in the routing table. This agent also configures the floating IP locally on the instance OS. Requirements :</p>
<p>- IP forwarding must be enabled on all instances in order to be able to terminate the route</p>
<p>- The floating IP address must be chosen so that it is outside all existing subnets in the VPC network</p>
<p>- IAM permissions (see https://cloud.google.com/compute/docs/access/iam-permissions) : 1) compute.routes.delete, compute.routes.get and compute.routes.update on the route 2) compute.networks.updatePolicy on the network (to add a new route) 3) compute.networks.get on the network (to check the VPC network existence) 4) compute.routes.list on the project (to check conflicting routes)</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ip</b></p>
<p>Floating IP address. Note that this IP must be chosen outside of all existing subnet ranges</p><p>(unique, required, string, no default)</p> <p><b>vpc_network</b></p>
<p>Name of the VPC network</p><p>(optional, string, default &quot;default&quot;)</p> <p><b>project</b></p>
<p>Project ID of the instance. It can be useful to set this attribute if the instance is in a shared service project. Otherwise, the agent should be able to determine the project ID automatically.</p><p>(optional, string, default &quot;default&quot;)</p> <p><b>interface</b></p>
<p>Name of the network interface</p><p>(optional, string, default &quot;eth0&quot;)</p> <p><b>route_name</b></p>
<p>Route name</p><p>(unique, optional, string, default &quot;ra-gcp-vpc-move-route&quot;)</p> <p><b>serviceaccount</b></p>
<p>Path to Service account JSON file</p><p>(optional, string, no default)</p> <p><b>stackdriver_logging</b></p>
<p>If enabled (set to true), IP failover logs will be posted to stackdriver logging</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 180s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 180s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a gcp-vpc-move-route resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_gcp-vpc-move-route ocf:heartbeat:gcp-vpc-move-route \
  params \
    ip=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a gcp-vpc-move-route resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_gcp-vpc-move-route ocf:heartbeat:gcp-vpc-move-route \
  ip=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
