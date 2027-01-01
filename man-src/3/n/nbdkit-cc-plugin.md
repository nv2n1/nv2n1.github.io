---
title: "nbdkit-cc-plugin(3)"
name: "nbdkit-cc-plugin"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit-cc-plugin/"
description: "nbdkit-cc-plugin – write small nbdkit plugins in inline C (and other languages)"
---

<p>nbdkit-cc-plugin – write small nbdkit plugins in inline C (and other languages)</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit cc /path/to/plugin.c [CC=...] [CFLAGS="..."]
                             [EXTRA_CFLAGS="..."]
                             [other plugin parameters ...]
 nbdkit cc - &lt;&lt;'EOF'
 ... C code ...
 EOF</code></pre><h2>DESCRIPTION</h2>
<p>This plugin allows you to write small <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) plugins in C (and some other languages). When you use this plugin it compiles your source code to a temporary plugin and then jumps into your compiled plugin. It is somewhat similar to <b>nbdkit-sh-plugin</b>(3), except for C source code. This can also be used to write plugins which are &quot;C scripts&quot;.</p>
<p><b>Note</b> this is not the way you normally write nbdkit plugins in C. To understand how to write plugins in C normally, read <b>nbdkit-plugin</b>(3).</p> <h3>Simple plugin example</h3>
<p>Simple plugins from the nbdkit source tree can be compiled and run directly using commands such as:</p>

<pre> $ nbdkit cc plugins/example1/example1.c EXTRA_CFLAGS=&quot;-I. -Iinclude&quot;
</pre>
<p>You can also read the source from stdin using &quot;-&quot;:</p>

<pre> $ nbdkit cc - EXTRA_CFLAGS=&quot;-I. -Iinclude&quot; \
             &lt; plugins/example1/example1.c
</pre>
<p>To replace the compiler flags:</p>

<pre> $ nbdkit cc plugins/example1/example1.c \
             CFLAGS=&quot;-O3 -mavx2 -fPIC -shared&quot;
</pre> <h3>Compiler name and flags</h3>
<p>The plugin parameters &quot;CC&quot;, &quot;CFLAGS&quot; and &quot;EXTRA_CFLAGS&quot; (written in uppercase) can be used to control which C compiler and C compiler flags are used. If not set, the default compiler and flags from when nbdkit was itself compiled from source are used. To see what those were you can do:</p>

<pre> $ nbdkit cc --dump-plugin
 ...
 CC=gcc
 CFLAGS=-g -O2 -fPIC -shared
</pre>
<p>The &quot;CFLAGS&quot; parameter overrides the built-in flags completely. The &quot;EXTRA_CFLAGS&quot; parameter adds extra flags to the built-in flags.</p> <h3>Plugin API version</h3>
<p>Plugins compiled this way must use the same API version as the cc plugin itself uses. Currently this is &quot;NBDKIT_API_VERSION=2&quot;.</p> <h3>C plugin as a self-contained script</h3>
<p>You can create a C plugin which is a self-contained script by adding the following lines at the top and ensuring the C source is executable (&quot;chmod +x plugin.c&quot;):</p>

<pre> #if 0
 exec nbdkit cc &quot;$0&quot; &quot;$@&quot;
 #endif
</pre>
<p>The script can be run as a command with additional nbdkit flags and plugin parameters, eg:</p>

<pre> ./plugin.c -f -v
 ./plugin.c -p 10000 --filter=cow
 ./plugin.c param=1
</pre> <h3>Using this plugin with C++</h3>
<pre> nbdkit cc CC=g++ source.cpp
</pre>
<p>C++ plugin scripts can be created similarly to C, but you must add &quot;CC=g++&quot; as a parameter to exec nbdkit.</p> <h3>Using this plugin with OCaml</h3>
<pre> nbdkit cc CC=ocamlopt \
           CFLAGS=&quot;-output-obj -runtime-variant _pic   NBDKit.cmx -cclib -lnbdkitocaml&quot; \
           source.ml
</pre>
<p>OCaml plugin scripts can be created using this trick:</p>

<pre> (*/.)&gt;/dev/null 2&gt;&amp;1
 exec nbdkit cc &quot;$0&quot; \
      CC=ocamlopt \
      CFLAGS=&quot;-output-obj -runtime-variant _pic   NBDKit.cmx -cclib -lnbdkitocaml&quot; \
      &quot;$@&quot;
 *)
 (* followed by OCaml code for the plugin here *)
</pre>
<p>As with C plugin scripts, the file must be executable. See also <b>nbdkit-ocaml-plugin</b>(3).</p> <h3>Using this plugin with other programming languages</h3>
<p>This plugin can be used with most ahead-of-time compiled programming languages if they can create shared objects (<i>.so</i> files). The only requirement is that the compiler (&quot;CC&quot;) supports an <i>-o</i> option to write a shared object.</p> <h2>PARAMETERS</h2>
<p>The script name, or &quot;-&quot;, must appear as the first parameter.</p>
<dl> 
<dt><b>CC=</b>CC</dt> 
 
<dt><b>CFLAGS=&quot;</b>CFLAGS<b>&quot;</b></dt> 
 
<dt><b>EXTRA_CFLAGS=&quot;</b>EXTRA_CFLAGS<b>&quot;</b></dt> 
<dd>Override the compiler and flags. See &quot;Compiler name and flags&quot; above.</dd>
</dl>
<p>All other parameters on the command line are passed to the plugin.</p> <h2>EXAMPLE</h2>
<pre> $ nbdkit cc - &lt;&lt;'EOF'
 #include &lt;stdint.h&gt;
 #include &lt;string.h&gt;
 #define NBDKIT_API_VERSION 2
 #include &lt;nbdkit-plugin.h&gt;
 char data[10*1024*1024];
 #define THREAD_MODEL NBDKIT_THREAD_MODEL_PARALLEL
 static void *
 my_open (int readonly)
 {
   return NBDKIT_HANDLE_NOT_NEEDED;
 }
 static int64_t
 my_get_size (void *handle)
 {
   return (int64_t) sizeof (data);
 }
 static int
 my_pread (void *handle, void *buf,
           uint32_t count, uint64_t offset,
           uint32_t flags)
 {
   memcpy (buf, data+offset, count);
   return 0;
 }
 static int
 my_pwrite (void *handle, const void *buf,
            uint32_t count, uint64_t offset,
            uint32_t flags)
 {
   memcpy (data+offset, buf, count);
   return 0;
 }
 static struct nbdkit_plugin plugin = {
   .name              = &quot;myplugin&quot;,
   .open              = my_open,
   .get_size          = my_get_size,
   .pread             = my_pread,
   .pwrite            = my_pwrite,
 };
 NBDKIT_REGISTER_PLUGIN(plugin)
 EOF
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-cc-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-cc-plugin&quot; first appeared in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-eval-plugin</b>(3), <b>nbdkit-ocaml-plugin</b>(3), <b>nbdkit-sh-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
