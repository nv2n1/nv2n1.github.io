---
title: "grossd(8)"
name: "grossd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grossd/"
description: "grossd – Greylisting of Suspicious Sources - the Server"
---

<p>grossd – Greylisting of Suspicious Sources - the Server</p> <h2>SYNOPSIS</h2>
<pre><code>grossd [-dCDhnrV] [-f config] [{-p|-P} pidfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>grossd</b> is a greylisting server, and more. It's blazingly fast and amazingly resource efficient. It can be configured to query DNSBL databases, and enforce greylisting only for hosts that are found on those databases. It can block hosts that match multiple databases. It can be replicated and run parallel on two servers. It supports Sun Java System Messaging Server, Postfix and Exim. Sendmail Milter implementation needs testing.</p> <h3>Theory of operation</h3>
<p>Gross consists of <b>grossd</b>, the greylisting daemon, and a client library for SJSMS. The server also implements Postfix content filtering protocol.</p>
<p>Upon receiving a request from a client, <b>grossd</b> first validates it. The request includes a triplet (`smtp-client-ip', `sender-address', `recipient-address'). A hash is then calculated and matched against the Bloom filters. If a match is found, and test result does not exceed <b>block_threshold</b> value, <b>grossd</b> sends an OK (STATUS_TRUST) message.</p>
<p>If the triplet is not in the Bloom filters (has not been seen recently,) <b>grossd</b> then runs configured checks against the client information. Based on check results <b>grossd</b> returns the client a result. Possible results are STATUS_TRUST, STATUS_BLOCK and STATUS_GREY. The final response is query protocol specific.</p>
<p>The Bloom filters are updated according the <b>update</b> configuration option. A Bloom filter is a very efficient way to store data. It's a probabilistic data structure, which means that there is a possibility of error when querying the database. False positives are possible, but false negatives are not. This means that there is a possibility that grossd will falsely give an STATUS_TRUST response when a connection should be greylisted. By sizing the bloom filters, you can control the error possibility to meet your needs. The right bloom filter size depends on the number of entries in the database, that is, the retention time versus the number of handled connections.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Create the statefile and exit. The <b>statefile</b> configuration option must be specified in the configuration file.</dd> 
<dt><b>-D</b></dt> 
<dd>Make debugging output more verbose. It can be set twice for maximum verbosity.</dd> 
<dt><b>-d</b></dt> 
<dd>Run <b>grossd</b> on foreground without daemonizing the process. <b>grossd</b> will output to terminal instead of using syslog.</dd> 
<dt><b>-f</b> <i>config</i></dt> 
<dd>Specifies the name of the configuration file. The default is <i>/etc/etc/grossd.conf</i></dd> 
<dt><b>-h</b></dt> 
<dd>Output short usage information and exit.</dd> 
<dt><b>-n</b></dt> 
<dd>Enable dry-run.</dd> 
<dt><b>-P</b> <i>pidfile</i></dt> 
<dd>Bail out if the pidfile already exists. Create pidfile after the check.</dd> 
<dt><b>-p</b> <i>pidfile</i></dt> 
<dd>Create the pidfile. Overwrite if it already exists.</dd> 
<dt><b>-r</b></dt> 
<dd>Disable replication.</dd> 
<dt><b>-V</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/grossd.conf</i></p> <h2>SECURITY CONSIDERATIONS</h2>
<p>Run <b>grossd</b> under some unprivileged user id. If started as root <b>grossd</b> will <b>setuid()</b> itself to nobody's user id. There are no known security flaws but you must not expose <b>grossd</b> to the Internet. It could be used for a DoS against a domain's DNS servers by an attacker as there is no authentication in grossd.</p> <h2>DIAGNOSTICS</h2>
<p><b>grossd</b> daemon exits 0 if success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>Regarding the configuration both the daemon and MTA's, refer to <i>grossd.conf</i>(5)</p>
<p>Gross project site: &lt;https://codeberg.org/bizdelnick/gross&gt;</p>
<p>Bloom filters: &lt;http://en.wikipedia.org/wiki/Bloom_filter&gt;</p>
<p>DNS queries are done asynchronously using c-ares library &lt;http://daniel.haxx.se/projects/c-ares/&gt;.</p> <h2>AUTHORS</h2>
<p>Eino Tuominen and Antti Siira</p>
