---
title: "ocf_heartbeat_aliyun-vpc-move-ip(7)"
name: "ocf_heartbeat_aliyun-vpc-move-ip"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_aliyun-vpc-move-ip/"
description: "ocf_heartbeat_aliyun-vpc-move-ip – Move IP within a VPC of the Aliyun ECS"
---

<p>ocf_heartbeat_aliyun-vpc-move-ip – Move IP within a VPC of the Aliyun ECS</p> <h2>SYNOPSIS</h2>
<pre><code>aliyun-vpc-move-ip [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent to move IP addresses within a VPC of the Aliyun Webservices ECS by changing an entry in an specific routing table</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>aliyuncli</b></p>
<p>Path to command line tools for Aliyun</p><p>(optional, string, default &quot;detect&quot;)</p> <p><b>address</b></p>
<p>VPC private IP address</p><p>(required, string, no default)</p> <p><b>routing_table</b></p>
<p>Name of the routing table, where the route for the IP address should be changed, i.e. vtb-...</p><p>(required, string, no default)</p> <p><b>interface</b></p>
<p>Name of the network interface, i.e. eth0</p><p>(required, string, default &quot;eth0&quot;)</p> <p><b>endpoint</b></p>
<p>An endpoint is the service entry of an Alibaba Cloud service, i.e. vpc.cn-beijing.aliyuncs.com</p><p>(optional, string, default &quot;vpc.aliyuncs.com&quot;)</p> <p><b>profile</b></p>
<p>Valid Aliyun CLI profile name (see 'aliyun cli configure'). See https://www.alibabacloud.com/help/zh/product/29991.htm for more information about aliyun cli.</p><p>(optional, string, default &quot;default&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 180s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 180s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 30s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a aliyun-vpc-move-ip resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_aliyun-vpc-move-ip ocf:heartbeat:aliyun-vpc-move-ip \
  params \
    address=<i>string</i> \
    routing_table=<i>string</i> \
    interface=&quot;eth0&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;30s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a aliyun-vpc-move-ip resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_aliyun-vpc-move-ip ocf:heartbeat:aliyun-vpc-move-ip \
  address=<i>string</i> \
  routing_table=<i>string</i> \
  interface=&quot;eth0&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;30s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
