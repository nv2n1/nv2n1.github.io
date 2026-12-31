---

title: "pdns_server(1)"
name: "pdns_server"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdns_server/"
description: "pdns_server – The PowerDNS Authoritative Nameserver"
---

<p>pdns_server – The PowerDNS Authoritative Nameserver</p> <h2>SYNOPSIS</h2>
<pre><code>pdns_server [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>The PowerDNS Authoritative Server is a versatile nameserver which supports a large number of backends. These backends can either be plain zone files or be more dynamic in nature. Please see the online documentation for more information.</p> <h2>OPTIONS</h2>
<p>See the online documentation for all options. The most important ones are:</p> <dl> 
<dt><b>--daemon</b></dt> 
<dd>Indicate if the server should run in the background as a real daemon, or in the foreground.</dd> 
<dt><b>--guardian</b></dt> 
<dd>Run <b>pdns_server</b> inside a guardian. This guardian monitors the performance of the inner <b>pdns_server</b> instance. It is also this guardian that <b>pdns_control</b> talks to.</dd> 
<dt><b>--control-console</b></dt> 
<dd>Run the server in a special monitor mode. This enables detailed logging and exposes the raw control socket.</dd> 
<dt><b>--loglevel<b>=</b></b><i><b>&lt;LEVEL&gt;</b></i></dt> 
<dd>Set the logging level.</dd> 
<dt><b>--config</b></dt> 
<dd>Show the current configuration. There are three optional values:</dd>
</dl> <dl> 
<dt><b>--config<b>=</b></b><i><b>default</b></i></dt> 
<dd>show the default configuration.</dd> 
<dt><b>--config<b>=</b></b><i><b>diff</b></i></dt> 
<dd>show modified options in the current configuration.</dd> 
<dt><b>--config<b>=</b></b><i><b>check</b></i></dt> 
<dd>parse the current configuration, with error checking.</dd>
</dl>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display the list of all the available options.</dd>
</dl><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pdns_control/">pdns_control</a>(1), pdnsutil(1), <i>https://doc.powerdns.com/</i></p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
