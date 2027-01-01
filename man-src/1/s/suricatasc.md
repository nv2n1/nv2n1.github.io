---
title: "suricatasc(1)"
name: "suricatasc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-suricatasc/"
description: "suricatasc – Tool to interact via unix socket"
---

<p>suricatasc – Tool to interact via unix socket</p> <h2>SYNOPSIS</h2>
<pre><code>suricatasc [OPTIONS] [SOCKET]</code></pre><h2>DESCRIPTION</h2>
<p>Suricata socket control tool</p> <h2>SOCKET</h2>
<p>Optional path to Suricata unix socket</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose output</dd>
</dl><dl> 
<dt><b>-c, --command &lt;COMMAND&gt;</b></dt> 
<dd>Execute command and return JSON</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print help</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>shutdown</b></dt> 
<dd>Shut Suricata instance down.</dd>
</dl><dl> 
<dt><b>command-list</b></dt> 
<dd>List available commands.</dd>
</dl><dl> 
<dt><b>help</b></dt> 
<dd>Get help about the available commands.</dd>
</dl><dl> 
<dt><b>version</b></dt> 
<dd>Print the version of Suricata instance.</dd>
</dl><dl> 
<dt><b>uptime</b></dt> 
<dd>Display the uptime of Suricata.</dd>
</dl><dl> 
<dt><b>running-mode</b></dt> 
<dd>Display running mode. This can either be <i>workers</i>, <i>autofp</i> or <i>single</i>.</dd>
</dl><dl> 
<dt><b>capture-mode</b></dt> 
<dd>Display the capture mode. This can be either of <i>PCAP_DEV</i>, <i>PCAP_FILE</i>, <i>PFRING(DISABLED)</i>, <i>NFQ</i>, <i>NFLOG</i>, <i>IPFW</i>, <i>ERF_FILE</i>, <i>ERF_DAG</i>, <i>AF_PACKET_DEV</i>, <i>NETMAP(DISABLED)</i>, <i>UNIX_SOCKET</i> or <i>WINDIVERT(DISABLED)</i>.</dd>
</dl><dl> 
<dt><b>conf-get &lt;variable&gt;</b></dt> 
<dd>Get configuration value for a given variable. Variable to be provided can be either of the configuration parameters that are written in suricata.yaml.</dd>
</dl><dl> 
<dt><b>dump-counters</b></dt> 
<dd>Dump Suricata's performance counters.</dd>
</dl><dl> 
<dt><b>ruleset-reload-rules</b></dt> 
<dd>Reload the ruleset and wait for completion.</dd>
</dl><dl> 
<dt><b>reload-rules</b></dt> 
<dd>Alias .. describe <i>ruleset-reload-rules</i>.</dd>
</dl><dl> 
<dt><b>ruleset-reload-nonblocking</b></dt> 
<dd>Reload ruleset and proceed without waiting.</dd>
</dl><dl> 
<dt><b>ruleset-reload-time</b></dt> 
<dd>Return time of last reload.</dd>
</dl><dl> 
<dt><b>ruleset-stats</b></dt> 
<dd>Display the number of rules loaded and failed.</dd>
</dl><dl> 
<dt><b>ruleset-failed-rules</b></dt> 
<dd>Display the list of failed rules.</dd>
</dl><dl> 
<dt><b>register-tenant-handler &lt;id&gt; &lt;htype&gt; [hargs]</b></dt> 
<dd>Register a tenant handler with the specified mapping.</dd>
</dl><dl> 
<dt><b>unregister-tenant-handler &lt;id&gt; &lt;htype&gt; [hargs]</b></dt> 
<dd>Unregister a tenant handler with the specified mapping.</dd>
</dl><dl> 
<dt><b>register-tenant &lt;id&gt; &lt;filename&gt;</b></dt> 
<dd>Register tenant with a particular ID and filename.</dd>
</dl><dl> 
<dt><b>reload-tenant &lt;id&gt; [filename]</b></dt> 
<dd>Reload a tenant with specified ID. A filename to a tenant yaml can be specified. If it is omitted, the original yaml that was used to load / last reload the tenant is used.</dd>
</dl><dl> 
<dt><b>reload-tenants</b></dt> 
<dd>Reload all registered tenants by reloading their yaml.</dd>
</dl><dl> 
<dt><b>unregister-tenant &lt;id&gt;</b></dt> 
<dd>Unregister tenant with a particular ID.</dd>
</dl><dl> 
<dt><b>add-hostbit &lt;ipaddress&gt; &lt;hostbit&gt; &lt;expire&gt;</b></dt> 
<dd>Add hostbit on a host IP with a particular bit name and time of expiry.</dd>
</dl><dl> 
<dt><b>remove-hostbit &lt;ipaddress&gt; &lt;hostbit&gt;</b></dt> 
<dd>Remove hostbit on a host IP with specified IP address and bit name.</dd>
</dl><dl> 
<dt><b>list-hostbit &lt;ipaddress&gt;</b></dt> 
<dd>List hostbit for a particular host IP.</dd>
</dl><dl> 
<dt><b>reopen-log-files</b></dt> 
<dd>Reopen log files to be run after external log rotation.</dd>
</dl><dl> 
<dt><b>memcap-set &lt;config&gt; &lt;memcap&gt;</b></dt> 
<dd>Update memcap value of a specified item.</dd>
</dl><dl> 
<dt><b>memcap-show &lt;config&gt;</b></dt> 
<dd>Show memcap value of a specified item.</dd>
</dl><dl> 
<dt><b>memcap-list</b></dt> 
<dd>List all memcap values available.</dd>
</dl><dl> 
<dt><b>get-flow-stats-by-id &lt;flow_id&gt;</b></dt> 
<dd>Display information for a specific flow using <b>flow_id</b> values.</dd>
</dl><h2>PCAP MODE COMMANDS</h2> <dl> 
<dt><b>pcap-file &lt;file&gt; &lt;dir&gt; [tenant] [continuous] [delete-when-done]</b></dt> 
<dd>Add pcap files to Suricata for sequential processing. The generated log/alert files will be put into the directory specified as second argument. Make sure to provide absolute path to the files and directory. It is acceptable to add multiple files without waiting the result.</dd>
</dl><dl> 
<dt><b>pcap-file-continuous &lt;file&gt; &lt;dir&gt; [tenant] [delete-when-done]</b></dt> 
<dd>Add pcap files to Suricata for sequential processing. Directory will be monitored for new files being added until there is a use of <b>pcap-interrupt</b> or directory is moved or deleted.</dd>
</dl><dl> 
<dt><b>pcap-file-number</b></dt> 
<dd>Number of pcap files waiting to get processed.</dd>
</dl><dl> 
<dt><b>pcap-file-list</b></dt> 
<dd>List of queued pcap files.</dd>
</dl><dl> 
<dt><b>pcap-last-processed</b></dt> 
<dd>Processed time of last file in milliseconds since epoch.</dd>
</dl><dl> 
<dt><b>pcap-interrupt</b></dt> 
<dd>Terminate the current state by interrupting directory processing.</dd>
</dl><dl> 
<dt><b>pcap-current</b></dt> 
<dd>Currently processed file.</dd>
</dl><h2>BUGS</h2>
<p>Please visit Suricata's support page for information about submitting bugs or feature requests.</p> <h2>NOTES</h2> <dl> 
<dt>•</dt> 
<dd>Suricata Home Page</dd>
</dl> <p><i>https://suricata.io/</i></p><dl> 
<dt>•</dt> 
<dd>Suricata Support Page</dd>
</dl> <p><i>https://suricata.io/support/</i></p><h2>COPYRIGHT</h2>
<p>2016-2026, OISF</p>
