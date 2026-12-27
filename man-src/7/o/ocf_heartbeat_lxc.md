---
title: "ocf_heartbeat_lxc(7)"
name: "ocf_heartbeat_lxc"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_lxc/"
description: "ocf_heartbeat_lxc – Manages LXC containers"
---

<p>ocf_heartbeat_lxc – Manages LXC containers</p> <h2>SYNOPSIS</h2>
<pre><code>lxc [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Allows LXC containers to be managed by the cluster. Notes for lxc Versions before 1.0.0, where the Container is stopped using kill -PWR instead of lxc-stop: It is 'assumed' that the 'init' system will do an orderly shudown if presented with a 'kill -PWR' signal. On a 'sysvinit' this would require the container to have an inittab file containing &quot;p0::powerfail:/sbin/init 0&quot;</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>container</b></p>
<p>The unique name for this 'Container Instance' e.g. 'test1'.</p><p>(unique, required, string, no default)</p> <p><b>config</b></p>
<p>Absolute path to the file holding the specific configuration for this container e.g. '/etc/lxc/test1/config'.</p><p>(required, string, no default)</p> <p><b>log</b></p>
<p>Absolute path to the container log file</p><p>(optional, string, default &quot;/run/resource-agents/RESOURCE_ID.log&quot;)</p> <p><b>use_screen</b></p>
<p>Provides the option of capturing the 'root console' from the container and showing it on a separate screen. To see the screen output run 'screen -r {container name}' The default value is set to 'false', change to 'true' to activate this option</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 10s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a lxc resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_lxc ocf:heartbeat:lxc \
  params \
    container=<i>string</i> \
    config=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a lxc resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_lxc ocf:heartbeat:lxc \
  container=<i>string</i> \
  config=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
