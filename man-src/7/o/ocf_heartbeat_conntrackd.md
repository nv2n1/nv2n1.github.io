---
title: "ocf_heartbeat_conntrackd(7)"
name: "ocf_heartbeat_conntrackd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_conntrackd/"
description: "ocf_heartbeat_conntrackd – This resource agent manages conntrackd"
---

<p>ocf_heartbeat_conntrackd – This resource agent manages conntrackd</p> <h2>SYNOPSIS</h2>
<pre><code>conntrackd [start | stop | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Promotable OCF Resource Agent for conntrackd</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Name of the conntrackd executable. If conntrackd is installed and available in the default PATH, it is sufficient to configure the name of the binary For example &quot;my-conntrackd-binary-version-0.9.14&quot; If conntrackd is installed somewhere else, you may also give a full path For example &quot;/packages/conntrackd-0.9.14/sbin/conntrackd&quot;</p><p>(optional, string, default &quot;conntrackd&quot;)</p> <p><b>config</b></p>
<p>Full path to the conntrackd.conf file. For example &quot;/packages/conntrackd-0.9.14/etc/conntrackd/conntrackd.conf&quot;</p><p>(optional, string, default &quot;/etc/conntrackd/conntrackd.conf&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 30s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 30s.</p>
<p><b>notify</b></p>
<p>Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>monitor (Unpromoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 20s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a conntrackd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_conntrackd ocf:heartbeat:conntrackd \
  op monitor timeout=&quot;20s&quot; interval=&quot;20s&quot; role=&quot;Unpromoted&quot; \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; role=&quot;Promoted&quot; </pre>  <pre>ms ms_conntrackd p_conntrackd \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a conntrackd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_conntrackd ocf:heartbeat:conntrackd \
  op monitor timeout=&quot;20s&quot; interval=&quot;20s&quot; role=&quot;Unpromoted&quot; \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; role=&quot;Promoted&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
