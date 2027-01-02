---
title: "ixfrdist.yml(5)"
name: "ixfrdist-yml"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ixfrdist-yml/"
description: "ixfrdist.yml – The ixfrdist configuration file"
---

<p>ixfrdist.yml – The ixfrdist configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>ixfrdist.yml</code></pre><h2>DESCRIPTION</h2>
<p><b>ixfrdist</b> reads its configuration from a YAML file. By default, this file is called <i>ixfrdist.yml</i> and is read from the directory configured as <i>SYSCONFDIR</i> when building the software. This directory is usually one of <i>/etc/pdns</i>, <i>/etc/powerdns</i>. Run <i>ixfrdist --help</i> to see the default.</p> <h2>EXAMPLE</h2> 
<pre>listen:
  - 192.0.2.2
  - '[2001:DB8:ABCD::2]:5300'
  - 127.0.0.1
acl:
  - 127.0.0.1
  - '192.0.2.0/24'
  - '2001:DB8:ABCD:1234::/64'
work-dir: /var/lib/ixfrdist
uid: ixfrdist
gid: ixfrdist
domains:
  - domain: example.com
    master: 192.0.2.18:5301
    max-soa-refresh: 1800
    notify:
      - 192.0.3.1
      - 192.0.3.2:5301
  - domain: example.net
    master: 2001:DB8:ABCD::2
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>listen</b></dt> 
<dd>The list of addresses to listen on. <b>ixfrdist</b> listens on both TCP and UDP. When no port is specified, 53 is used. When specifying ports for IPv6, use the &quot;bracket&quot; notation. By default, <b>ixfrdist</b> listens on <b>127.0.0.1:53</b> and <b>[::1]:53</b>.</dd> 
<dt><b>acl</b></dt> 
<dd>A list of netmasks that are allowed to query <b>ixfrdist</b> and request AXFRs and IXFRs Entries without a netmask will be interpreted as a single address. By default, the ACL is set is <b>127.0.0.0/8</b> and <b>::1/128</b>.</dd> 
<dt><b>axfr-max-records</b></dt> 
<dd>Maximum number of records allowed in an AXFR transaction requested by <b>ixfrdist</b>. This may prevent untrusted sources from using all the process memory. By default, this setting is <b>0</b>, which means &quot;unlimited&quot;.</dd> 
<dt><b>axfr-timeout</b></dt> 
<dd>Timeout in seconds an AXFR transaction requested by <b>ixfrdist</b> may take. Increase this when the network to the authoritative servers is slow or the domains are very large and you experience timeouts. Defaults to 20.</dd> 
<dt><b>failed-soa-retry</b></dt> 
<dd>Time in seconds between retries of the SOA query for a zone we have never transferred. Defaults to 30.</dd> 
<dt><b>compress</b></dt> 
<dd>Whether record compression should be enabled, leading to smaller answers at the cost of an increased CPU and memory usage. Defaults to false.</dd> 
<dt><b>work-dir</b></dt> 
<dd>The directory where the domain data is stored. When not set, the current working directory is used. This working directory has the following structure: <b>work-dir/ZONE/SERIAL</b>, e.g. <b>work-dir/rpz.example./2018011902</b>. It is highly recommended to set this option, as the current working directory might change between invocations. This directory must be writable for the user or group <b>ixfrdist</b> runs as.</dd> 
<dt><b>keep</b></dt> 
<dd>Amount of older copies/IXFR diffs to keep for every domain. This is set to 20 by default.</dd> 
<dt><b>tcp-in-threads</b></dt> 
<dd>Number of threads to spawn for TCP connections (AXFRs) from downstream hosts. This limits the number of concurrent AXFRs to clients. Set to 10 by default.</dd> 
<dt><b>gid</b></dt> 
<dd>Group name or numeric ID to drop privileges to after binding the listen sockets. By default, <b>ixfrdist</b> runs as the user that started the process.</dd> 
<dt><b>uid</b></dt> 
<dd>User name or numeric ID to drop privileges to after binding the listen sockets. By default, <b>ixfrdist</b> runs as the user that started the process.</dd> 
<dt><b>domains</b></dt> 
<dd>A list of domains to redistribute. This option is mandatory.</dd>
</dl> <dl> 
<dt><b>domain</b></dt> 
<dd>The domain name to transfer from the <b>master</b>. Mandatory.</dd> 
<dt><b>master</b></dt> 
<dd>IP address of the server to transfer this domain from. Mandatory.</dd> 
<dt><b>max-soa-refresh</b></dt> 
<dd>Cap the refresh time to the given maximum (in seconds). Optional.</dd> 
<dt><b>notify</b></dt> 
<dd>The list of destinations to send NOTIFY to. Optional.</dd>
</dl>
<dl> 
<dt><b>webserver-address</b></dt> 
<dd>IP address to listen on for the built-in webserver. When not set, no webserver is started.</dd> 
<dt><b>webserver-acl</b></dt> 
<dd>A list of networks that are allowed to access the <b>ixfrdist</b> webserver. Entries without a netmask will be interpreted as a single address. By default, this list is set to <b>127.0.0.0/8</b> and <b>::1/128</b>.</dd> 
<dt><b>webserver-loglevel</b></dt> 
<dd>How much the webserver should log: 'none', 'normal' or 'detailed'. When logging, each log-line contains the UUID of the request, this allows finding errors caused by certain requests. With 'none', nothing is logged except for errors. With 'normal' (the default), one line per request is logged in the style of the common log format:</dd>
</dl> 
<pre>[NOTICE] [webserver] 46326eef-b3ba-4455-8e76-15ec73879aa3 127.0.0.1:57566 &quot;GET /metrics HTTP/1.1&quot; 200 1846
</pre>
<p>with 'detailed', the full requests and responses (including headers) are logged along with the regular log-line from 'normal'.</p><h2>SEE ALSO</h2>
<p><b>ixfrdist(1)</b></p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
