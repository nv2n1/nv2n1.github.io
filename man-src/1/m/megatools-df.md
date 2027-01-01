---
title: "megatools-df(1)"
name: "megatools-df"
section: "1"
letter: "m"
url: "/docs/linux/man/1-megatools-df/"
description: "megatools df – Show total available, used, or free space in the cloud"
---

<p>megatools df – Show total available, used, or free space in the cloud</p> <h2>SYNOPSIS</h2>
<pre><code>megatools df [--free|--total|--used] [--mb|--gb|-h]</code></pre><h2>DESCRIPTION</h2>
<p>Shows available, used and free space in the cloud in machine or human readable formats.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--total</dt> 
<dd>Show only total available space (free + used).</dd> 
<dt>--free</dt> 
<dd>Show only free space.</dd> 
<dt>--used</dt> 
<dd>Show only used space.</dd> 
<dt>--human , -h</dt> 
<dd>Display file sizes in a human readable format.</dd> 
<dt>--mb</dt> 
<dd>Show in MiB units.</dd> 
<dt>--gb</dt> 
<dd>Show in GiB units.</dd> 
<dt>-u &lt;email&gt; , --username &lt;email&gt;</dt> 
<dd>Account username (email)</dd> 
<dt>-p &lt;password&gt; , --password &lt;password&gt;</dt> 
<dd>Account password</dd> 
<dt>--no-ask-password</dt> 
<dd>Never ask interactively for a password</dd> 
<dt>--reload</dt> 
<dd>Reload filesystem cache</dd> 
<dt>--limit-speed &lt;speed&gt;</dt> 
<dd>Set maximum allowed upload and download speed in KiB/s. This option overrides config file settings. 0 means no limit. When using ParallelTransfers &gt; 1, upload speed limit is applied to each transfer individually.</dd> 
<dt>--proxy &lt;proxy&gt;</dt> 
<dd>Use proxy server to connect to mega.nz. This option overrides config file settings. More information can be found in libcurl documentation at ⟨https://curl.haxx.se/libcurl/c/CURLOPT_PROXY.html⟩. Some acceptable values are:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>none : Disable proxy if it was enabled in the config file.</dd> 
<dt>•</dt> 
<dd>socks5://localhost:9050 : Local SOCKSv5 proxy server</dd> 
<dt>•</dt> 
<dd>socks5h://localhost:9050 : Local SOCKSv5 proxy server with DNS handled by the proxy</dd>
</dl> <dl> 
<dt>--netif &lt;ifname|ip&gt;</dt> 
<dd>Network interface or local IP address used for outgoing connections. You have to specify IP address bound to some of your local network interfaces, when specifying an IP address.</dd> 
<dt>--ip-proto &lt;proto&gt;</dt> 
<dd>Which IP protocol to prefer when connecting to mega.nz (v4, v6, or any). This is just an advisory option. Megatools will resolve mega.nz domain, and then use an A or AAAA record based on the stated preference.</dd> 
<dt>--config &lt;path&gt;</dt> 
<dd>Load configuration from a file</dd> 
<dt>--ignore-config-file</dt> 
<dd>Disable loading .megarc</dd> 
<dt>--debug [&lt;options&gt;]</dt> 
<dd>Enable debugging of various aspects of the megatools operation. You may enable multiple debugging options separated by commas. (eg. --debug api,fs) <p>Available options are:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>http: Dump HTTP request/response details (can be used to debug connection/proxy issues)</dd> 
<dt>•</dt> 
<dd>api: Dump Mega.nz API calls</dd> 
<dt>•</dt> 
<dd>fs: Dump Mega.nz filesystem (may require --reload to actually print something)</dd> 
<dt>•</dt> 
<dd>cache: Dump cache contents</dd> 
<dt>•</dt> 
<dd>tman: Dump transfer manager events</dd>
</dl> <dl> 
<dt>--version</dt> 
<dd>Show version information</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Show overall human readable space usage information:  <pre>$ megatools df -h
Total: 50.0 GiB
Used:  6.4 GiB
Free:  43.6 GiB</pre> </dd> 
<dt>•</dt> 
<dd>Check free space from a script:  <pre>$ test `megatools df --free --gb` -lt 1 &amp;&amp; \
  echo &quot;You have less than 1 GiB of available free space&quot;</pre> </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>Megadf can’t determine available space for premium accounts.</p> <h2>SEE ALSO</h2>
<p><b>megatools</b>(1), <b><a href="/docs/linux/man/5-megarc/">megarc</a></b>(5), <b>megatools-df</b>(1), <b>megatools-dl</b>(1), <b>megatools-get</b>(1), <b>megatools-ls</b>(1), <b>megatools-mkdir</b>(1), <b>megatools-put</b>(1), <b>megatools-reg</b>(1), <b>megatools-rm</b>(1), <b>megatools-copy</b>(1).</p> <h2>MEGATOOLS</h2>
<p>Part of the <b>megatools</b>(1) suite of commands.</p> <h2>BUGS</h2>
<p>There is no upstream support for bugreports and feature requests. But you can send code patches to megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ to get them integrated into upstream repository.</p> <h2>AUTHOR</h2>
<p>Megatools was written by Ondrej Jirman &lt; megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ &gt;, 2013-2022.</p>
<p>Official website is ⟨https://xff.cz/megatools/⟩.</p>
