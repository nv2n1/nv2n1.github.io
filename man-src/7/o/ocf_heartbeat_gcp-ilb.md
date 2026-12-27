---
title: "ocf_heartbeat_gcp-ilb(7)"
name: "ocf_heartbeat_gcp-ilb"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_gcp-ilb/"
description: "ocf_heartbeat_gcp-ilb – Replies to health checks from Google Cloud"
---

<p>ocf_heartbeat_gcp-ilb – Replies to health checks from Google Cloud</p> <h2>SYNOPSIS</h2>
<pre><code>gcp-ilb [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent that wraps /usr/bin/nc or /usr/bin/socat to reply to health checks in Google Cloud. See https://cloud.google.com/load-balancing/docs/health-checks for more information.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>port</b></p>
<p>Listening port for health-check probes. Default: 60000</p><p>(optional, string, default &quot;60000&quot;)</p> <p><b>cat</b></p>
<p>Location of netcat (default: /usr/bin/nc ) or socat (default: /usr/bin/socat ). If present, is used /usr/bin/socat. The recommended binary is socat, present in the following minimum versions if the package resource-agents: - SLES 12 SP4/SP5: resource-agents-4.3.018.a7fb5035-3.30.1. - SLES 15/15 SP1: resource-agents-4.3.0184.6ee15eb2-4.13.1.</p><p>(optional, string, default &quot;nc&quot;)</p> <p><b>log_enable</b></p>
<p>Logging with an external application is enabled (accepts &quot;true&quot; or &quot;false&quot;). The defaults are configured to call &quot;gcloud logging&quot; (see: https://cloud.google.com/sdk/gcloud/reference/logging).</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>log_cmd</b></p>
<p>External logging command. The defaults are configured to call &quot;gcloud logging&quot; (see: https://cloud.google.com/sdk/gcloud/reference/logging). This parameter should only have the binary that can be validated (e.g., gcloud). The rest of the command is formed with the additional parameters and the message being logged as follows: - log_cmd + log_params + &quot;The message being logged&quot; + log_end_params Using the gcloud command for Stackdriver logging, the parameters would be: - log_cmd = gcloud - log_params = logging write GCPILB - &quot;This is a message being sent by the app&quot; - log_end_params = (nothing in this case, this is reserved for use with other tools) Which would result in this valid command (where GCPILB is the name of the log): gcloud logging write GCPILB &quot;This is a message being sent by the app&quot;</p><p>NOTE: Only the binary is validated for existence and no further checks are performed. The assumption is that only administrators with root access can configure this tool.</p>
<p>(optional, string, default &quot;gcloud&quot;)</p> <p><b>log_params</b></p>
<p>Additional input for the logging application. See explanation for log_cmd</p><p>(optional, string, default &quot;logging write GCPILB&quot;)</p> <p><b>log_end_params</b></p>
<p>Additional input for the logging application. Placed after the message being logged.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 10s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 30s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a gcp-ilb resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_gcp-ilb ocf:heartbeat:gcp-ilb \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;30s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a gcp-ilb resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_gcp-ilb ocf:heartbeat:gcp-ilb \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;30s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
