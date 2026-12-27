---
title: "ocf_heartbeat_symlink(7)"
name: "ocf_heartbeat_symlink"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_symlink/"
description: "ocf_heartbeat_symlink – Manages a symbolic link"
---

<p>ocf_heartbeat_symlink – Manages a symbolic link</p> <h2>SYNOPSIS</h2>
<pre><code>symlink [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent that manages a symbolic link (symlink).</p>
<p>It is primarily intended to manage configuration files which should be enabled or disabled based on where the resource is running, such as cron job definitions and the like.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>link</b></p>
<p>Full path of the symbolic link to be managed. This must obviously be in a filesystem that supports symbolic links.</p><p>(required, string, no default)</p> <p><b>target</b></p>
<p>Full path to the link target (the file or directory which the symlink points to).</p><p>(required, string, no default)</p> <p><b>backup_suffix</b></p>
<p>A suffix to append to any files that the resource agent moves out of the way because they clash with &quot;link&quot;.</p><p>If this is unset (the default), then the resource agent will simply refuse to create a symlink if it clashes with an existing file.</p>
<p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 15s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 15s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 15s. Suggested interval: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a symlink resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_symlink ocf:heartbeat:symlink \
  params \
    link=<i>string</i> \
    target=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;15s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a symlink resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_symlink ocf:heartbeat:symlink \
  link=<i>string</i> \
  target=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;15s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
