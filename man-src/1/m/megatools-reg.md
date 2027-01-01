---
title: "megatools-reg(1)"
name: "megatools-reg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-megatools-reg/"
description: "megatools reg – Register new Mega.nz account"
---

<p>megatools reg – Register new Mega.nz account</p> <h2>SYNOPSIS</h2>
<pre><code>megatools reg [--scripted] --register --email &lt;email&gt; --name &lt;realname&gt; --password &lt;password&gt;
megatools reg [--scripted] --verify &lt;state&gt; &lt;link&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Registers new Mega.nz account. Registration is split into two steps:</p>
<dl> 
<dt>1.</dt> 
<dd>--register: Creates a new non-verified account</dd> 
<dt>2.</dt> 
<dd>--verify: Verifies account with the link that was sent to &lt;email&gt;</dd>
</dl>
<p>See example of registration below.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--register</dt> 
<dd>Create new non-verified account.</dd> 
<dt>--verify &lt;state&gt; &lt;link&gt;</dt> 
<dd>Verify account previously created by megatools reg --register. You need to pass &lt;state&gt; that was returned from megatools reg --register and a verification link from the email that was sent to &lt;email&gt;.</dd> 
<dt>--email &lt;email&gt;</dt> 
<dd>Email serves as your new account username, that you’ll be using to sign in. <p><b>NOTES</b>: Beware that ATM, email format is not validated by megatools.</p> </dd> 
<dt>--name &lt;realname&gt;</dt> 
<dd>Your real (or fake) name.</dd> 
<dt>--password &lt;password&gt;</dt> 
<dd>Plaintext password. No strength checking is done, so make sure you pick a strong password yourself.</dd> 
<dt>--scripted</dt> 
<dd>After registration, print the command that can be used to finish the registration in a format suitable for scripting purposes.</dd> 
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
</dl> <h2>EXAMPLE</h2>
<p>First create an non-verified account:</p>

<pre>$ megatools reg --register --email your@email.com --name &quot;Your Name&quot; --password &quot;Your Password&quot;
Registration email was sent to test@megous.com. To complete registration, you must run:
  megatools reg --verify vbFFFv7AFM25etzkFXLs9A==:Z7FFbgAAAAAAAAAArL33eA==:inEONh3tmwY @LINK@
(Where @LINK@ is registration link from the 'MEGA Signup' email)</pre>
<p>Now wait for a verification mail and run the command as asked:</p>

<pre>$ megatools reg --verify vbFFFv7AFM25etzkFXLs9A==:Z7FFbgAAAAAAAAAArL33eA==:inEONh3tmwY \
    'https://mega.nz/#confirmciyfWXRGFNcM...'
Account registered successfully!</pre> <h2>SEE ALSO</h2>
<p><b>megatools</b>(1), <b><a href="/docs/linux/man/5-megarc/">megarc</a></b>(5), <b>megatools-df</b>(1), <b>megatools-dl</b>(1), <b>megatools-get</b>(1), <b>megatools-ls</b>(1), <b>megatools-mkdir</b>(1), <b>megatools-put</b>(1), <b>megatools-reg</b>(1), <b>megatools-rm</b>(1), <b>megatools-copy</b>(1).</p> <h2>MEGATOOLS</h2>
<p>Part of the <b>megatools</b>(1) suite of commands.</p> <h2>BUGS</h2>
<p>There is no upstream support for bugreports and feature requests. But you can send code patches to megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ to get them integrated into upstream repository.</p> <h2>AUTHOR</h2>
<p>Megatools was written by Ondrej Jirman &lt; megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ &gt;, 2013-2022.</p>
<p>Official website is ⟨https://xff.cz/megatools/⟩.</p>
