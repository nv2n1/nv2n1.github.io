---
title: "audisp-filter(8)"
name: "audisp-filter"
section: "8"
letter: "a"
url: "/docs/linux/man/8-audisp-filter/"
description: "audisp-filter – plugin to filter audit events and forward them to other plugins"
---

<p>audisp-filter – plugin to filter audit events and forward them to other plugins</p> <h2>SYNOPSIS</h2>
<pre><code>audisp-filter MODE CONFIG_FILE BINARY [ BINARY_ARGS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>audisp-filter</b> is an audit event dispatcher plugin designed to filter out specific events based on its provided configuration. Moreover, it possesses the capability to forward the remaining logs to other plugins. The plugin is universally compatible, allowing seamless integration with any existing audit plugin that expects audit messages on its standard input. Currently it supports the following arguments:</p> <dl> 
<dt><b>MODE</b></dt> 
<dd>The operational mode can be either allowlist or blocklist. In allowlist mode, the plugin forwards everything except for events that match the specified ausearch expressions in the configuration. Conversely, in blocklist mode, it refrains from forwarding anything except for events listed in the configuration.</dd> 
<dt><b>CONFIG_FILE</b></dt> 
<dd>Path to the main configuration file containing ausearch expressions.</dd> 
<dt><b>BINARY</b></dt> 
<dd>Path to an external program that will consistently receive filtered audit events through its standard input.</dd> 
<dt><b>BINARY_ARGS</b></dt> 
<dd>Optionally, you can pass additional arguments to the external program.</dd>
</dl>  <h2>CONFIGURATION AND RULES EVALUATION</h2>
<p>Every single plugin that wants to benefit from the event filtering capability needs to create its own configuration file. It's a good practice to place this file inside the audit config directory, following the naming convention audisp-filter-pluginname.conf, for instance, <b>audisp-filter-syslog.conf</b> to filter audit events before sending them to syslog.</p>
<p>Each line within a configuration represents an ausearch-expression (5). Internally, these expressions are joined using the OR operator. Therefore, every expression is substituted with (PE || CE), where PE represents the previous expression and CE denotes the current expression being processed. Lines starting with a <b>'#'</b> character are treated as comments and do not influence the final rule set.</p>
<p>Upon the creation of an audit event, the filtering engine goes through the list of expressions, constructing the final expression representing our rule set. The event in question will be searched using this expression. The decision to forward an audit event to the configured binary depends on two factors: the operational mode of audisp-filter and whether the expression matches the ongoing event.</p>
 <h2>EXAMPLE</h2>
<p>Example1: Do not syslog audit events containing unsuccessful openat syscalls.</p>
<p>First, in the plugin config, make sure that operation mode is set to allowlist, the binary points to /sbin/audispFyslog and provide any additional arguments if needed. Next, create the plugin specific config file with the content below. Before enabling the audit plugin, always make sure the syntax is correct. This can be checked by calling audisp-filter --check path/to/config/file.</p>
<p><b>(type r= SYSCALL &amp;&amp; syscall i= openat &amp;&amp; success r= yes)</b></p>

 <h2>FILES</h2>
<p>/etc/audit/plugins/filter.conf /etc/audit/auditd.conf</p> <h2>SEE ALSO</h2>
<p><b>auditd.conf</b>(8), <b><a href="/docs/linux/man/5-ausearch-expression/">ausearch-expression</a></b>(5), <b>auditd-plugins</b>(5).</p> <h2>AUTHOR</h2>
<p>Attila Lakatos</p>
