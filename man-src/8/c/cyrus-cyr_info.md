---
title: "cyrus-cyr_info(8)"
name: "cyrus-cyr_info"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyr_info/"
description: "cyr_info – Cyrus IMAP documentation"
---

<p>cyr_info – Cyrus IMAP documentation</p>
<p>General cyrus inspection tool</p> <h2>SYNOPSIS</h2>
<pre><code>cyr_info [OPTIONS] conf
cyr_info [OPTIONS] conf-default
cyr_info [OPTIONS] conf-all
cyr_info [OPTIONS] conf-lint
cyr_info [OPTIONS] proc</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_info</b> is a tool for getting information from Cyrus. The intent is to extend this tool with useful commands to make managing and configuring Cyrus easier.</p>
<p><b>cyr_info</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p><b>cyr_info</b> provides the following sub-commands:</p> <dl> 
<dt><b>conf</b></dt> 
<dd>Print the configuration options which have been set to a value other than their default, and their value. <p>With <b>-s version</b>, configuration options whose behaviour has changed since <i>version</i> will be highlighted.</p> </dd>
</dl><dl> 
<dt><b>conf-all</b></dt> 
<dd>Print ALL configuration options and their configured values (including those using their default value). This command shows which options will be in effect at runtime. <p>With <b>-s version</b>, configuration options which have been added or whose behaviour has changed since <i>version</i> will be highlighted.</p> </dd>
</dl><dl> 
<dt><b>conf-default</b></dt> 
<dd>Print the default values for all available configuration options. <p>With <b>-s version</b>, configuration options which have been added or whose behaviour has changed since <i>version</i> will be highlighted.</p> </dd>
</dl><dl> 
<dt><b>conf-lint</b></dt> 
<dd>Print only configuration options which are NOT recognised. This command should not print anything. It uses cyrus.conf to find the names of configured services to avoid displaying any known configuration options for the named service.</dd>
</dl><dl> 
<dt><b>proc</b></dt> 
<dd>Print active processes that <i><a href="/docs/linux/man/8-master/">master</a>(8)</i> is managing.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-M config-file</b></dt> 
<dd>Read service specifications from <i>config-file</i> (cyrus.conf format).</dd>
</dl><dl> 
<dt><b>-n name, --service=name</b></dt> 
<dd>Read the configuration as if for the service named <i>name</i>.</dd>
</dl><dl> 
<dt><b>-s version, --since=version</b></dt> 
<dd>Highlight configuration options that have been added or whose behaviour has been modified since <i>version</i>. Use this option after a server upgrade, specifying your previous version, to find which options you need to review and maybe change before starting up the upgraded server. <p>For use with the <b>conf</b>, <b>conf-all</b>, and <b>conf-default</b> sub-commands.</p> </dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>cyr_info</b> <i>proc</i>
</pre>
<p>List the active processes that master is managing</p>
<pre><b>cyr_info</b> <i>conf-lint</i>
</pre>
<p>Lint the configuration for unrecognized settings.</p><h2>HISTORY</h2>
<p>This command was introduced in version 3.0.</p> <h2>FILES</h2>
<p>/etc/imapd.conf, /etc/cyrus.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
