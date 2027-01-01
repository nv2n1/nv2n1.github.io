---
title: "megarc(5)"
name: "megarc"
section: "5"
letter: "m"
url: "/docs/linux/man/5-megarc/"
description: "megarc – Configuration file for megatools"
---

<p>megarc – Configuration file for megatools</p> <h2>SYNOPSIS</h2>
<pre><code>~/.megarc
./.megarc</code></pre><h2>DESCRIPTION</h2>
<p>Megatools use INI configuration file to store commonly used login credentials. This makes it less bothersome to use the tools, as you can simply write</p>

<pre>$ megatools df</pre>
<p>instead of</p>

<pre>$ megatools df --username my@email.com --password mypass</pre>
<p>when using the tools.</p>
<p>Configuration file is read either from the current directory or user’s home directory. Exceptions are when --ignore-config-file was passed to the tool, or when explicit path to the config file was given via --config &lt;path&gt;.</p> <h2>CONFIG FILE SECTIONS</h2>
<p>All sections are optional. All names are case sensitive, thus you must write [Login], and not [login], and so on.</p> <h3>LOGIN SECTION</h3>
<dl> 
<dt>Username</dt> 
<dd>Your username.</dd> 
<dt>Password</dt> 
<dd>Your password. Be aware that back slashes have special meaning. If you have back slash in your password, you must escape it with another backslash. For example: my\nice\password would be written as my\\nice\\password in the config file.</dd>
</dl> <h3>CACHE SECTION</h3>
<dl> 
<dt>Timeout</dt> 
<dd>Cache timeout in seconds (default is 10 minutes).</dd>
</dl> <h3>NETWORK SECTION</h3>
<dl> 
<dt>DownloadSpeedLimit</dt> 
<dd>Set maximum allowed download speed in KiB/s. 0 means no limit. Overrides SpeedLimit setting.</dd> 
<dt>UploadSpeedLimit</dt> 
<dd>Set maximum allowed upload speed in KiB/s. 0 means no limit. Overrides SpeedLimit setting. When using ParallelTransfers &gt; 1, upload speed limit is applied to each transfer individually.</dd> 
<dt>SpeedLimit</dt> 
<dd>Set maximum allowed upload and download speed in KiB/s. 0 means no limit.</dd> 
<dt>ParallelTransfers</dt> 
<dd>Set maximum allowed number of parallel connections when upload or downloading a file. The file is split into chunks of a size between 128 kiB and 1 MiB, and these chunks are uploaded in parallel. The number must be between 1 and 16. Default is 5.</dd> 
<dt>Proxy</dt> 
<dd>Use proxy server to connect to mega.nz. More information can be found in libcurl documentation at ⟨https://curl.haxx.se/libcurl/c/CURLOPT_PROXY.html⟩. Some acceptable values are:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>socks5://localhost:9050 : Local SOCKSv5 proxy server</dd> 
<dt>•</dt> 
<dd>socks5h://localhost:9050 : Local SOCKSv5 proxy server with DNS handled by the proxy</dd>
</dl> <h3>UPLOAD SECTION</h3>
<dl> 
<dt>CreatePreviews</dt> 
<dd>Create Previews (see --enable-previews option).</dd>
</dl> <h3>UI SECTION</h3>
<dl> 
<dt>Colors</dt> 
<dd>Enable color output in the progress reporting. Colors are disabled by default to support all kinds of terminal configurations. Colors are not configurable, yet.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create ~/.megarc (on linux) or mega.ini file containing these 3 lines:</p>

<pre>[Login]
Username = your@email
Password = yourpassword
[Network]
# 1MiB/s
SpeedLimit = 1024
# Use over TOR
Proxy = socks5://127.0.0.1:9050
ParallelTransfers = 2
[UI]
Colors = true</pre>
<p>Run <b>megatools-df</b>(1) to check that megatools are able to login to your account.</p> <h2>SEE ALSO</h2>
<p><b>megatools</b>(1), <b><a href="/docs/linux/man/5-megarc/">megarc</a></b>(5), <b>megatools-df</b>(1), <b>megatools-dl</b>(1), <b>megatools-get</b>(1), <b>megatools-ls</b>(1), <b>megatools-mkdir</b>(1), <b>megatools-put</b>(1), <b>megatools-reg</b>(1), <b>megatools-rm</b>(1), <b>megatools-copy</b>(1).</p> <h2>MEGATOOLS</h2>
<p>Part of the <b>megatools</b>(1) suite of commands.</p> <h2>BUGS</h2>
<p>There is no upstream support for bugreports and feature requests. But you can send code patches to megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ to get them integrated into upstream repository.</p> <h2>AUTHOR</h2>
<p>Megatools was written by Ondrej Jirman &lt; megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ &gt;, 2013-2022.</p>
<p>Official website is ⟨https://xff.cz/megatools/⟩.</p>
