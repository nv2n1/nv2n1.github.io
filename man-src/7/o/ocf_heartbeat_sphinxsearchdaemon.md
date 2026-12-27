---
title: "ocf_heartbeat_sphinxsearchdaemon(7)"
name: "ocf_heartbeat_sphinxsearchdaemon"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_sphinxsearchdaemon/"
description: "ocf_heartbeat_SphinxSearchDaemon – Manages the Sphinx search daemon."
---

<p>ocf_heartbeat_SphinxSearchDaemon – Manages the Sphinx search daemon.</p> <h2>SYNOPSIS</h2>
<pre><code>SphinxSearchDaemon [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a searchd Resource Agent. It manages the Sphinx Search Daemon.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>config</b></p>
<p>searchd configuration file</p><p>(unique, optional, string, default &quot;/etc/sphinx/sphinx.conf&quot;)</p> <p><b>searchd</b></p>
<p>searchd binary</p><p>(optional, string, default &quot;/usr/local/bin/searchd&quot;)</p> <p><b>search</b></p>
<p>Search binary for functional testing in the monitor action.</p><p>(optional, string, default &quot;/usr/local/bin/search&quot;)</p> <p><b>testQuery</b></p>
<p>Test query for functional testing in the monitor action. The query does not need to match any documents in the index. The purpose is merely to test whether the search daemon is is able to query its indices and respond properly.</p><p>(optional, string, default &quot;Heartbeat_Monitor_Query_Match_string&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a SphinxSearchDaemon resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_SphinxSearchDaemon ocf:heartbeat:SphinxSearchDaemon \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a SphinxSearchDaemon resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_SphinxSearchDaemon ocf:heartbeat:SphinxSearchDaemon \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
