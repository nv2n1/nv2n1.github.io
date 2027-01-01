---
title: "nbdkit-sh-plugin(3)"
name: "nbdkit-sh-plugin"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit-sh-plugin/"
description: "nbdkit-sh-plugin – nbdkit shell, script or executable plugin"
---

<p>nbdkit-sh-plugin – nbdkit shell, script or executable plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit sh /path/to/script [arguments...]
 nbdkit sh - &lt;&lt;'EOF'
 ... shell script ...
 EOF</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-sh-plugin&quot; allows you to write plugins for <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) using arbitrary scripting languages, including shells like <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-dash/">dash</a></b>(1), <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1), <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1) etc., other scripting environments, or any executable.</p>
<p>Note if you want to use an established scripting language like Perl or Python, then nbdkit has specific plugins to handle those languages and those will be more efficient (see <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) for a complete list).</p>
<p>To use shell script fragments from the nbdkit command line (rather than a separate script) see <b><a href="/docs/linux/man/1-nbdkit-eval-plugin/">nbdkit-eval-plugin</a></b>(1).</p> <h3>If you have been given an nbdkit sh plugin</h3>
<p>Assuming you have a shell script which is an nbdkit plugin, you run it like this:</p>

<pre> nbdkit sh /path/to/script
</pre>
<p>You may have to add further &quot;key=value&quot; arguments to the command line. The script must be executable (&quot;chmod +x&quot;).</p> <h3>Inline shell scripts</h3>
<p>It is also possible to write a shell script plugin &quot;inline&quot; using &quot;-&quot; as the name of the script, like this:</p>

<pre> nbdkit sh - &lt;&lt;'EOF'
   case &quot;$1&quot; in
     get_size) echo 1M ;;
     pread) dd if=/dev/zero count=$3 iflag=count_bytes ;;
     *) exit 2 ;;
   esac
 EOF
</pre>
<p>By default the inline script runs under <i>/bin/sh</i>. You can add a shebang (&quot;#!&quot;) to use other scripting languages. Of course, reading an inline script from stdin is incompatible with the <i>-s</i> (<i>--single</i>) mode of nbdkit that connects a client on stdin.</p> <h2>WRITING AN NBDKIT SH PLUGIN</h2>
<p>For example plugins written in Bash, see: https://gitlab.com/nbdkit/nbdkit/blob/master/plugins/sh/examples/</p>
<p>Broadly speaking, nbdkit shell plugins work like C ones, so you should read <b>nbdkit-plugin</b>(3) first.</p> <h3>Programming model</h3>
<p>This plugin has a simple programming model: For every plugin method that needs to be called, the external script is invoked with parameters describing the method and its arguments. The first parameter is always the method name. For example:</p>

<pre> /path/to/script config file disk.img
                   │      │   │
                   │      │   └─ value ($3)
                   │      └── key ($2)
               method ($1)
</pre>

<pre> /path/to/script pread &lt;handle&gt; &lt;count&gt; &lt;offset&gt;
                   │       │       │       │
                   │       │       │       └─ offset in bytes ($4)
                   │       │       └── request size in bytes ($3)
               method ($1) └── handle ($2) ─ see &quot;Handles&quot; below
</pre>
<p>Scripts should ignore extra parameters that they don't understand since we may add new parameters in future.</p> <h3>Exit codes</h3>
<p>The script should exit with specific exit codes:</p>
<dl> 
<dt>0</dt> 
<dd>The method was executed successfully.</dd> 
<dt>1 and 16-255</dt> 
<dd>There was an error. The script may print on stderr an errno name, optionally followed by whitespace and a message, for example:  <pre> echo 'ENOSPC Out of space' &gt;&amp;2
 exit 1
    </pre> <p>or if you don't need the log message:</p>  <pre> echo ENOSPC &gt;&amp;2
 exit 1
    </pre> <p>If the script doesn't print anything or the output cannot be parsed then nbdkit assumes error &quot;EIO&quot;. Note that output to stderr is ignored if the command succeeds, so it is acceptable to output a potential error message prefix prior to attempting a command which will add further details if a failure occurs.</p> </dd> 
<dt>2</dt> 
<dd>The requested method is not supported by the script.</dd> 
<dt>3</dt> 
<dd>For methods which return booleans, this code indicates false.</dd> 
<dt>4 and 5</dt> 
<dd>Triggers a call to the C function <b>nbdkit_shutdown</b>(3), which requests an asynchronous exit of the nbdkit server (disconnecting all clients). The client will usually get a response before shutdown is complete (although this is racy); so once the shutdown is requested, code 4 then behaves like code 0 (stderr is ignored, and the server tries to return success), and code 5 behaves like code 1 (the server tries to return an error to the client parsed from stderr, although a missing error defaults to &quot;ESHUTDOWN&quot; instead of &quot;EIO&quot;).</dd> 
<dt>6</dt> 
<dd>Triggers a call to the C function <b>nbdkit_disconnect</b>(3) with &quot;force&quot; set to true, which requests an abrupt disconnect of the current client. The contents of stderr are irrelevant with this status, since the client will not get a response.</dd> 
<dt>7 and 8</dt> 
<dd>Triggers a call to the C function <b>nbdkit_disconnect</b>(3) with &quot;force&quot; set to false, which requests a soft disconnect of the current client (future client requests are rejected with &quot;ESHUTDOWN&quot; without calling into the plugin, but current requests may complete). Since the client will likely get the response to this command, code 7 then behaves like code 0 (stderr is ignored, and the server tries to return success), and code 8 behaves like code 1 (the server tries to return an error to the client parsed from stderr, although a missing error defaults to &quot;ESHUTDOWN&quot; instead of &quot;EIO&quot;).</dd> 
<dt>9-15</dt> 
<dd>These exit codes are reserved for future use. Note that versions of nbdkit &lt; 1.34 documented that codes 8 through 15 behaved like code 1; although it is unlikely that many scripts relied on this similarity in practice.</dd>
</dl>
<p>In nbdkit &gt; 1.34, it is possible to probe whether additional exit codes have been assigned meaning, by looking for the line <b>max_known_status=</b> in the output of <b>nbdkit --dump-plugin sh</b>. If this line is not present, exit codes 4 and above behave like status 1.</p> <h3>Temporary directory</h3>
<p>A fresh script is invoked for each method call (ie. scripts are stateless), so if the script needs to store state it has to store it somewhere in the filesystem in a format and location which is left up to the author of the script.</p>
<p>However nbdkit helps by creating a randomly named, empty directory for the script. This directory persists for the lifetime of nbdkit and is deleted when nbdkit exits. The name of the directory is passed to each script invocation in the $tmpdir environment variable.</p> <h3>Handles</h3>
<p>Handles are arbitrary strings, but it is best to limit them to short alphanumeric strings.</p>
<p><i>Per-connection state</i></p>
<p>The temporary directory described above can be used for state for the lifetime of the nbdkit instance (across multiple connections). If you want to store state per connection then one way to do it is to create a randomly named subdirectory under the temporary directory:</p>

<pre> case &quot;$1&quot; in
   ...
   open)
     mktemp -d $tmpdir/handle-XXXXXX ;;
</pre>
<p>The handle will be the subdirectory name, returned to the script as $2 in all connected calls (eg. &quot;pread&quot;, &quot;get_size&quot;). You can delete the subdirectory explicitly in &quot;close&quot;:</p>

<pre> case &quot;$1&quot; in
   ...
   close)
     rm -rf &quot;$2&quot; ;;
</pre>
<p>or rely on nbdkit deleting the whole temporary directory including all per-handle subdirectories when it exits.</p> <h3>Performance</h3>
<p>This plugin has to fork on every request, so performance will never be great. For best performance, consider using the <b>nbdkit-plugin</b>(3) API directly. Having said that, if you have a sh plugin and want to improve performance then the following tips may help:</p>
<dl> 
<dt>Relax the thread model.</dt> 
<dd>The default &quot;thread_model&quot; is &quot;serialize_all_requests&quot; meaning that two instances of the script can never be running at the same time. This is safe but slow. If your script is safe to be called in parallel, set this to &quot;parallel&quot;.</dd> 
<dt>Implement the &quot;zero&quot; method.</dt> 
<dd>If the &quot;zero&quot; method is not implemented then nbdkit will fall back to using &quot;pwrite&quot; which is considerably slower because nbdkit has to send blocks of zeroes to the script.</dd> 
<dt>You don't have to write shell scripts.</dt> 
<dd>This plugin can run any external binary, not only shell scripts. You should get more performance by rewriting the shell script as a program in a compiled language.</dd>
</dl> <h3>Methods</h3>
<p>This just documents the arguments to the script corresponding to each plugin method, and any way that they differ from the C callbacks. In all other respects they work the same way as the C callbacks, so you should go and read <b>nbdkit-plugin</b>(3).</p>
<dl> 
<dt>&quot;load&quot;</dt> 
<dd> <pre> /path/to/script load
    </pre> </dd> 
<dt>&quot;unload&quot;</dt> 
<dd> <pre> /path/to/script unload
    </pre> <p>This is called just before nbdkit exits. Errors from this method are ignored.</p> </dd> 
<dt>&quot;dump_plugin&quot;</dt> 
<dd> <pre> /path/to/script dump_plugin
    </pre> </dd> 
<dt>&quot;config&quot;</dt> 
<dd> <pre> /path/to/script config &lt;key&gt; &lt;value&gt;
    </pre> </dd> 
<dt>&quot;config_complete&quot;</dt> 
<dd> <pre> /path/to/script config_complete
    </pre> </dd> 
<dt>&quot;magic_config_key&quot;</dt> 
<dd> <pre> /path/to/script magic_config_key
    </pre> <p>If a magic config key is needed, this should echo it to stdout. See &quot;Magic parameters&quot; in <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1).</p> </dd> 
<dt>&quot;thread_model&quot;</dt> 
<dd> <pre> /path/to/script thread_model
    </pre> <p>On success this should print the desired thread model of the script, one of &quot;serialize_connections&quot;, &quot;serialize_all_requests&quot;, &quot;serialize_requests&quot;, or &quot;parallel&quot;.</p> <p>This method is <i>not</i> required; if omitted, then the plugin will be executed under the safe &quot;serialize_all_requests&quot; model. However, this means that this method <b>must</b> be provided if you want to use the &quot;parallel&quot; or &quot;serialize_requests&quot; model. Even then your request may be restricted for other reasons; look for &quot;thread_model&quot; in the output of &quot;nbdkit --dump-plugin sh script&quot; to see what actually gets selected.</p> <p>If an error occurs, the script should output an error message and exit with status 1; unrecognized output is ignored.</p> </dd> 
<dt>&quot;get_ready&quot;</dt> 
<dd> <pre> /path/to/script get_ready
    </pre> </dd> 
<dt>&quot;after_fork&quot;</dt> 
<dd> <pre> /path/to/script after_fork
    </pre> </dd> 
<dt>&quot;preconnect&quot;</dt> 
<dd> <pre> /path/to/script preconnect &lt;readonly&gt;
    </pre> </dd> 
<dt>&quot;list_exports&quot;</dt> 
<dd> <pre> /path/to/script list_exports &lt;readonly&gt; &lt;tls&gt;
    </pre> <p>The &quot;readonly&quot; and &quot;tls&quot; parameters will be &quot;true&quot; or &quot;false&quot;.</p> <p>The first line of output informs nbdkit how to parse the rest of the output, the remaining lines then supply the inputs of the C &quot;nbdkit_add_export&quot; function (see <b>nbdkit-plugin</b>(3)), as follows:</p> </dd>
</dl> <dl> 
<dt>NAMES</dt> 
<dd>The remaining output provides one export name per line, and no export will be given a description. For convenience, this form is also assumed if the first output line does not match one of the recognized parse modes.</dd> 
<dt>INTERLEAVED</dt> 
<dd>The remaining output provides pairs of lines, the first line being an export name, and the second the corresponding description.</dd> 
<dt>NAMES+DESCRIPTIONS</dt> 
<dd>The number of remaining lines is counted, with the first half being used as export names, and the second half providing descriptions to pair with names from the first half. <p>An example of using this form to list files in the current directory, followed by their <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) long description, would be:</p>  <pre> echo NAMES+DESCRIPTIONS
 ls
 ls -l
    </pre> </dd>
</dl> <p>Note that other output modes might be introduced in the future; in particular, none of the existing modes allow a literal newline in an export name or description, although this could be possible under a new mode supporting escape sequences.</p>
<p>This method is <i>not</i> required; if it is absent, the list of exports advertised by nbdkit will be the single name result of &quot;default_export&quot; and no description.</p> <dl> 
<dt>&quot;default_export&quot;</dt> 
<dd> <pre> /path/to/script default_export &lt;readonly&gt; &lt;tls&gt;
    </pre> <p>The &quot;readonly&quot; and &quot;tls&quot; parameters will be &quot;true&quot; or &quot;false&quot;.</p> <p>On success this should print a name on stdout to use in place of the default export &quot;&quot;, then exit with code 0. For convenience, the output can be any of the list forms recognized by &quot;list_exports&quot;, in which case the first listed export name is used, and where an empty list uses &quot;&quot;. Given the current set of recognized export lists, it is not possible for the resulting name to include a newline.</p> <p>This method is <i>not</i> required; if it is absent, the default export name will be the empty string, &quot;&quot;.</p> </dd> 
<dt>&quot;open&quot;</dt> 
<dd> <pre> /path/to/script open &lt;readonly&gt; &lt;exportname&gt; &lt;tls&gt;
    </pre> <p>The &quot;readonly&quot; parameter will be &quot;true&quot; or &quot;false&quot;. The &quot;exportname&quot; parameter, if present, is the export name passed to the server from the client. The &quot;tls&quot; parameter, if present, will be &quot;true&quot; or &quot;false&quot; depending on whether the client is using TLS.</p> <p>On success this should print the handle (any string) on stdout and exit with code 0. If the handle ends with a newline character then the newline is removed.</p> <p>Unlike C plugins, this method is <i>not</i> required. If omitted then the handle will be &quot;&quot; (empty string).</p> </dd> 
<dt>&quot;close&quot;</dt> 
<dd> <pre> /path/to/script close &lt;handle&gt;
    </pre> </dd> 
<dt>&quot;export_description&quot;</dt> 
<dd> <pre> /path/to/script export_description &lt;handle&gt;
    </pre> <p>The script should print a human-readable description of the disk image on stdout. If the description ends with a newline character then the newline is removed.</p> <p>This method is <i>not</i> required; if it is absent, no export description will be provided to the client.</p> </dd> 
<dt>&quot;get_size&quot;</dt> 
<dd> <pre> /path/to/script get_size &lt;handle&gt;
    </pre> <p>The script should print the size of the disk image on stdout. You can print the size in bytes, or use any format understood by <b>nbdkit_parse_size</b>(3) such as &quot;1M&quot;.</p> <p>This method is required.</p> </dd> 
<dt>&quot;block_size&quot;</dt> 
<dd> <pre> /path/to/script block_size &lt;handle&gt;
    </pre> <p>This script should print three numbers on stdout, separated by whitespace. These are (in order) the minimum block size, the preferred block size, and the maximum block size. You can print the sizes in bytes or use any format understood by <b>nbdkit_parse_size</b>(3) such as &quot;1M&quot;.</p> </dd> 
<dt>&quot;can_write&quot;</dt> 
 
<dt>&quot;can_flush&quot;</dt> 
 
<dt>&quot;can_trim&quot;</dt> 
 
<dt>&quot;can_zero&quot;</dt> 
 
<dt>&quot;can_extents&quot;</dt> 
<dd>Unlike in other languages, you <b>must</b> provide the &quot;can_*&quot; methods otherwise they are assumed to all return false and your &quot;pwrite&quot;, &quot;flush&quot;, &quot;trim&quot;, &quot;zero&quot; and &quot;extents&quot; methods will never be called. The reason for this is obscure: In other languages we can detect if (eg) a &quot;pwrite&quot; method is defined and synthesize an appropriate response if no actual &quot;can_write&quot; method is defined. However detecting if methods are present without running them is not possible with this plugin.  <pre> /path/to/script can_write &lt;handle&gt;
 /path/to/script can_flush &lt;handle&gt;
 /path/to/script can_trim &lt;handle&gt;
 /path/to/script can_zero &lt;handle&gt;
 /path/to/script can_extents &lt;handle&gt;
    </pre> <p>The script should exit with code 0 for true or code 3 for false.</p> </dd> 
<dt>&quot;is_rotational&quot;</dt> 
 
<dt>&quot;can_fast_zero&quot;</dt> 
<dd> <pre> /path/to/script is_rotational &lt;handle&gt;
 /path/to/script can_fast_zero &lt;handle&gt;
    </pre> <p>The script should exit with code 0 for true or code 3 for false.</p> </dd> 
<dt>&quot;can_fua&quot;</dt> 
 
<dt>&quot;can_cache&quot;</dt> 
<dd> <pre> /path/to/script can_fua &lt;handle&gt;
 /path/to/script can_cache &lt;handle&gt;
    </pre> <p>These control Forced Unit Access (FUA) and caching behaviour of the core server.</p> <p>Unlike the other &quot;can_*&quot; callbacks, these two are <i>not</i> a boolean. They must print either &quot;none&quot;, &quot;emulate&quot; or &quot;native&quot; to stdout. The meaning of these is described in <b>nbdkit-plugin</b>(3). Furthermore, you <b>must</b> provide a &quot;can_cache&quot; method if you desire the &quot;cache&quot; callback to be utilized, similar to the reasoning behind requiring &quot;can_write&quot; to utilize &quot;pwrite&quot;.</p> </dd> 
<dt>&quot;can_multi_conn&quot;</dt> 
<dd> <pre> /path/to/script can_multi_conn &lt;handle&gt;
    </pre> <p>The script should exit with code 0 for true or code 3 for false.</p> </dd> 
<dt>&quot;pread&quot;</dt> 
<dd> <pre> /path/to/script pread &lt;handle&gt; &lt;count&gt; &lt;offset&gt;
    </pre> <p>The script should print the requested binary data on stdout. Exactly &quot;count&quot; bytes must be printed.</p> <p>This method is required.</p> </dd> 
<dt>&quot;pwrite&quot;</dt> 
<dd> <pre> /path/to/script pwrite &lt;handle&gt; &lt;count&gt; &lt;offset&gt; &lt;flags&gt;
    </pre> <p>The script should read the binary data to be written from stdin.</p> <p>The &quot;flags&quot; parameter can be an empty string or &quot;fua&quot;. In the future, a comma-separated list of flags may be present.</p> <p>Unlike in other languages, if you provide a &quot;pwrite&quot; method you <b>must</b> also provide a &quot;can_write&quot; method which exits with code 0 (true).</p> </dd> 
<dt>&quot;flush&quot;</dt> 
<dd> <pre> /path/to/script flush &lt;handle&gt;
    </pre> <p>Unlike in other languages, if you provide a &quot;flush&quot; method you <b>must</b> also provide a &quot;can_flush&quot; method which exits with code 0 (true).</p> </dd> 
<dt>&quot;trim&quot;</dt> 
<dd> <pre> /path/to/script trim &lt;handle&gt; &lt;count&gt; &lt;offset&gt; &lt;flags&gt;
    </pre> <p>The &quot;flags&quot; parameter can be an empty string or &quot;fua&quot;. In the future, a comma-separated list of flags may be present.</p> <p>Unlike in other languages, if you provide a &quot;trim&quot; method you <b>must</b> also provide a &quot;can_trim&quot; method which exits with code 0 (true).</p> </dd> 
<dt>&quot;zero&quot;</dt> 
<dd> <pre> /path/to/script zero &lt;handle&gt; &lt;count&gt; &lt;offset&gt; &lt;flags&gt;
    </pre> <p>The &quot;flags&quot; parameter can be an empty string or a comma-separated list of the flags: &quot;fua&quot;, &quot;may_trim&quot;, and &quot;fast&quot; (eg. &quot;&quot;, &quot;fua&quot;, &quot;fua,may_trim,fast&quot; are some of the 8 possible values).</p> <p>Unlike in other languages, if you provide a &quot;zero&quot; method you <b>must</b> also provide a &quot;can_zero&quot; method which exits with code 0 (true).</p> <p>To trigger a fallback to &quot;pwrite&quot; on a normal zero request, or to respond quickly to the &quot;fast&quot; flag that a specific zero request is no faster than a corresponding write, the script must output &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; to stderr (possibly followed by a description of the problem) before exiting with code 1 (failure).</p> </dd> 
<dt>&quot;extents&quot;</dt> 
<dd> <pre> /path/to/script extents &lt;handle&gt; &lt;count&gt; &lt;offset&gt; &lt;flags&gt;
    </pre> <p>The &quot;flags&quot; parameter can be an empty string or &quot;req_one&quot;.</p> <p>This must print, one per line on stdout, a list of one or more extents in the format:</p>  <pre> offset length type
    </pre> <p>which correspond to the inputs of the C &quot;nbdkit_add_extent&quot; function (see <b>nbdkit-plugin</b>(3)). The &quot;offset&quot; and &quot;length&quot; fields may use any format understood by <b>nbdkit_parse_size</b>(3). The optional &quot;type&quot; field may be an integer, missing (same as 0), or a comma-separated list of the words &quot;hole&quot; and &quot;zero&quot;. Blank lines and lines beginning with &quot;#&quot; are comments. An example of a valid set of extents covering a &quot;10M&quot; disk where the first megabyte only is allocated data:</p>  <pre> 0  1M
 1M 9M  hole,zero
    </pre> <p>Unlike in other languages, if you provide an &quot;extents&quot; method you <b>must</b> also provide a &quot;can_extents&quot; method which exits with code 0 (true).</p> </dd> 
<dt>&quot;cache&quot;</dt> 
<dd> <pre> /path/to/script cache &lt;handle&gt; &lt;count&gt; &lt;offset&gt;
    </pre> <p>Unlike in other languages, if you provide a &quot;cache&quot; method you <b>must</b> also provide a &quot;can_cache&quot; method which prints &quot;native&quot; and exits with code 0 (true).</p> </dd>
</dl> <h3>Missing callbacks</h3>
<dl> 
<dt>Missing: &quot;name&quot;, &quot;version&quot;, &quot;longname&quot;, &quot;description&quot;, &quot;config_help&quot;</dt> 
<dd>These are not yet supported.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-sh-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-sh-plugin&quot; first appeared in nbdkit 1.8.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b><a href="/docs/linux/man/1-nbdkit-eval-plugin/">nbdkit-eval-plugin</a></b>(1), <b>nbdkit-cc-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
