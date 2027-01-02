---
title: "Rex::Commands::Sysctl(3)"
name: "rex-commands-sysctl"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-sysctl/"
description: "Rex::Commands::Sysctl – Manipulate sysctl"
---

<p>Rex::Commands::Sysctl – Manipulate sysctl</p> <h2>DESCRIPTION</h2>
<p>With this module you can set and get sysctl parameters.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Sysctl;
 my $data = sysctl "net.ipv4.tcp_keepalive_time";
 sysctl "net.ipv4.tcp_keepalive_time" =&gt; 1800;</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>sysctl($key [, $val [, %options]])</h3>
<p>This function will read the sysctl key $key.</p>
<p>If $val is given, then this function will set the sysctl key $key.</p>

<pre> task &quot;tune&quot;, &quot;server01&quot;, sub {
   if( sysctl(&quot;net.ipv4.ip_forward&quot;) == 0 ) {
     sysctl &quot;net.ipv4.ip_forward&quot; =&gt; 1;
   }
 };
</pre>
<p>If both $val and ensure option are used, the sysctl key is modified and the value may persist in /etc/sysctl.conf depending if ensure option is &quot;present&quot; or &quot;absent&quot;.</p>
<p>With ensure =&gt; &quot;present&quot;, if the key already exists in the file, it will be updated to the new value.</p>

<pre> task &quot;forwarding&quot;, &quot;server01&quot;, sub {
   sysctl &quot;net.ipv4.ip_forward&quot; =&gt; 1, ensure =&gt; &quot;present&quot;;
 }
</pre>
