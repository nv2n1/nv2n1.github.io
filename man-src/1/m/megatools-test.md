---
title: "megatools-test(1)"
name: "megatools-test"
section: "1"
letter: "m"
url: "/docs/linux/man/1-megatools-test/"
description: "megatools test – Test for existence of files or folders"
---

<p>megatools test – Test for existence of files or folders</p> <h2>SYNOPSIS</h2>
<pre><code>megatools test [-f|-d] &lt;remotepaths&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Tests for existence of files or paths of files stored on Mega.nz.</p>
<p>If all &lt;remotepaths&gt; match the condition, the tool returns status code 0.</p>
<p>If one of the &lt;remotepaths&gt; doesn’t exist, the tool returns 1.</p>
<p>If one of the &lt;remotepaths&gt; doesn’t match the -f or -d filter, the tool returns 2.</p>
<p>For other errors, the tool returns 3.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--file , -f</dt> 
<dd>Require all &lt;remotepaths&gt; to be files.</dd> 
<dt>--folder , -d</dt> 
<dd>Require all &lt;remotepaths&gt; to be folders.</dd> 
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
<dt>&lt;remotepaths&gt;</dt> 
<dd>One or more remote filesystem paths to test.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Test for existence of a path:  <pre>$ megatools test /Root/README
$ test $? -eq 0 &amp;&amp; echo &quot;File or folder exists at /Root/README&quot;
File or folder exists at /Root/README</pre> </dd> 
<dt>•</dt> 
<dd>Test for existence of multiple files:  <pre>$ megatools test -f /Root/file1 /Root/file2
$ test $? -eq 0 &amp;&amp; echo &quot;/Root/file1 and /Root/file2 are both files&quot;
/Root/file1 and /Root/file2 are both files</pre> </dd>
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
