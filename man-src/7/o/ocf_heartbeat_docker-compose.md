---
title: "ocf_heartbeat_docker-compose(7)"
name: "ocf_heartbeat_docker-compose"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_docker-compose/"
description: "ocf_heartbeat_docker-compose – This script manages docker services using docker-compose."
---

<p>ocf_heartbeat_docker-compose – This script manages docker services using docker-compose.</p> <h2>SYNOPSIS</h2>
<pre><code>docker-compose [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Manages docker services using docker-compose as an OCF resource in an High Availability setup. It relies on a well-tested docker compose YAML file which distributed on an identical location on all cluster nodes.</p>
<p>Caveat: 1. A YAML file (docker-compose.yml) and an optional Dockerfile must be provided in a working directory. 2. It is suggested to test run the docker-compose and verify on all cluster nodes before enabling this agent.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binpath</b></p>
<p>The docker-composer binary path. For example, &quot;/usr/bin/docker-compose&quot;</p><p>(optional, string, default &quot;/usr/bin/docker-compose&quot;)</p> <p><b>dirpath</b></p>
<p>The directory contains docker compose yaml file. For example, &quot;/data/docker&quot;</p><p>(required, string, no default)</p> <p><b>ymlfile</b></p>
<p>The docker-compose yaml file. For example, &quot;docker-compose.yml&quot;</p><p>(optional, string, default &quot;docker-compose.yml&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 240s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a docker-compose resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_docker-compose ocf:heartbeat:docker-compose \
  params \
    dirpath=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a docker-compose resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_docker-compose ocf:heartbeat:docker-compose \
  dirpath=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
