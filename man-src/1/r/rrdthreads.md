---

title: "rrdthreads(1)"
name: "rrdthreads"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdthreads/"
description: "rrdthreads – Provisions for linking the RRD library to use in multi-threaded programs"
---

<p>rrdthreads – Provisions for linking the RRD library to use in multi-threaded programs</p> <h2>SYNOPSIS</h2>
<p>Using librrd in multi-threaded programs requires some extra precautions, as the RRD library in its original form was not thread-safe at all. This document describes requirements and pitfalls on the way to use the multi-threaded version of librrd in your own programs. It also gives hints for future RRD development to keep the library thread-safe.</p><p>Currently only some RRD operations are implemented in a thread-safe way. They all end in the usual ""_r"" suffix.</p><h2>DESCRIPTION</h2>
<p>In order to use librrd in multi-threaded programs you must:</p>
<ul> <li>Link with <i>librrd_th</i> instead of <i>librrd</i> (use &quot;-lrrd_th&quot; when linking)</li> <li>Use the &quot;&quot;_r&quot;&quot; functions instead of the normal API-functions</li> <li>Do not use any at-style time specifications. Parsing of such time specifications is terribly non-thread-safe.</li> <li>Never use non *&quot;_r&quot; functions unless it is explicitly documented that the function is tread-safe.</li> <li>Every thread SHOULD call rrd_get_context() before its first call to any &quot;librrd_th&quot; function in order to set up thread specific data. This is not strictly required, but it is the only way to test if memory allocation can be done by this function. Otherwise the program may die with a SIGSEGV in a low-memory situation.</li> <li>Always call rrd_error_clear() before any call to the library. Otherwise the call might fail due to some earlier error.</li>
</ul> <h3>NOTES FOR RRD CONTRIBUTORS</h3>
<p>Some precautions must be followed when developing RRD from now on:</p>
<dl> 
<dt>•</dt> 
<dd>Only use thread-safe functions in library code. Many often used libc functions aren't thread-safe. Take care in the following situations or when using the following library functions:</dd>
</dl> <ul> <li>Direct calls to strerror() must be avoided: use rrd_strerror() instead, it provides a per-thread error message.</li> <li>The &quot;getpw*&quot;, &quot;getgr*&quot;, &quot;gethost*&quot; function families (and some more &quot;get*&quot; functions) are not thread-safe: use the *&quot;_r&quot; variants</li> <li>Time functions: &quot;asctime&quot;, &quot;ctime&quot;, &quot;gmtime&quot;, &quot;localtime&quot;: use *&quot;_r&quot; variants</li> <li>&quot;strtok&quot;: use &quot;strtok_r&quot;</li> <li>&quot;tmpnam&quot;: use &quot;tmpnam_r&quot;</li> <li>Many others (lookup documentation)</li>
</ul> 
<ul> <li>A header file named <i>rrd_is_thread_safe.h</i> is provided that works with the GNU C-preprocessor to &quot;poison&quot; some of the most common non-thread-safe functions using the &quot;#pragma GCC poison&quot; directive. Just include this header in source files you want to keep thread-safe.</li> <li>Do not introduce global variables! <p>If you really, really have to use a global variable you may add a new field to the &quot;rrd_context&quot; structure and modify <i>rrd_error.c</i>, <i>rrd_thread_safe.c</i> and <i>rrd_non_thread_safe.c</i></p> </li> <li>Do not use &quot;getopt&quot; or &quot;getopt_long&quot; in *&quot;_r&quot; (neither directly nor indirectly). <p>&quot;getopt&quot; uses global variables and behaves badly in a multi-threaded application when called concurrently. Instead provide a *_r function taking all options as function parameters. You may provide argc and **argv arguments for variable length argument lists. See &quot;rrd_update_r&quot; as an example.</p> </li> <li>Do not use the &quot;rrd_parsetime&quot; function! <p>It uses lots of global variables. You may use it in functions not designed to be thread-safe, like in functions wrapping the &quot;_r&quot; version of some operation (e.g., &quot;rrd_create&quot;, but not in &quot;rrd_create_r&quot;)</p> </li>
</ul> <h3>CURRENTLY IMPLEMENTED THREAD SAFE FUNCTIONS</h3>
<p>Currently there exist thread-safe variants of &quot;rrd_update&quot;, &quot;rrd_create&quot;, &quot;rrd_dump&quot;, &quot;rrd_info&quot;, &quot;rrd_last&quot;, and &quot;rrd_fetch&quot;.</p> <h2>AUTHOR</h2>
<p>Peter Stamfest &lt;peter@stamfest.at&gt;</p>
