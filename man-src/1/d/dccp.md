---

title: "dccp(1)"
name: "dccp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dccp/"
description: "dccp – Copy a file from or to a dCache server."
---

<p>dccp - Copy a file from or to a dCache server.</p>
 <h2>Synopsis</h2>
<pre><code>dccp [option...] &lt;sourceUrl&gt; &lt;destUrl&gt;</code></pre><h2>Arguments</h2>
<p>The following arguments are required:</p>
<p><b>sourceUrl</b></p>

<p>The URL of the source file.</p>
<p><b>destUrl</b></p>

<p>The URL of the destination file.</p>
 <h2>Description</h2>
<p>The dccp utility provides a <a href="/docs/linux/man/1-cp/">cp</a>(1) like functionality on the dCache file system. The source must be a single file while the destination could be a directory name or a file name. If the directory is a destination, a new file with the same name as the source name will be created there and the contents of the source will be copied. If the final destination file exists in dCache, it won’t be overwritten and an error code will be returned. Files in regular file systems will always be overwritten if the -i option is not specified. If the source and the final destination file are located on a regular file system, the dccp utility can be used similar to the <a href="/docs/linux/man/1-cp/">cp</a>(1) program.</p>
 <h2>Options</h2>
<p>The following arguments are optional:</p>
<p>-a</p>
<p>Enable read-ahead functionality.</p>
<p>-b &lt;bufferSize&gt;</p>

<p>Set read-ahead buffer size. The default value is 1048570 Bytes. To disable the buffer this can be set to any value below the default. dccp will attempt to allocate the buffer size so very large values should be used with care.</p>
<p>-B &lt;bufferSize&gt;</p>

<p>Set buffer size. The size of the buffer is requested in each request, larger buffers will be needed to saturate higher bandwidth connections. The optimum value is network dependent. Too large a value will lead to excessive memory usage, too small a value will lead to excessive network communication.</p>
<p>-d &lt;debug level&gt;</p>

<p>Set the debug level. &lt;debug level&gt; is a integer between 0 and 127. If the value is 0 then no output is generated, otherwise the value is formed by adding together one or more of the following values:</p>

<p><br/> Value	Enabled output
<br/> 1	Error messages
<br/> 2	Info messages
<br/> 4	Timing information
<br/> 8	Trace information
<br/> 16	Show stack-trace
<br/> 32	IO operations
<br/> 32	IO operations
<br/> 64	Thread information</p>
<p>-h &lt;replyHostName&gt;</p>

<p>Bind the callback connection to the specific hostname interface.</p>
<p>-H</p>

<p>show progress during file transfer.</p>
<p>-i</p>

<p>Secure mode. Do not overwrite the existing files.</p>
<p>-l &lt;location&gt;</p>

<p>Set location for pre-stage. if the location is not specified, the local host of the door will be used. This option must be used with the -P option.</p>
<p>-p &lt;first_port&gt;:&lt;last_port&gt;</p>

<p>Bind the callback data connection to the specified TCP port/rangeSet port range. Delimited by the ’:’ character, the &lt;first_port&gt; is required but the &lt;last_port&gt; is optional.</p>
<p>-P</p>

<p>Pre-stage. Do not copy the file to a local host but make sure the file is on disk on the dCache server.</p>
<p>-r &lt;bufferSize&gt;</p>

<p>TCP receive buffer size. The default is 256K. Setting to 0 uses the system default value. Memory useage will increase with higher values, but performance better.</p>
<p>-s &lt;bufferSize&gt;</p>

<p>TCP send buffer size. The default is 256K. Setting to 0 uses the system default value.</p>
<p>-t &lt;time&gt;</p>

<p>Stage timeout in seconds. This option must be used with the -P option.</p>
 <h2>Examples:</h2>
<p>To copy a file to dCache:</p>

<p>[user] $ dccp /etc/group dcap://example.org/pnfs/desy.de/gading/</p>
<p>To copy a file from dCache:</p>

<p>[user] $ dccp dcap://example.org/pnfs/desy.de/gading/group /tmp/</p>
<p>Pre-Stage request:</p>

<p>[user] $ dccp -P -t 3600 -l example.org /acs/user_space/data_file</p>
<p>stdin:</p>

<p>[user] $ tar cf - data_dir | dccp - /acs/user_space/data_arch.tar</p>
<p>stdout:</p>

<p>[user] $ dccp /acs/user_space/data_arch.tar - | tar xf -</p>
 <h2>See also</h2>
<p>cp</p>
