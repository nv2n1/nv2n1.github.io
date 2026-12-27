---
title: "ocf_heartbeat_anything(7)"
name: "ocf_heartbeat_anything"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_anything/"
description: "ocf_heartbeat_anything – Manages an arbitrary service"
---

<p>ocf_heartbeat_anything – Manages an arbitrary service</p> <h2>SYNOPSIS</h2>
<pre><code>anything [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a generic OCF RA to manage almost anything.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binfile</b></p>
<p>The full name of the binary to be executed. This is expected to keep running with the same pid and not just do something and exit.</p><p>(required, string, no default)</p> <p><b>cmdline_options</b></p>
<p>Command line options to pass to the binary</p><p>(optional, string, no default)</p> <p><b>workdir</b></p>
<p>The path from where the binfile will be executed.</p><p>(optional, string, no default)</p> <p><b>pidfile</b></p>
<p>File to read/write the PID from/to.</p><p>(optional, string, default &quot;/var/run/anything_RESOURCE_ID.pid&quot;)</p> <p><b>logfile</b></p>
<p>File to write STDOUT to</p><p>(optional, string, default &quot;/dev/null&quot;)</p> <p><b>errlogfile</b></p>
<p>File to write STDERR to</p><p>(optional, string, no default)</p> <p><b>user</b></p>
<p>User to run the command as</p><p>(optional, string, default &quot;root&quot;)</p> <p><b>monitor_hook</b></p>
<p>Command to run in monitor operation</p><p>(optional, string, no default)</p> <p><b>stop_timeout</b></p>
<p>In the stop operation: Seconds to wait for kill -TERM to succeed before sending kill -SIGKILL. Defaults to 2/3 of the stop operation timeout.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a anything resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_anything ocf:heartbeat:anything \
  params \
    binfile=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a anything resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_anything ocf:heartbeat:anything \
  binfile=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
