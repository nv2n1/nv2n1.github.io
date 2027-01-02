---
title: "Gearman::Objects(3)"
name: "gearman-objects"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-objects/"
description: "Gearman::Objects – a parent class for Gearman::Client and Gearman::Worker"
---

<p>Gearman::Objects – a parent class for Gearman::Client and Gearman::Worker</p> <h2>METHODS</h2> <h3>job_servers([$job_servers])</h3>
<p>Initialize the list of job servers. $job_serversshould be array or array reference of hash references or stringified job servers. If the port number is not provided, 4730 is used as the default. For example:</p>

<pre>    C&lt;&lt; $client-&gt;job_servers('127.0.0.1', { host =&gt; &quot;192.168.1.100&quot;, port =&gt; 4730 }); &gt;&gt;
</pre>
<p><b>return</b> &quot;[job_servers]&quot;</p> <h3>set_job_servers($js)</h3>
<p>set job_servers attribute by canonicalized $js</p> <h3>canonicalize_job_servers($js)</h3>
<p>$js a string, hash reference or array reference of aforementioned.</p>
<p>Hash reference should contain at least host key.</p>
<p>All keys: host, port (4730 on default), use_ssl, ca_file, cert_file, key_file, socket_cb</p>
<p><b>return</b> [canonicalized list]</p> <h3>func($func)</h3>
<p><b>return</b> &quot;join $prefix_separator, $prefix, $func&quot;</p> <h3>prefix([$prefix])</h3>
<p>get/set the namespace / prefix for the function names.</p> <h3>prefix_separator([$separator])</h3>
<p>getter/setter</p>
<p>default: &quot;\t&quot;</p>
<p><i>If gearmand uses memcached persistent queue type, override default separator to insure jobs recovery</i></p> <h3>socket($js, [$timeout])</h3>
<p>depends on &quot;use_ssl&quot; prepare IO::Socket::IP or IO::Socket::SSL</p>
<ul> <li>$host_port peer address</li> <li>$timeout default: 1</li>
</ul>
<p><b>return</b> depends on &quot;use_ssl&quot; IO::Socket::(IP|SSL) on success</p> <h3>sock_nodelay($sock)</h3>
<p>set TCP_NODELAY on $sock, die on failure</p>
