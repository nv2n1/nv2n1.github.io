---
title: "nbdkit-python-plugin(3)"
name: "nbdkit-python-plugin"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit-python-plugin/"
description: "nbdkit-python-plugin – nbdkit python plugin"
---

<p>nbdkit-python-plugin – nbdkit python plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit python /path/to/plugin.py [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-python-plugin&quot; is an embedded Python interpreter for <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), allowing you to write nbdkit plugins in Python 3.</p> <h3>If you have been given an nbdkit Python plugin</h3>
<p>Assuming you have a Python script which is an nbdkit plugin, you run it like this:</p>

<pre> nbdkit python /path/to/plugin.py
</pre>
<p>You may have to add further &quot;key=value&quot; arguments to the command line. Read the Python script to see if it requires any.</p> <h2>WRITING A PYTHON NBDKIT PLUGIN</h2>
<p>For example plugins written in Python, see: https://gitlab.com/nbdkit/nbdkit/blob/master/plugins/python/examples</p>
<p>Broadly speaking, Python nbdkit plugins work like C ones, so you should read <b>nbdkit-plugin</b>(3) first.</p>
<p>To write a Python nbdkit plugin, you create a Python file which contains at least the following required functions (in the top level &quot;__main__&quot; module):</p>

<pre> API_VERSION = 2
 def open(readonly):
   # see below
 def get_size(h):
   # see below
 def pread(h, buf, offset, flags):
   # see below
</pre>
<p>Note that the subroutines must have those literal names (like &quot;open&quot;), because the C part looks up and calls those functions directly. You may want to include documentation and globals (eg. for storing global state). Any other top level statements are run when the script is loaded, just like ordinary Python.</p> <h3>Python versions</h3>
<p>Since nbdkit ≥ 1.16 only Python 3 is supported. If you wish to continue using nbdkit plugins written in Python 2 then you must use nbdkit ≤ 1.14, but we advise you to update your plugins.</p>
<p>The version of Python 3 is chosen when nbdkit is built. This is compiled in and can't be changed at runtime. &quot;./configure&quot; looks for (in order):</p>
<ul> <li>the &quot;PYTHON&quot; variable (eg &quot;./configure PYTHON=/usr/bin/python3.9&quot;)</li> <li><i>python3</i> on $PATH</li> <li><i>python</i> on $PATH</li>
</ul>
<p>&quot;./configure&quot; will fail if the first interpreter found is a Python 2 interpreter.</p>
<p>To find out which version of Python &quot;nbdkit-python-plugin&quot; was compiled for, use the <i>--dump-plugin</i> option:</p>

<pre> $ nbdkit python --dump-plugin
 ...
 python_version=3.7.0
 python_pep_384_abi_version=3
</pre> <h3>API versions</h3>
<p>The nbdkit API has evolved and new versions are released periodically. To ensure backwards compatibility plugins have to opt in to the new version. From Python you do this by declaring a constant in your module:</p>

<pre> API_VERSION = 2
</pre>
<p>(where 2 is the latest version at the time this documentation was written). All newly written Python modules must have this constant.</p> <h3>Executable script</h3>
<p>If you want you can make the script executable and include a &quot;shebang&quot; at the top:</p>

<pre> #!/usr/sbin/nbdkit python
</pre>
<p>See also &quot;Shebang scripts&quot; in <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1).</p>
<p>These scripts can also be installed in the $plugindir. See &quot;WRITING PLUGINS IN OTHER PROGRAMMING LANGUAGES&quot; in <b>nbdkit-plugin</b>(3).</p> <h3>Module functions</h3>
<p>Your script may use &quot;import nbdkit&quot; to have access to the following methods in the &quot;nbdkit&quot; module:</p>
<p><i>&quot;nbdkit.debug(msg)&quot;</i><i></i></p>
<p>Send a debug message to stderr or syslog if verbose messages are enabled.</p>
<p>See: <b>nbdkit_debug</b>(3)</p>
<p><i>&quot;nbdkit.debug_hexdiff(buf1, buf2, prefix start)&quot;</i><i>, </i><i>&quot;nbdkit.debug_hexdump(buf, prefix, start)&quot;</i><i></i></p>
<p>Display a buffer in hexdump format.</p>
<p>See: <b>nbdkit_debug_hexdiff</b>(3) and <b>nbdkit_debug_hexdump</b>(3)</p>
<p><i>&quot;nbdkit.disconnect(force)&quot;</i><i></i></p>
<p>Disconnect from the client. If &quot;force&quot; is &quot;True&quot; then nbdkit will disconnect the client immediately.</p>
<p>See: <b>nbdkit_disconnect</b>(3)</p>
<p><i>&quot;nbdkit.export_name()&quot;</i><i></i></p>
<p>Return the export name negotiated with the client as a Unicode string. Note this should not be trusted because the client can send whatever it wants.</p>
<p>See: <b>nbdkit_export_name</b>(3)</p>
<p><i>&quot;nbdkit.is_tls()&quot;</i><i></i></p>
<p>Returns &quot;True&quot; if the client completed TLS authentication, or &quot;False&quot; if the connection is plaintext.</p>
<p>See: <b>nbdkit_is_tls</b>(3)</p>
<p><i>&quot;nbdkit.name()&quot;</i><i></i></p>
<p>Return the name of the nbdkit instance, or None if it was not set.</p>
<p>See: <b>nbdkit_name</b>(3)</p>
<p><i>&quot;nbdkit.nanosleep(secs, nsecs)&quot;</i><i></i></p>
<p>Sleep for seconds and nanoseconds.</p>
<p>See: <b>nbdkit_nanosleep</b>(3)</p>
<p><i>&quot;nbdkit.parse_bool(str)&quot;</i><i></i></p>
<p>Parse a human-readable boolean (such as &quot;yes&quot; or &quot;false&quot;), returning &quot;True&quot; or &quot;False&quot;. Wraps the <b>nbdkit_parse_bool</b>(3) function.</p>
<p>See: <b>nbdkit_parse_bool</b>(3)</p>
<p><i>&quot;nbdkit.parse_delay(what, str)&quot;</i><i></i></p>
<p>Parse a delay or sleep (such as &quot;10ms&quot;) into a pair (sec, nsec). Wraps the <b>nbdkit_parse_delay</b>(3) function.</p>
<p>See: <b>nbdkit_parse_delay</b>(3)</p>
<p><i>&quot;nbdkit.parse_probability(what, str)&quot;</i><i></i></p>
<p>Parse a string (such as &quot;100%&quot;) into a probability, returning a floating point number.</p>
<p>See: <b>nbdkit_parse_probability</b>(3)</p>
<p><i>&quot;nbdkit.parse_size(str)&quot;</i><i></i></p>
<p>Parse a string (such as &quot;100M&quot;) into a size in bytes.</p>
<p>See: <b>nbdkit_parse_size</b>(3)</p>
<p><i>&quot;nbdkit.peer_pid()&quot;</i><i>, </i><i>&quot;nbdkit.peer_uid()&quot;</i><i>, </i><i>&quot;nbdkit.peer_gid()&quot;</i><i>, </i><i>&quot;nbdkit.peer_security_context()&quot;</i><i></i></p>
<p>Return the client process ID, user ID, group ID or security context. The PID, UID and GID are only available when the client connects by Unix domain socket, and then only on some operating systems. The security context is usually the SELinux label, IPSEC label or NetLabel.</p>
<p>See: <b>nbdkit_peer_pid</b>(3), <b>nbdkit_peer_uid</b>(3), <b>nbdkit_peer_gid</b>(3) and <b>nbdkit_peer_security_context</b>(3)</p>
<p><i>&quot;nbdkit.peer_tls_dn()&quot;</i><i></i></p>
<p>Return the client TLS Distinguished Name.</p>
<p>See: <b>nbdkit_peer_tls_dn</b>(3)</p>
<p><i>&quot;nbdkit.peer_tls_issuer_dn()&quot;</i><i></i></p>
<p>Return the client certificate issuer's TLS Distinguished Name.</p>
<p>See: <b>nbdkit_peer_tls_issuer_dn</b>(3)</p>
<p><i>&quot;nbdkit.read_password(value)&quot;</i><i></i></p>
<p>Read a password from a config parameter. This returns the password as a Python &quot;bytes&quot; object.</p>
<p>See: <b>nbdkit_read_password</b>(3)</p>
<p><i>&quot;nbdkit.set_error(err)&quot;</i><i></i></p>
<p>Throwing a Python exception from a callback causes an error message to be sent back to the NBD client. The NBD protocol allows an error code (ie. errno) to be sent to the client, but by default the Python plugin always sends &quot;EIO&quot;. To control what error code is sent call &quot;nbdkit.set_error&quot;:</p>

<pre> def pread(h, buf, offset):
   if access_denied:
     nbdkit.set_error(errno.EPERM)
     raise RuntimeError()
</pre>
<p>See: <b>nbdkit_set_error</b>(3)</p>
<p><i>&quot;nbdkit.shutdown()&quot;</i><i></i></p>
<p>Request asynchronous server shutdown.</p>
<p>See: <b>nbdkit_shutdown</b>(3)</p>
<p><i>&quot;nbdkit.stdio_safe()&quot;</i><i></i></p>
<p>Returns &quot;True&quot; if it is safe to interact with stdin and stdout during the configuration phase.</p>
<p>See: <b>nbdkit_stdio_safe</b>(3)</p>
<p><i>&quot;nbdkit.timestamp()&quot;</i><i></i></p>
<p>Generate a timestamp for log messages.</p>
<p>See: <b>nbdkit_timestamp</b>(3)</p> <h3>Module constants</h3>
<p>After &quot;import nbdkit&quot; the following constants are available. These are used in the callbacks below.</p>
<dl> 
<dt>&quot;nbdkit.THREAD_MODEL_SERIALIZE_CONNECTIONS&quot;</dt> 
 
<dt>&quot;nbdkit.THREAD_MODEL_SERIALIZE_ALL_REQUESTS&quot;</dt> 
 
<dt>&quot;nbdkit.THREAD_MODEL_SERIALIZE_REQUESTS&quot;</dt> 
 
<dt>&quot;nbdkit.THREAD_MODEL_PARALLEL&quot;</dt> 
<dd>Possible return values from thread_model().</dd> 
<dt>&quot;nbdkit.FLAG_MAY_TRIM&quot;</dt> 
 
<dt>&quot;nbdkit.FLAG_FUA&quot;</dt> 
 
<dt>&quot;nbdkit.FLAG_REQ_ONE&quot;</dt> 
 
<dt>&quot;nbdkit.FLAG_FAST_ZERO&quot;</dt> 
<dd>Flags bitmap passed to certain plugin callbacks. Not all callbacks with a flags parameter use all of these flags, consult the documentation below and <b>nbdkit-plugin</b>(3).</dd> 
<dt>&quot;nbdkit.FUA_NONE&quot;</dt> 
 
<dt>&quot;nbdkit.FUA_EMULATE&quot;</dt> 
 
<dt>&quot;nbdkit.FUA_NATIVE&quot;</dt> 
<dd>Possible return values from can_fua().</dd> 
<dt>&quot;nbdkit.CACHE_NONE&quot;</dt> 
 
<dt>&quot;nbdkit.CACHE_EMULATE&quot;</dt> 
 
<dt>&quot;nbdkit.CACHE_NATIVE&quot;</dt> 
<dd>Possible return values from can_cache().</dd> 
<dt>&quot;nbdkit.EXTENT_HOLE&quot;</dt> 
 
<dt>&quot;nbdkit.EXTENT_ZERO&quot;</dt> 
<dd>Used in the &quot;type&quot; field returned by extents().</dd>
</dl> <h3>Threads</h3>
<p>The thread model for Python callbacks defaults to &quot;nbdkit.THREAD_MODEL_SERIALIZE_ALL_REQUESTS&quot;.</p>
<p>Since nbdkit 1.22 it has been possible to set this by implementing a thread_model() function which returns one of the constants &quot;nbdkit.THREAD_MODEL_*&quot;.</p>
<p>The Python Global Interpreter Lock (GIL) is still used, so Python code does not run in parallel. However if a plugin callback calls a library which blocks (eg. to make an HTTP request), then another callback might be executed in parallel. Plugins which use &quot;nbdkit.THREAD_MODEL_SERIALIZE_REQUESTS&quot; or &quot;nbdkit.THREAD_MODEL_PARALLEL&quot; may need to use locks on shared data.</p> <h3>Exceptions</h3>
<p>Python callbacks should throw exceptions to indicate errors. Remember to use &quot;nbdkit.set_error&quot; if you need to control which error is sent back to the client; if omitted, the client will see an error of &quot;EIO&quot;.</p> <h3>Python callbacks</h3>
<p>This just documents the arguments to the callbacks in Python, and any way that they differ from the C callbacks. In all other respects they work the same way as the C callbacks, so you should go and read <b>nbdkit-plugin</b>(3).</p>
<dl> 
<dt>&quot;dump_plugin&quot;</dt> 
<dd>(Optional) <p>There are no arguments or return value.</p> </dd> 
<dt>&quot;config&quot;</dt> 
<dd>(Optional)  <pre> def config(key, value):
   # no return value
    </pre> </dd> 
<dt>&quot;config_complete&quot;</dt> 
<dd>(Optional) <p>There are no arguments or return value.</p> </dd> 
<dt>&quot;thread_model&quot;</dt> 
<dd>(Optional, nbdkit ≥ 1.22)  <pre> def thread_model():
   return nbdkit.THEAD_MODEL_SERIALIZE_ALL_REQUESTS
    </pre> <p>See &quot;Threads&quot; above.</p> </dd> 
<dt>&quot;get_ready&quot;</dt> 
<dd>(Optional) <p>There are no arguments or return value.</p> </dd> 
<dt>&quot;after_fork&quot;</dt> 
<dd>(Optional, nbdkit ≥ 1.26) <p>There are no arguments or return value.</p> </dd> 
<dt>&quot;cleanup&quot;</dt> 
<dd>(Optional, nbdkit ≥ 1.28) <p>There are no arguments or return value.</p> </dd> 
<dt>&quot;list_exports&quot;</dt> 
<dd>(Optional)  <pre> def list_exports(readonly, is_tls):
   # return an iterable object (eg. list) of
   # (name, description) tuples or bare names:
   return [ (name1, desc1), name2, (name3, desc3), ... ]
    </pre> </dd> 
<dt>&quot;default_export&quot;</dt> 
<dd>(Optional)  <pre> def default_export(readonly, is_tls):
   # return a string
   return &quot;name&quot;
    </pre> </dd> 
<dt>&quot;preconnect&quot;</dt> 
<dd>(Optional, nbdkit ≥ 1.26)  <pre> def preconnect(readonly):
   # no return value
    </pre> </dd> 
<dt>&quot;open&quot;</dt> 
<dd>(Required)  <pre> def open(readonly):
   # return handle
    </pre> <p>You can return any Python value (even &quot;None&quot;) as the handle. It is passed back as the first arg 'h' in subsequent calls. To return an error from this method you must throw an exception.</p> </dd> 
<dt>&quot;close&quot;</dt> 
<dd>(Optional)  <pre> def close(h):
   # no return value
    </pre> <p>After &quot;close&quot; returns, the reference count of the handle is decremented in the C part, which usually means that the handle and its contents will be garbage collected.</p> </dd> 
<dt>&quot;export_description&quot;</dt> 
<dd>(Optional)  <pre> def export_description(h):
   # return a string
   return &quot;description&quot;
    </pre> </dd> 
<dt>&quot;get_size&quot;</dt> 
<dd>(Required)  <pre> def get_size(h):
   # return the size of the disk
    </pre> </dd> 
<dt>&quot;block_size&quot;</dt> 
<dd>(Option)  <pre> def block_size(h):
   # return triple (minimum, preferred, maximum) block size
    </pre> </dd> 
<dt>&quot;is_rotational&quot;</dt> 
<dd>(Optional)  <pre> def is_rotational(h):
   # return a boolean
    </pre> </dd> 
<dt>&quot;can_multi_conn&quot;</dt> 
<dd>(Optional)  <pre> def can_multi_conn(h):
   # return a boolean
    </pre> </dd> 
<dt>&quot;can_write&quot;</dt> 
<dd>(Optional)  <pre> def can_write(h):
   # return a boolean
    </pre> </dd> 
<dt>&quot;can_flush&quot;</dt> 
<dd>(Optional)  <pre> def can_flush(h):
   # return a boolean
    </pre> </dd> 
<dt>&quot;can_trim&quot;</dt> 
<dd>(Optional)  <pre> def can_trim(h):
   # return a boolean
    </pre> </dd> 
<dt>&quot;can_zero&quot;</dt> 
<dd>(Optional)  <pre> def can_zero(h):
   # return a boolean
    </pre> </dd> 
<dt>&quot;can_fast_zero&quot;</dt> 
<dd>(Optional)  <pre> def can_fast_zero(h):
   # return a boolean
    </pre> </dd> 
<dt>&quot;can_fua&quot;</dt> 
<dd>(Optional)  <pre> def can_fua(h):
   # return nbdkit.FUA_NONE or nbdkit.FUA_EMULATE
   # or nbdkit.FUA_NATIVE
    </pre> </dd> 
<dt>&quot;can_cache&quot;</dt> 
<dd>(Optional)  <pre> def can_cache(h):
   # return nbdkit.CACHE_NONE or nbdkit.CACHE_EMULATE
   # or nbdkit.CACHE_NATIVE
    </pre> </dd> 
<dt>&quot;can_extents&quot;</dt> 
<dd>(Optional)  <pre> def can_extents(h):
   # return a boolean
    </pre> </dd> 
<dt>&quot;pread&quot;</dt> 
<dd>(Required)  <pre> def pread(h, buf, offset, flags):
   # read into the buffer
    </pre> <p>The body of your &quot;pread&quot; function should read exactly len(buf) bytes of data starting at disk &quot;offset&quot; and write it into the buffer &quot;buf&quot;. &quot;flags&quot; is always 0.</p> <p>NBD only supports whole reads, so your function should try to read the whole region (perhaps requiring a loop). If the read fails or is partial, your function should throw an exception, optionally using &quot;nbdkit.set_error&quot; first.</p> </dd> 
<dt>&quot;pwrite&quot;</dt> 
<dd>(Optional)  <pre> def pwrite(h, buf, offset, flags):
   length = len(buf)
   # no return value
    </pre> <p>The body of your &quot;pwrite&quot; function should write the buffer &quot;buf&quot; to the disk. You should write &quot;count&quot; bytes to the disk starting at &quot;offset&quot;. &quot;flags&quot; may contain &quot;nbdkit.FLAG_FUA&quot;.</p> <p>NBD only supports whole writes, so your function should try to write the whole region (perhaps requiring a loop). If the write fails or is partial, your function should throw an exception, <br/> optionally using &quot;nbdkit.set_error&quot; first.</p> </dd> 
<dt>&quot;flush&quot;</dt> 
<dd>(Optional)  <pre> def flush(h, flags):
   # no return value
    </pre> <p>The body of your &quot;flush&quot; function should do a <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) or <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) or equivalent on the backing store. &quot;flags&quot; is always 0.</p> <p>If the flush fails, your function should throw an exception, optionally using &quot;nbdkit.set_error&quot; first.</p> </dd> 
<dt>&quot;trim&quot;</dt> 
<dd>(Optional)  <pre> def trim(h, count, offset, flags):
   # no return value
    </pre> <p>The body of your &quot;trim&quot; function should &quot;punch a hole&quot; in the backing store. &quot;flags&quot; may contain &quot;nbdkit.FLAG_FUA&quot;. If the trim fails, your function should throw an exception, optionally using &quot;nbdkit.set_error&quot; first.</p> </dd> 
<dt>&quot;zero&quot;</dt> 
<dd>(Optional)  <pre> def zero(h, count, offset, flags):
   # no return value
    </pre> <p>The body of your &quot;zero&quot; function should ensure that &quot;count&quot; bytes of the disk, starting at &quot;offset&quot;, will read back as zero. &quot;flags&quot; is a bitmask which may include &quot;nbdkit.FLAG_MAY_TRIM&quot;, &quot;nbdkit.FLAG_FUA&quot;, &quot;nbdkit.FLAG_FAST_ZERO&quot;.</p> <p>NBD only supports whole writes, so your function should try to write the whole region (perhaps requiring a loop).</p> <p>If the write fails or is partial, your function should throw an exception, optionally using &quot;nbdkit.set_error&quot; first. In particular, if you would like to automatically fall back to &quot;pwrite&quot; (perhaps because there is nothing to optimize if &quot;flags &amp; nbdkit.FLAG_MAY_TRIM&quot; is false), use &quot;nbdkit.set_error(errno.EOPNOTSUPP)&quot;.</p> </dd> 
<dt>&quot;cache&quot;</dt> 
<dd>(Optional)  <pre> def cache(h, count, offset, flags):
   # no return value
    </pre> <p>The body of your &quot;cache&quot; function should prefetch data in the indicated range.</p> <p>If the cache operation fails, your function should throw an exception, optionally using &quot;nbdkit.set_error&quot; first.</p> </dd> 
<dt>&quot;extents&quot;</dt> 
<dd>(Optional)  <pre> def extents(h, count, offset, flags):
   # return an iterable object (eg. list) of
   # (offset, length, type) tuples:
   return [ (off1, len1, type1), (off2, len2, type2), ... ]
    </pre> </dd>
</dl> <h3>Missing callbacks</h3>
<dl> 
<dt>Missing: &quot;load&quot;</dt> 
<dd>This is not needed since you can use regular Python mechanisms like top level statements to run code when the module is loaded.</dd> 
<dt>Missing: &quot;unload&quot;</dt> 
<dd>This is missing, but in nbdkit ≥ 1.28 you can put code in the cleanup() function to have it run when nbdkit exits. In earlier versions of nbdkit, using a Python atexit handler is recommended.</dd> 
<dt>Missing: &quot;name&quot;, &quot;version&quot;, &quot;longname&quot;, &quot;description&quot;, &quot;config_help&quot;, &quot;magic_config_key&quot;.</dt> 
<dd>These are not yet supported.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-python-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-python-plugin&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b><a href="/docs/linux/man/1-python/">python</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p>
<p>Nir Soffer</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
