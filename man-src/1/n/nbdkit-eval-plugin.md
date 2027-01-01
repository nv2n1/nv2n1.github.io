---
title: "nbdkit-eval-plugin(1)"
name: "nbdkit-eval-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-eval-plugin/"
description: "nbdkit-eval-plugin – write a shell script plugin on the command line"
---

<p>nbdkit-eval-plugin – write a shell script plugin on the command line</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit eval get_size='SCRIPT' pread='SCRIPT' pwrite='SCRIPT' [...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-eval-plugin&quot; is an <b>nbdkit</b>(1) plugin which allows you to write custom plugins as shell scripts snippets ‘eval’d on the command line.</p>
<p>A common alternative to this plugin is <b>nbdkit-sh-plugin</b>(3). Both plugins share the same source code and work in almost the same way. You should read <b>nbdkit-sh-plugin</b>(3) first. It is easier to describe the differences between the two plugins and look at the examples below.</p>
<ul> <li><b>nbdkit-sh-plugin</b>(3) plugins are written as a single script in a separate file. Eval plugins are shell script fragments written on the nbdkit command line — there is no separate script file.</li> <li><b>nbdkit-sh-plugin</b>(3) has no way to know if a method is missing or not and so each &quot;can_*&quot; method (eg. &quot;can_write&quot;) must be written explicitly. In eval plugins you have the option of omitting &quot;can_*&quot; methods if the associated callback (eg. &quot;pwrite&quot;) is defined. In this way eval plugins work more like regular nbdkit plugins.</li> <li>Eval plugins can only use <i>/bin/sh</i> to run the script snippets, but <b>nbdkit-sh-plugin</b>(3) (in spite of the name) can run any executable.</li> <li>There is no &quot;load&quot; method (although there is an &quot;unload&quot; method and all other methods are identical).</li>
</ul> <h2>EXAMPLES</h2>
<p>Create a 64M read-only disk of zeroes:</p>

<pre> nbdkit eval get_size=' echo 64M ' \
                pread=' dd if=/dev/zero count=$3 iflag=count_bytes '
</pre>
<p>The following command is the eval plugin equivalent of <b>nbdkit-file-plugin</b>(1) (except not as fast and missing many features):</p>

<pre> nbdkit eval \
   config='ln -sf &quot;$(realpath &quot;$3&quot;)&quot; $tmpdir/file' \
   get_size='stat -Lc %s $tmpdir/file' \
   pread='dd if=$tmpdir/file skip=$4 count=$3 iflag=count_bytes,skip_bytes' \
   pwrite='dd of=$tmpdir/file seek=$4 conv=notrunc oflag=seek_bytes' \
   file=disk.img
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt><b>after_fork=</b>SCRIPT</dt> 
 
<dt><b>block_size=</b>SCRIPT</dt> 
 
<dt><b>cache=</b>SCRIPT</dt> 
 
<dt><b>can_cache=</b>SCRIPT</dt> 
 
<dt><b>can_extents=</b>SCRIPT</dt> 
 
<dt><b>can_fast_zero=</b>SCRIPT</dt> 
 
<dt><b>can_flush=</b>SCRIPT</dt> 
 
<dt><b>can_fua=</b>SCRIPT</dt> 
 
<dt><b>can_multi_conn=</b>SCRIPT</dt> 
 
<dt><b>can_trim=</b>SCRIPT</dt> 
 
<dt><b>can_write=</b>SCRIPT</dt> 
 
<dt><b>can_zero=</b>SCRIPT</dt> 
 
<dt><b>close=</b>SCRIPT</dt> 
 
<dt><b>config=</b>SCRIPT</dt> 
 
<dt><b>config_complete=</b>SCRIPT</dt> 
 
<dt><b>default_export=</b>SCRIPT</dt> 
 
<dt><b>dump_plugin=</b>SCRIPT</dt> 
 
<dt><b>export_description=</b>SCRIPT</dt> 
 
<dt><b>extents=</b>SCRIPT</dt> 
 
<dt><b>flush=</b>SCRIPT</dt> 
 
<dt><b>get_ready=</b>SCRIPT</dt> 
 
<dt><b>get_size=</b>SCRIPT</dt> 
 
<dt><b>is_rotational=</b>SCRIPT</dt> 
 
<dt><b>list_exports=</b>SCRIPT</dt> 
 
<dt><b>default_export=</b>SCRIPT</dt> 
 
<dt><b>open=</b>SCRIPT</dt> 
 
<dt><b>pread=</b>SCRIPT</dt> 
 
<dt><b>preconnect=</b>SCRIPT</dt> 
 
<dt><b>pwrite=</b>SCRIPT</dt> 
 
<dt><b>thread_model=</b>SCRIPT</dt> 
 
<dt><b>trim=</b>SCRIPT</dt> 
 
<dt><b>unload=</b>SCRIPT</dt> 
 
<dt><b>zero=</b>SCRIPT</dt> 
<dd>Define the script associated with each method. &quot;SCRIPT&quot; is a fragment of shell script which is executed when nbdkit wants to invoke the associated method. <p>If you are typing these commands at the shell, be careful about quoting. Normally you will need to enclose &quot;SCRIPT&quot; in '...' (single quotes) to prevent it from being modified by your shell.</p> <p>The script fragment behaves the same way as the corresponding method in <b>nbdkit-sh-plugin</b>(3). In particular, parameters are identical, $tmpdir is present and used in the same way, the exit code must be one of the valid exit codes described in that manual page, and error handling works the same way too. Likewise, <b>nbdkit --dump-plugin</b> <b>eval</b> includes a line for <b>max_known_status=</b> in nbdkit ≥ 1.34.</p> <p>Note that a &quot;config&quot; callback will only handle keys not recognized as callback names; when picking key=value pairs that you want your script fragment to understand, be aware that if a future nbdkit release creates a callback by that name, your &quot;config&quot; script fragment will no longer see that key.</p> <p>All of these parameters are optional.</p> </dd> 
<dt><b>missing=</b>SCRIPT</dt> 
<dd>The parameter &quot;missing&quot; defines a script that will be called in place of any other callback not explicitly provided. If omitted, this defaults to the script &quot;exit 2&quot;.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;tmpdir&quot;</dt> 
<dd>This is defined to the name of a temporary directory which can be used by the script snippets. It is deleted when nbdkit exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/bin/sh</i></dt> 
<dd>Shell script fragments are executed using <i>/bin/sh</i>.</dd> 
<dt><i>$plugindir</i><i>/nbdkit-eval-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-eval-plugin&quot; first appeared in nbdkit 1.18.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-sh-plugin</b>(3), <b>nbdkit-cc-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
