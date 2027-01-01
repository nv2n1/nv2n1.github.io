---
title: "megatools-dl(1)"
name: "megatools-dl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-megatools-dl/"
description: "megatools dl – download exported files and directories from Mega.nz"
---

<p>megatools dl – download exported files and directories from Mega.nz</p> <h2>SYNOPSIS</h2>
<pre><code>megatools dl [--no-progress] [--path &lt;path&gt;] &lt;links&gt;...
megatools dl --path - &lt;filelink&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Downloads exported files and folders from Mega.nz. Handles links like:</p>
<dl> 
<dt>•</dt> 
<dd>⟨https://mega.nz/#!7YVWhCzZ!bauBlAkKKvv8hIm-8-qFmGOYS289ToQWN7rGFPzXB_w⟩</dd> 
<dt>•</dt> 
<dd>⟨https://mega.nz/#F!HIlFDajT!HLiVvQQkSe1d0ogxZuaOJg⟩</dd>
</dl>
<p>When downloading individual files, these are placed into &lt;path&gt;. When downloading folders, the contents of the folder are placed into directory specified by &lt;path&gt;.</p>
<p>To export files, you can use Mega.nz web application, or <b>megatools-ls</b>(1)'s --export option.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--path &lt;path&gt;</dt> 
<dd>Local directory to download to. Defaults to the current working directory. <p>If &lt;path&gt; is -, remote file will be streamed to stdout.</p> </dd> 
<dt>--no-progress</dt> 
<dd>Disable download progress reporting. This is implied when streaming.</dd> 
<dt>--print-names</dt> 
<dd>Print names/paths of successfully downloaded files (one per line).</dd> 
<dt>--choose-files</dt> 
<dd>Print all files in a shared folder and choose which files or subfolders to download. When choosing a subfolder, the entire subfolder will be downloaded.</dd> 
<dt>--disable-resume</dt> 
<dd>Don’t resume downloads from partially downloaded file. Default is to resume.</dd> 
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
<dt>&lt;links&gt;</dt> 
<dd>File and folder links to download from.</dd> 
<dt>&lt;filelink&gt;</dt> 
<dd>Link to exported file to stream.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Download exported file:  <pre>$ megatools dl 'https://mega.nz/#!7YVWhCzZ!bauBlAkKKvv8hIm-8-qFmGOYS289ToQWN7rGFPzXB_w'</pre> </dd> 
<dt>•</dt> 
<dd>Download exported folder:  <pre>$ megatools dl 'https://mega.nz/#F!HIlFDajT!HLiVvQQkSe1d0ogxZuaOJg'</pre> </dd>
</dl> <h2>REMOTE FILESYSTEM</h2>
<p>Mega.nz filesystem is represented as a tree of nodes of various types. Nodes are identified by a 8 character node handles (eg. 7Fdi3ZjC). Structure of the filesystem is not encrypted.</p>
<p>Megatools maps node tree structure to a traditional filesystem paths (eg. /Root/SomeFile.DAT).</p>
<p><b>NOTE</b>: By the nature of Mega.nz storage, several files in the directory can have the same name. To allow access to such files, the names of conflicting files are extended by appending dot and their node handle like this:</p>

<pre>/Root/conflictingfile
/Root/conflictingfile.7Fdi3ZjC
/Root/conflictingfile.mEU23aSD</pre>
<p>You need to be aware of several special folders:</p>
<dl> 
<dt>/Root</dt> 
<dd>Writable directory representing the root of the filesystem.</dd> 
<dt>/Trash</dt> 
<dd>Trash directory where Mega.nz web client moves deleted files. This directory is not used by megatools when removing files.</dd> 
<dt>/Inbox</dt> 
<dd>Not sure.</dd> 
<dt>/Contacts</dt> 
<dd>Directory containing subdirectories representing your contacts list. If you want to add contacts to the list, simply create subdirectory named after the contact you want to add.</dd> 
<dt>/Contacts/&lt;email&gt;</dt> 
<dd>Directories representing individual contacts in your contacts list. These directories contain folders that others shared with you. All shared files are read-only, at the moment.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>megatools</b>(1), <b><a href="/docs/linux/man/5-megarc/">megarc</a></b>(5), <b>megatools-df</b>(1), <b>megatools-dl</b>(1), <b>megatools-get</b>(1), <b>megatools-ls</b>(1), <b>megatools-mkdir</b>(1), <b>megatools-put</b>(1), <b>megatools-reg</b>(1), <b>megatools-rm</b>(1), <b>megatools-copy</b>(1).</p> <h2>MEGATOOLS</h2>
<p>Part of the <b>megatools</b>(1) suite of commands.</p> <h2>BUGS</h2>
<p>There is no upstream support for bugreports and feature requests. But you can send code patches to megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ to get them integrated into upstream repository.</p> <h2>AUTHOR</h2>
<p>Megatools was written by Ondrej Jirman &lt; megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ &gt;, 2013-2022.</p>
<p>Official website is ⟨https://xff.cz/megatools/⟩.</p>
