---
title: "ocf_heartbeat_aws-vpc-move-ip(7)"
name: "ocf_heartbeat_aws-vpc-move-ip"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_aws-vpc-move-ip/"
description: "ocf_heartbeat_aws-vpc-move-ip – Move IP within a VPC of the AWS EC2"
---

<p>ocf_heartbeat_aws-vpc-move-ip – Move IP within a VPC of the AWS EC2</p> <h2>SYNOPSIS</h2>
<pre><code>aws-vpc-move-ip [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent to move IP addresses within a VPC of the Amazon Webservices EC2 by changing an entry in an specific routing table</p>
<p>Credentials needs to be setup by running &quot;aws configure&quot;, or by using AWS Policies.</p>
<p>See https://aws.amazon.com/cli/ for more information about awscli.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>awscli</b></p>
<p>Path to command line tools for AWS</p><p>(optional, string, default &quot;/usr/bin/aws&quot;)</p> <p><b>auth_type</b></p>
<p>Authentication type &quot;key&quot; for AccessKey and SecretAccessKey set via &quot;aws configure&quot;, or &quot;role&quot; to use AWS Policies.</p><p>(optional, string, default &quot;key&quot;)</p> <p><b>profile</b></p>
<p>Valid AWS CLI profile name (see ~/.aws/config and 'aws configure')</p><p>(optional, string, default &quot;default&quot;)</p> <p><b>region</b></p>
<p>Valid AWS region name (e.g., 'us-west-2')</p><p>(optional, string, no default)</p> <p><b>ip</b></p>
<p>VPC private IP address</p><p>(required, string, no default)</p> <p><b>address</b></p>
<p>Deprecated IP address param. Use the ip param instead.</p><p>(optional, string, no default)</p> <p><b>routing_table</b></p>
<p>Name of the routing table(s), where the route for the IP address should be changed. If declaring multiple routing tables they should be separated by comma. Example: rtb-XXXXXXXX,rtb-YYYYYYYYY</p><p>(required, string, no default)</p> <p><b>routing_table_role</b></p>
<p>Role to use to query/update the route table</p><p>(optional, string, no default)</p> <p><b>interface</b></p>
<p>Name of the network interface, i.e. eth0</p><p>(optional, string, default &quot;eth0&quot;)</p> <p><b>iflabel</b></p>
<p>You can specify an additional label for your IP address here. This label is appended to your interface name.</p><p>The kernel allows alphanumeric labels up to a maximum length of 15 characters including the interface name and colon (e.g. eth0:foobar1234)</p>
<p>(optional, string, no default)</p> <p><b>monapi</b></p>
<p>Enable enhanced monitoring using AWS API calls to check route table entry</p><p>(optional, boolean, default false)</p> <p><b>lookup_type</b></p>
<p>Name of resource type to lookup in route table. &quot;InstanceId&quot; : EC2 instance ID. (default) &quot;NetworkInterfaceId&quot; : ENI ID. (useful in shared VPC setups).</p><p>(optional, string, default &quot;InstanceId&quot;)</p> <p><b>curl_retries</b></p>
<p>curl retries before failing</p><p>(optional, integer, default 4)</p> <p><b>curl_sleep</b></p>
<p>curl sleep between tries</p><p>(optional, integer, default 3)</p> <p><b>awscli_timeout</b></p>
<p>awscli cli-connect-timeout value</p><p>(optional, integer, no default)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a aws-vpc-move-ip resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_aws-vpc-move-ip ocf:heartbeat:aws-vpc-move-ip \
  params \
    ip=<i>string</i> \
    routing_table=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a aws-vpc-move-ip resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_aws-vpc-move-ip ocf:heartbeat:aws-vpc-move-ip \
  ip=<i>string</i> \
  routing_table=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
