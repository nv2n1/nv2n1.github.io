---
title: "nbdkit-log-filter(1)"
name: "nbdkit-log-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-log-filter/"
description: "nbdkit-log-filter – nbdkit log filter"
---

<p>nbdkit-log-filter – nbdkit log filter</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=log PLUGIN
                     [logfile=FILE | logscript=SCRIPT] [logappend=BOOL]
                     [PLUGIN-ARGS...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-log-filter&quot; is a filter that logs all transactions to a file or external script.</p>
<p>When used as the first filter, it can show the original client requests. As a later filter, it can show how earlier filters have modified the original request.</p>
<p>When using &quot;logfile=FILE&quot;, logs are written to a log file with the format described in &quot;LOG FILE FORMAT&quot; below.</p>
<p>When using &quot;logscript=SCRIPT&quot;, logs invoke the external script. See &quot;LOG SCRIPT&quot; below.</p>
<p>An alternative to this filter is simply to run nbdkit with the <i>-f</i> and <i>-v</i> flags which enable verbose debugging to stderr. This logs many aspects of nbdkit operation, but requires running nbdkit in the foreground. The log filter uses a more parsimonious and more easily parsable format and works when nbdkit runs in the background.</p> <h2>PARAMETERS</h2>
<p>&quot;logfile&quot; or &quot;logscript&quot; or both can be given. If neither then the filter is inactive.</p>
<dl> 
<dt><b>logfile=</b>FILE</dt> 
<dd>The file where the log is written. See &quot;LOG FILE FORMAT&quot; below.</dd> 
<dt><b>logscript=</b>SCRIPT</dt> 
<dd>(nbdkit ≥ 1.24) <p>Log lines invoke an external script. See &quot;LOG SCRIPT&quot; below.</p> </dd> 
<dt><b>logappend=true</b></dt> 
 
<dt><b>logappend=false</b></dt> 
<dd>(nbdkit ≥ 1.8) <p>This only affects &quot;logfile&quot;. If &quot;false&quot; (the default), if the file already exists it will be truncated. If &quot;true&quot;, the filter appends to the existing log file.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Serve the file <i>disk.img</i>, and log each client transaction in the file <i>disk.log</i>:</p>

<pre> nbdkit --filter=log file disk.img logfile=disk.log
</pre>
<p>Repeat the task, but with the cow (copy-on-write) filter to perform local caching of data served from the original plugin:</p>

<pre> nbdkit --filter=cow --filter=log file disk.img logfile=disk.log2
</pre>
<p>After running a client that performs the same operations under each of the two servers, you can compare <i>disk.log</i> and <i>disk.log2</i> to see the impact of the caching.</p> <h2>LOG FILE FORMAT</h2>
<p>An example logging session of a client that requests an export list before performing a single successful read is:</p>

<pre> 2020-08-06 02:07:23.080415 ListExports id=1 readonly=0 tls=0 ...
 2020-08-06 02:07:23.080502 ...ListExports id=1 exports=(&quot;&quot;) return=0
 2020-08-06 02:07:23.080712 connection=1 Connect export=&quot;&quot; tls=0 size=0x400 minsize=0x1 prefsize=0x200 maxsize=0xffffffff write=1 flush=1 rotational=0 trim=1 zero=2 fua=2 extents=1 cache=2 fast_zero=1
 2020-08-06 02:07:23.080907 connection=1 Read id=1 offset=0x0 count=0x200 ...
 2020-08-06 02:07:23.080927 connection=1 ...Read id=1 return=0
 2020-08-06 02:07:23.081255 connection=1 Disconnect transactions=1
</pre>
<p>All lines start with a timestamp in &quot;YYYY-MM-DD HH:MM:ZZ.MS&quot; format.</p>
<p>For connected calls, &quot;connection=N&quot; is present to distinguish between clients.</p>
<p>The action follows. Currently the following actions are logged: ListExports, Ready, Fork, Preconnect, Connect, Read, Write, Zero, Trim, Extents, Cache, Flush and Disconnect.</p>
<p>Some actions are logged across two lines showing the call and return value. Because nbdkit handles requests in parallel different requests may be intermingled. Use the &quot;id=N&quot; field for correlation, it is unique per connection.</p>
<p>Strings and lists are shell-quoted.</p> <h2>LOG SCRIPT</h2>
<p>If &quot;logscript=SCRIPT&quot; is given on the command line then log entries are passed to the external script.</p>
<p>The script is passed several shell variables:</p>
<dl> 
<dt>$act</dt> 
<dd>The action name, like &quot;Read&quot;, &quot;Write&quot; etc.</dd> 
<dt>$connection</dt> 
<dd>The connection ID identifying the client, only for connected calls like &quot;Read&quot;.</dd> 
<dt>$error</dt> 
<dd>For messages of type &quot;LEAVE&quot; which fail (&quot;$return = -1&quot;), this contains the errno as a string, for example &quot;EIO&quot;.</dd> 
<dt>$id</dt> 
<dd>The transaction ID, used to correlate actions which are split into two messages &quot;ENTER&quot; and &quot;LEAVE&quot;.</dd> 
<dt>$return</dt> 
<dd>For messages of type &quot;LEAVE&quot; this is the return code, usually 0 for success and -1 if there was an error.</dd> 
<dt>$type</dt> 
<dd>The message type: &quot;ENTER&quot;, &quot;LEAVE&quot; or &quot;PRINT&quot;.</dd> 
<dt>other shell variables</dt> 
<dd>Other parameters like &quot;offset=N&quot; are turned into shell variables $offset etc.</dd>
</dl>
<p>Note the return value of the script is ignored. Log scripts cannot modify or interrupt request processing.</p> <h3>Log script examples</h3>
<p>The script:</p>

<pre> nbdkit -f --filter=log null 10M \
        logscript='echo $connection $type $id $act $offset &gt;&amp;2'
</pre>
<p>might print lines like:</p>

<pre> PRINT Ready
 1 ENTER 1 Read 0x0
 1 ENTER 2 Write 0x200
 1 LEAVE 2 Write
 1 LEAVE 1 Read
</pre>
<p>corresponding to log file lines:</p>

<pre> Ready thread_model=3
 connection=1 Read id=1 offset=0x0 count=0x200 ...
 connection=1 Write id=2 offset=0x200 count=0x200 ...
 connection=1 ...Write id=2
 connection=1 ...Read id=1
</pre>
<p>This script will trigger a message when any client reads:</p>

<pre> nbdkit -f --filter=log memory 10M \
        logscript='
            if [ &quot;$act&quot; = &quot;Read&quot; -a &quot;$type&quot; = &quot;ENTER&quot; ]; then
                echo Client is reading $count bytes from $offset &gt;&amp;2
            fi
        '
</pre> <h2>FILES</h2>
<dl> 
<dt>&quot;logfile=FILE&quot; parameter</dt> 
<dd>This filter writes to the file specified by the &quot;logfile=FILE&quot; parameter.</dd> 
<dt><i>$filterdir</i><i>/nbdkit-log-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-log-filter&quot; first appeared in nbdkit 1.4.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-count-filter</b>(1), <b>nbdkit-stats-filter</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
