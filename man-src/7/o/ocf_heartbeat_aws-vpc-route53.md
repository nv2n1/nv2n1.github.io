---
title: "ocf_heartbeat_aws-vpc-route53(7)"
name: "ocf_heartbeat_aws-vpc-route53"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_aws-vpc-route53/"
description: "ocf_heartbeat_aws-vpc-route53 – Update Route53 VPC record for AWS EC2"
---

<p>ocf_heartbeat_aws-vpc-route53 – Update Route53 VPC record for AWS EC2</p> <h2>SYNOPSIS</h2>
<pre><code>aws-vpc-route53 [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Update Route53 record of Amazon Webservices EC2 by updating an entry in a hosted zone ID table.</p>
<p>AWS instances will require policies which allow them to update Route53 ARecords: { &quot;Version&quot;: &quot;2012-10-17&quot;, &quot;Statement&quot;: [ { &quot;Sid&quot;: &quot;Stmt1471878724000&quot;, &quot;Effect&quot;: &quot;Allow&quot;, &quot;Action&quot;: [ &quot;route53:ChangeResourceRecordSets&quot;, &quot;route53:GetChange&quot;, &quot;route53:ListResourceRecordSets&quot;, ], &quot;Resource&quot;: [ &quot;*&quot; ] } ] }</p>
<p>Example Cluster Configuration:</p>
<p>Use a configuration in &quot;crm configure edit&quot; which looks as follows. Replace hostedzoneid, fullname and profile with the appropriate values:</p>
<p>primitive res_route53 ocf:heartbeat:aws-vpc-route53 params hostedzoneid=EX4MPL3EX4MPL3 fullname=service.cloud.example.corp. profile=cluster op start interval=0 timeout=180 op stop interval=0 timeout=180 op monitor interval=300 timeout=180 meta target-role=Started</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>awscli</b></p>
<p>Path to command line tools for AWS</p><p>(optional, string, default &quot;/usr/bin/aws&quot;)</p> <p><b>auth_type</b></p>
<p>Authentication type &quot;key&quot; for AccessKey and SecretAccessKey set via &quot;aws configure&quot;, or &quot;role&quot; to use AWS Policies.</p><p>(optional, string, default &quot;key&quot;)</p> <p><b>profile</b></p>
<p>The name of the AWS CLI profile of the root account. This profile will have to use the &quot;text&quot; format for CLI output. The file /root/.aws/config should have an entry which looks like:</p><p>[profile cluster] region = us-east-1 output = text</p>
<p>&quot;cluster&quot; is the name which has to be used in the cluster configuration. The region has to be the current one. The output has to be &quot;text&quot;.</p>
<p>(optional, string, default &quot;default&quot;)</p> <p><b>hostedzoneid</b></p>
<p>Hosted zone ID of Route 53. This is the table of the Route 53 record.</p><p>(required, string, no default)</p> <p><b>fullname</b></p>
<p>The full name of the service which will host the IP address. Example: service.cloud.example.corp. Note: The trailing dot is important to Route53!</p><p>(required, string, no default)</p> <p><b>ip</b></p>
<p>IP (local (default), public or secondary private IP address (e.g. 10.0.0.1).</p><p>A secondary private IP can be setup with the awsvip agent.</p>
<p>(optional, string, default &quot;local&quot;)</p> <p><b>ttl</b></p>
<p>Time to live for Route53 ARECORD</p><p>(optional, string, default &quot;10&quot;)</p> <p><b>curl_retries</b></p>
<p>curl retries before failing</p><p>(optional, integer, default 4)</p> <p><b>curl_sleep</b></p>
<p>curl sleep between tries</p><p>(optional, integer, default 3)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 180s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 180s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 180s. Suggested interval: 300s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a aws-vpc-route53 resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_aws-vpc-route53 ocf:heartbeat:aws-vpc-route53 \
  params \
    hostedzoneid=<i>string</i> \
    fullname=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;180s&quot; interval=&quot;300s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a aws-vpc-route53 resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_aws-vpc-route53 ocf:heartbeat:aws-vpc-route53 \
  hostedzoneid=<i>string</i> \
  fullname=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;180s&quot; interval=&quot;300s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
