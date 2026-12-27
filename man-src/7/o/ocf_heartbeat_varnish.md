---
title: "ocf_heartbeat_varnish(7)"
name: "ocf_heartbeat_varnish"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_varnish/"
description: "ocf_heartbeat_varnish – Manage a Varnish instance"
---

<p>ocf_heartbeat_varnish – Manage a Varnish instance</p> <h2>SYNOPSIS</h2>
<pre><code>varnish [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>The Varnish Resource Agent can manage several varnishd instances throughout the cluster. It does so by creating a unique PID file and requires a unique listen address and name for each instance.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>config</b></p>
<p>The VCL configuration file that Varnish should manage, for example &quot;/etc/varnish/default.vcl&quot;.</p><p>(unique, required, string, no default)</p> <p><b>name</b></p>
<p>Override the name of the instance that should be given to Varnish (defaults to the resource identifier).</p><p>(unique, optional, string, default &quot;RESOURCE_ID&quot;)</p> <p><b>pid</b></p>
<p>Write the process's PID to the specified file. The default will include the specified name, i.e.: &quot;/var/run/varnish_production.pid&quot;. Unlike what this help message shows, it is most likely not necessary to change this parameter.</p><p>(unique, optional, string, default &quot;/var/run/varnishd_RESOURCE_ID.pid&quot;)</p> <p><b>listen_address</b></p>
<p>Listen on this address:port, for example &quot;192.168.1.1:80&quot;</p><p>(unique, optional, string, default &quot;0.0.0.0:80&quot;)</p> <p><b>mgmt_address</b></p>
<p>Provide a management interface, for example &quot;127.0.0.1:2222&quot;</p><p>(unique, required, string, no default)</p> <p><b>ttl</b></p>
<p>Specify a hard minimum time to live for cached documents.</p><p>(optional, integer, default 600)</p> <p><b>varnish_user</b></p>
<p>Specify the name of an unprivileged user to which the child process should switch before it starts accepting connections.</p><p>(optional, string, default &quot;varnish&quot;)</p> <p><b>varnish_group</b></p>
<p>Specify the name of an unprivileged group to which the child process should switch before it starts accepting connections.</p><p>(optional, string, default &quot;varnish&quot;)</p> <p><b>backend_type</b></p>
<p>Use the specified storage backend. Valid options are 'malloc' for memory and 'file' for a file backend.</p><p>(optional, string, default &quot;malloc&quot;)</p> <p><b>backend_size</b></p>
<p>Specify the size of the backend. For example &quot;1G&quot;.</p><p>(optional, string, default &quot;1G&quot;)</p> <p><b>backend_file</b></p>
<p>Specify the backend filename if you use backend_type file. For example /var/lib/varnish/mybackend.bin</p><p>(unique, optional, string, default &quot;/var/lib/varnish/RESOURCE_ID.bin&quot;)</p> <p><b>threads_pools</b></p>
<p>Number of worker thread pools. Each pool has the minimum, maximum and timeout values configured in the thread_pool_min, thread_pool_max and thread_pool_timeout parameters</p><p>(optional, string, default &quot;2&quot;)</p> <p><b>thread_pool_min</b></p>
<p>Start at least min but no more than max worker threads with the specified idle timeout in each pool.</p><p>(optional, string, default &quot;100&quot;)</p> <p><b>thread_pool_max</b></p>
<p>Start at least min but no more than max worker threads with the specified idle timeout in each pool.</p><p>(optional, string, default &quot;3000&quot;)</p> <p><b>thread_pool_timeout</b></p>
<p>Start at least min but no more than max worker threads with the specified idle timeout in each pool.</p><p>(optional, string, default &quot;120&quot;)</p> <p><b>client_binary</b></p>
<p>This is used to control Varnish via a CLI. It's currently only used to check the status of the running child process.</p><p>(optional, string, default &quot;varnishadm&quot;)</p> <p><b>maxfiles</b></p>
<p>Maximum number of open files (for ulimit -n)</p><p>(optional, string, default &quot;131072&quot;)</p> <p><b>max_locked_memory</b></p>
<p>Locked shared memory limit (for ulimit -l)</p><p>(optional, string, default &quot;82000&quot;)</p> <p><b>secret</b></p>
<p>Path to a file containing a secret used for authorizing access to the management port.</p><p>(optional, string, default &quot;/etc/varnish/secret&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a varnish resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_varnish ocf:heartbeat:varnish \
  params \
    config=<i>string</i> \
    mgmt_address=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a varnish resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_varnish ocf:heartbeat:varnish \
  config=<i>string</i> \
  mgmt_address=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
