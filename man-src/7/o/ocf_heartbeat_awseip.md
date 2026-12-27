---
title: "ocf_heartbeat_awseip(7)"
name: "ocf_heartbeat_awseip"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_awseip/"
description: "ocf_heartbeat_awseip – Amazon AWS Elastic IP Address Resource Agent"
---

<p>ocf_heartbeat_awseip – Amazon AWS Elastic IP Address Resource Agent</p> <h2>SYNOPSIS</h2>
<pre><code>awseip [start | stop | monitor | migrate_to | migrate_from | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent for Amazon AWS Elastic IP Addresses.</p>
<p>It manages AWS Elastic IP Addresses with awscli.</p>
<p>Credentials needs to be setup by running &quot;aws configure&quot;, or by using AWS Policies.</p>
<p>See https://aws.amazon.com/cli/ for more information about awscli.</p>
<p>This resource agent may be configured for <i>native migration</i> if available in the cluster manager. For Pacemaker, the <i>allow-migrate=&quot;true&quot;</i> meta attribute enables native migration.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>awscli</b></p>
<p>command line tools for aws services</p><p>(optional, string, default &quot;/usr/bin/aws&quot;)</p> <p><b>auth_type</b></p>
<p>Authentication type &quot;key&quot; for AccessKey and SecretAccessKey set via &quot;aws configure&quot;, or &quot;role&quot; to use AWS Policies.</p><p>(optional, string, default &quot;key&quot;)</p> <p><b>profile</b></p>
<p>Valid AWS CLI profile name (see ~/.aws/config and 'aws configure')</p><p>(optional, string, default &quot;default&quot;)</p> <p><b>elastic_ip</b></p>
<p>reserved elastic ip for ec2 instance</p><p>(unique, required, string, no default)</p> <p><b>allocation_id</b></p>
<p>reserved allocation id for ec2 instance</p><p>(unique, required, string, no default)</p> <p><b>private_ip_address</b></p>
<p>predefined private ip address for ec2 instance</p><p>(unique, optional, string, no default)</p> <p><b>region</b></p>
<p>Region for AWS resource (required for role-based authentication)</p><p>(optional, string, no default)</p> <p><b>api_delay</b></p>
<p>a short delay between API calls, to avoid sending API too quick</p><p>(optional, integer, default 3)</p> <p><b>curl_retries</b></p>
<p>curl retries before failing</p><p>(optional, integer, default 4)</p> <p><b>curl_sleep</b></p>
<p>curl sleep between tries</p><p>(optional, integer, default 3)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 20s.</p>
<p><b>migrate_to</b></p>
<p>Executes steps necessary for migrating the resource <i>to</i> the node. Suggested minimum timeout: 30s.</p>
<p><b>migrate_from</b></p>
<p>Executes steps necessary for migrating the resource <i>away from</i> the node. Suggested minimum timeout: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate</b></p>
<p>Suggested minimum timeout: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a awseip resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_awseip ocf:heartbeat:awseip \
  params \
    elastic_ip=<i>string</i> \
    allocation_id=<i>string</i> \
  meta allow-migrate=&quot;true&quot; \
  op monitor timeout=&quot;30s&quot; interval=&quot;20s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a awseip resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_awseip ocf:heartbeat:awseip \
  elastic_ip=<i>string</i> \
  allocation_id=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;20s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
