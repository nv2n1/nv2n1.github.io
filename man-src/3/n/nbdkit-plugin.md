---
title: "nbdkit-plugin(3)"
name: "nbdkit-plugin"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit-plugin/"
description: "nbdkit-plugin – how to write nbdkit plugins"
---

<p>nbdkit-plugin – how to write nbdkit plugins</p> <h2>SYNOPSIS</h2>
<pre><code> #define NBDKIT_API_VERSION 2
 #include &lt;nbdkit-plugin.h&gt;
 #define THREAD_MODEL NBDKIT_THREAD_MODEL_SERIALIZE_ALL_REQUESTS
 static void *
 myplugin_open (void)
 {
   /* create a handle ... */
   return handle;
 }
 static struct nbdkit_plugin plugin = {
   .name              = "myplugin",
   .open              = myplugin_open,
   .get_size          = myplugin_get_size,
   .pread             = myplugin_pread,
   .pwrite            = myplugin_pwrite,
   /* etc */
 };
 NBDKIT_REGISTER_PLUGIN(plugin)</code></pre><p>Compile the plugin as a shared library:</p><pre><code> gcc -fPIC -shared myplugin.c -o myplugin.so</code></pre><p>and load it into nbdkit:</p><pre><code> nbdkit [--args ...] ./myplugin.so [key=value ...]</code></pre><p>When debugging, use the -fv options:</p><pre><code> nbdkit -fv ./myplugin.so [key=value ...]</code></pre><h2>DESCRIPTION</h2>
<p>An nbdkit plugin is a new source device which can be served using the Network Block Device (NBD) protocol. This manual page describes how to create an nbdkit plugin in C.</p>
<p>To see example plugins: https://gitlab.com/nbdkit/nbdkit/tree/master/plugins</p>
<p>To write plugins in other languages, see: <b><a href="/docs/linux/man/3-nbdkit-cc-plugin/">nbdkit-cc-plugin</a></b>(3), <b>nbdkit-golang-plugin</b>(3), <b>nbdkit-lua-plugin</b>(3), <b>nbdkit-ocaml-plugin</b>(3), <b>nbdkit-perl-plugin</b>(3), <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3), <b>nbdkit-rust-plugin</b>(3), <b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3), <b>nbdkit-tcl-plugin</b>(3) .</p> <h3>API and ABI guarantee for C plugins</h3>
<p>Plugins written in C have an ABI guarantee: a plugin compiled against an older version of nbdkit will still work correctly when loaded with a newer nbdkit. We also try (but cannot guarantee) to support plugins compiled against a newer version of nbdkit when loaded with an older nbdkit, although the plugin may have reduced functionality if it depends on features only provided by newer nbdkit.</p>
<p>For plugins written in C, we also provide an API guarantee: a plugin written against an older header will still compile unmodified with a newer nbdkit.</p>
<p>The API guarantee does not always apply to plugins written in other (non-C) languages which may have to adapt to changes when recompiled against a newer nbdkit.</p> <h2>WRITING AN NBDKIT PLUGIN</h2> <h3>&quot;#define NBDKIT_API_VERSION 2&quot;</h3>
<p>Plugins must choose which API version they want to use, by defining NBDKIT_API_VERSION before including &quot;&lt;nbdkit-plugin.h&gt;&quot; (or any other nbdkit header).</p>
<p>If omitted, the default version is 1 for backwards-compatibility with nbdkit v1.1.26 and earlier; however, it is recommended that new plugins be written to the maximum version (currently 2) as it enables more features and better interaction with nbdkit filters.</p>
<p>The rest of this document only covers the version 2 interface. A newer nbdkit will always support plugins written in C which use any prior API version.</p> <h3>&quot;#include &lt;nbdkit-plugin.h&gt;&quot;</h3>
<p>All plugins should start by including this header file (after optionally choosing an API version).</p> <h3>&quot;#define THREAD_MODEL ...&quot;</h3>
<p>All plugins must define a thread model. See &quot;Threads&quot; below for details. It is generally safe to use:</p>

<pre> #define THREAD_MODEL NBDKIT_THREAD_MODEL_SERIALIZE_ALL_REQUESTS
</pre> <h3>&quot;struct nbdkit_plugin&quot;</h3>
<p>All plugins must define and register one &quot;struct nbdkit_plugin&quot;, which contains the name of the plugin and pointers to callback functions, and use the NBDKIT_REGISTER_PLUGIN(plugin) macro:</p>

<pre> static struct nbdkit_plugin plugin = {
   .name              = &quot;myplugin&quot;,
   .longname          = &quot;My Plugin&quot;,
   .description       = &quot;This is my great plugin for nbdkit&quot;,
   .open              = myplugin_open,
   .get_size          = myplugin_get_size,
   .pread             = myplugin_pread,
   .pwrite            = myplugin_pwrite,
   /* etc */
 };
 NBDKIT_REGISTER_PLUGIN(plugin)
</pre>
<p>The &quot;.name&quot; field is the name of the plugin.</p>
<p>The callbacks are described below (see &quot;CALLBACKS&quot;). Only &quot;.name&quot;, &quot;.open&quot;, &quot;.get_size&quot; and &quot;.pread&quot; are required. All other callbacks can be omitted, although typical plugins need to use more.</p> <h3>Callback lifecycle</h3>
<p>Callbacks are called in the following order over the lifecycle of the plugin:</p>

<pre>         ┌──────────────────┐
         │ load             │
         └─────────┬────────┘
                   │           configuration phase starts     ─┐
         ┌─────────┴────────┐                                  ┆
         │ config           │  config is called once per       ┆
         └─────────┬────────┘↺ key=value on the command line   ┆
         ┌─────────┴────────┐                                  ┆
         │ config_complete  │                                  ┆
         └─────────┬────────┘                                  ┆
         ┌─────────┴────────┐                                  ┆
         │ thread_model     │                                  ┆
         └─────────┬────────┘  configuration phase ends       ─┘
         ┌─────────┴────────┐
         │ get_ready        │
         └─────────┬────────┘
                   │           nbdkit forks into the background
         ┌─────────┴────────┐
         │ after_fork       │
         └─────────┬────────┘
                   │           nbdkit starts serving clients
                   │
        ┌──────────┴─────────────┬─ ─ ─ ─ ─ ─ ─ ─ ─
 ┌──────┴─────┐ client #1        │
 │ preconnect │                  │
 └──────┬─────┘                  │
 ┌──────┴─────┐                  │
 │list_exports│                  │
 └──────┬─────┘                  │
 ┌──────┴─────┐                  │
 │ open       │                  │
 └──────┬─────┘                  │
 ┌──────┴─────┐  NBD option      │
 │ can_write  │  negotiation     │
 └──────┬─────┘                  │
 ┌──────┴─────┐           ┌──────┴─────┐ client #2
 │ get_size   │           │ preconnect │
 └──────┬─────┘           └──────┬─────┘
 ┌──────┴─────┐ data
 │ pread      │ serving
 └──────┬─────┘↺                ...
 ┌──────┴─────┐
 │ pwrite     │
 └──────┬─────┘↺          ┌──────┴─────┐
 ┌──────┴─────┐           │ close      │
 │ close      │           └────────────┘
 └────────────┘
                   │           before nbdkit exits
                   │
         ┌─────────┴────────┐
         │ cleanup          │
         └─────────┬────────┘
         ┌─────────┴────────┐
         │ unload           │
         └──────────────────┘
</pre>
<p><i>Notes</i></p>
<dl> 
<dt>&quot;nbdkit --dump-plugin&quot;</dt> 
<dd>The order of calls when the user queries the plugin is slightly different: &quot;.config&quot; is called once for each parameter. &quot;.config_complete&quot; is <i>not</i> called. &quot;.thread_model&quot; is called after &quot;.config&quot;.</dd> 
<dt>&quot;.get_ready&quot;</dt> 
<dd>This is the last chance to do any global preparation that is needed to serve connections. In particular, error messages here will be visible to the user, but they might not be in &quot;.after_fork&quot; (see below). <p>Plugins should not create background threads here. Use &quot;.after_fork&quot; instead.</p> </dd> 
<dt>&quot;.after_fork&quot;</dt> 
<dd>&quot;.after_fork&quot; is called after the server has forked into the background and changed UID and directory. If a plugin needs to create background threads (or uses an external library that creates threads) it should do so here, because background threads are invalidated by fork. <p>Because the server may have forked into the background, error messages and failures from &quot;.after_fork&quot; cannot be seen by the user unless they look through syslog. An error in &quot;.after_fork&quot; can appear to the user as if nbdkit “just died”. So in almost all cases it is better to use &quot;.get_ready&quot; instead of this callback, or to do as much preparation work as possible in &quot;.get_ready&quot; and only start background threads here.</p> <p>The server doesn't always fork (eg. if the <i>-f</i> flag is used), but even so this callback will be called. If you want to find out if the server forked between &quot;.get_ready&quot; and &quot;.after_fork&quot; use <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2).</p> </dd> 
<dt>&quot;.preconnect&quot; and &quot;.open&quot;</dt> 
<dd>&quot;.preconnect&quot; is called when a TCP connection has been made to the server. This happens early, before NBD or TLS negotiation. <p>&quot;.open&quot; is called when a new client has connected and finished the NBD handshake. TLS negotiation (if used) has been completed successfully.</p> </dd> 
<dt>&quot;.can_write&quot;, &quot;.get_size&quot; and other option negotiation callbacks</dt> 
<dd>These are called during option negotiation with the client, but before any data is served. These callbacks may return different values across different &quot;.open&quot; calls, but within a single connection, they are called at most once and cached by nbdkit for that connection.</dd> 
<dt>&quot;.pread&quot;, &quot;.pwrite&quot; and other data serving callbacks</dt> 
<dd>After option negotiation has finished, these may be called to serve data. Depending on the thread model chosen, they might be called in parallel from multiple threads. The data serving callbacks include a flags argument; the results of the negotiation callbacks influence whether particular flags will ever be passed to a data callback.</dd> 
<dt>&quot;.cleanup&quot; and &quot;.unload&quot;</dt> 
<dd>The difference between these two methods is that &quot;.cleanup&quot; is called before any filter has been removed from memory with <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3). When &quot;.unload&quot; is called, nbdkit is in the middle of calling <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3). Most plugins do not need to worry about this difference.</dd>
</dl> <h3>Flags</h3>
<p>The following flags are defined by nbdkit, and used in various data serving callbacks as follows:</p>
<dl> 
<dt>&quot;NBDKIT_FLAG_MAY_TRIM&quot;</dt> 
<dd>This flag is used by the &quot;.zero&quot; callback; there is no way to disable this flag, although a plugin that does not support trims as a way to write zeroes may ignore the flag without violating expected semantics.</dd> 
<dt>&quot;NBDKIT_FLAG_FUA&quot;</dt> 
<dd>This flag represents Forced Unit Access semantics. It is used by the &quot;.pwrite&quot;, &quot;.zero&quot;, and &quot;.trim&quot; callbacks to indicate that the plugin must not return a result until the action has landed in persistent storage. This flag will not be sent to the plugin unless &quot;.can_fua&quot; is provided and returns &quot;NBDKIT_FUA_NATIVE&quot;.</dd>
</dl>
<p>The following defines are valid as successful return values for &quot;.can_fua&quot;:</p>
<dl> 
<dt>&quot;NBDKIT_FUA_NONE&quot;</dt> 
<dd>Forced Unit Access is not supported; the client must manually request a flush after writes have completed. The &quot;NBDKIT_FLAG_FUA&quot; flag will not be passed to the plugin's write callbacks.</dd> 
<dt>&quot;NBDKIT_FUA_EMULATE&quot;</dt> 
<dd>The client may request Forced Unit Access, but it is implemented by emulation, where nbdkit calls &quot;.flush&quot; after a write operation; this is semantically correct, but may hurt performance as it tends to flush more data than just what the client requested. The &quot;NBDKIT_FLAG_FUA&quot; flag will not be passed to the plugin's write callbacks.</dd> 
<dt>&quot;NBDKIT_FUA_NATIVE&quot;</dt> 
<dd>The client may request Forced Unit Access, which results in the &quot;NBDKIT_FLAG_FUA&quot; flag being passed to the plugin's write callbacks (&quot;.pwrite&quot;, &quot;.trim&quot;, and &quot;.zero&quot;). When the flag is set, these callbacks must not return success until the client's request has landed in persistent storage.</dd>
</dl>
<p>The following defines are valid as successful return values for &quot;.can_cache&quot;:</p>
<dl> 
<dt>&quot;NBDKIT_CACHE_NONE&quot;</dt> 
<dd>The server does not advertise caching support, and rejects any client-requested caching. Any &quot;.cache&quot; callback is ignored.</dd> 
<dt>&quot;NBDKIT_CACHE_EMULATE&quot;</dt> 
<dd>The nbdkit server advertises cache support to the client, where the client may request that the server cache a region of the export to potentially speed up future read and/or write operations on that region. The nbdkit server implements the caching by calling &quot;.pread&quot; and ignoring the results. This option exists to ease the implementation of a common form of caching; any &quot;.cache&quot; callback is ignored.</dd> 
<dt>&quot;NBDKIT_CACHE_NATIVE&quot;</dt> 
<dd>The nbdkit server advertises cache support to the client, where the client may request that the server cache a region of the export to potentially speed up future read and/or write operations on that region. The nbdkit server calls the &quot;.cache&quot; callback to perform the caching; if that callback is missing, the client's cache request succeeds without doing anything.</dd>
</dl> <h3>Threads</h3>
<p>Each nbdkit plugin must declare its maximum thread safety model by defining the &quot;THREAD_MODEL&quot; macro. (This macro is used by &quot;NBDKIT_REGISTER_PLUGIN&quot;). Additionally, a plugin may implement the &quot;.thread_model&quot; callback, called right after &quot;.config_complete&quot; to make a runtime decision on which thread model to use. The nbdkit server chooses the most restrictive model between the plugin's &quot;THREAD_MODEL&quot;, the &quot;.thread_model&quot; if present, any restrictions requested by filters, and any limitations imposed by the operating system.</p>
<p>In &quot;nbdkit --dump-plugin PLUGIN&quot; output, the &quot;max_thread_model&quot; line matches the &quot;THREAD_MODEL&quot; macro, and the &quot;thread_model&quot; line matches what the system finally settled on after applying all restrictions.</p>
<p>The possible settings for &quot;THREAD_MODEL&quot; are defined below.</p>
<dl> 
<dt>&quot;#define THREAD_MODEL NBDKIT_THREAD_MODEL_SERIALIZE_CONNECTIONS&quot;</dt> 
<dd>Only a single handle can be open at any time, and all requests happen from one thread. <p>Note this means only one client can connect to the server at any time. If a second client tries to connect it will block waiting for the first client to close the connection.</p> </dd> 
<dt>&quot;#define THREAD_MODEL NBDKIT_THREAD_MODEL_SERIALIZE_ALL_REQUESTS&quot;</dt> 
<dd><i>This is a safe default for most plugins</i>. <p>Multiple handles can be open at the same time, but requests are serialized so that for the plugin as a whole only one open/read/write/close (etc) request will be in progress at any time.</p> <p>This is a useful setting if the library you are using is not thread-safe. However performance may not be good.</p> </dd> 
<dt>&quot;#define THREAD_MODEL NBDKIT_THREAD_MODEL_SERIALIZE_REQUESTS&quot;</dt> 
<dd>Multiple handles can be open and multiple data requests can happen in parallel. However only one request will happen per handle at a time (but requests on different handles might happen concurrently).</dd> 
<dt>&quot;#define THREAD_MODEL NBDKIT_THREAD_MODEL_PARALLEL&quot;</dt> 
<dd>Multiple handles can be open and multiple data requests can happen in parallel (even on the same handle). The server may reorder replies, answering a later request before an earlier one. <p>All the libraries you use must be thread-safe and reentrant, and any code that creates a file descriptor should atomically set &quot;FD_CLOEXEC&quot; if you do not want it accidentally leaked to another thread's child process. You may also need to provide mutexes for fields in your connection handle.</p> </dd>
</dl>
<p>If none of the above thread models are suitable, use &quot;NBDKIT_THREAD_MODEL_PARALLEL&quot; and implement your own locking using &quot;pthread_mutex_t&quot; etc.</p> <h3>Error handling</h3>
<p>If there is an error in the plugin, the plugin should call <b>nbdkit_error</b>(3) to report an error message. Then, the callback should return the appropriate error indication, eg. &quot;NULL&quot; or -1.</p>
<p>More information about these functions and <b>nbdkit_verror</b>(3) can be found in the separate manual page about them.</p>
<p>If your plugin does not overwrite global &quot;errno&quot; when returning from system call failures (usually true for plugins written in C, often false for plugins written in high level scripting languages), then you can set &quot;.errno_is_preserved = 1&quot; in the plugin struct.</p> <h2>CALLBACKS</h2> <h3>&quot;.name&quot;</h3>
<pre> const char *name;
</pre>
<p>This field (a string) is required, and <b>must</b> contain only ASCII alphanumeric characters or non-leading dashes, and be unique amongst all plugins.</p> <h3>&quot;.version&quot;</h3>
<pre> const char *version;
</pre>
<p>Plugins may optionally set a version string which is displayed in help and debugging output. (See also &quot;VERSION&quot; below)</p> <h3>&quot;.longname&quot;</h3>
<pre> const char *longname;
</pre>
<p>An optional free text name of the plugin. This field is used in error messages.</p> <h3>&quot;.description&quot;</h3>
<pre> const char *description;
</pre>
<p>An optional multi-line description of the plugin.</p> <h3>&quot;.load&quot;</h3>
<pre> void load (void);
</pre>
<p>This is called once just after the plugin is loaded into memory. You can use this to perform any global initialization needed by the plugin.</p> <h3>&quot;.unload&quot;</h3>
<pre> void unload (void);
</pre>
<p>This may be called once just before the plugin is unloaded from memory. Note that it's not guaranteed that &quot;.unload&quot; will always be called (eg. the server might be killed or segfault), so you should try to make the plugin as robust as possible by not requiring cleanup. See also &quot;SHUTDOWN&quot; below.</p> <h3>&quot;.dump_plugin&quot;</h3>
<pre> void dump_plugin (void);
</pre>
<p>This optional callback is called when the &quot;nbdkit plugin --dump-plugin&quot; command is used. It should print any additional informative &quot;key=value&quot; fields to stdout as needed. Prefixing the keys with the name of the plugin will avoid conflicts.</p> <h3>&quot;.config&quot;</h3>
<pre> int config (const char *key, const char *value);
</pre>
<p>On the nbdkit command line, after the plugin filename, come an optional list of &quot;key=value&quot; arguments. These are passed to the plugin through this callback when the plugin is first loaded and before any connections are accepted.</p>
<p>This callback may be called zero or more times.</p>
<p>Both &quot;key&quot; and &quot;value&quot; parameters will be non-NULL. The strings are owned by nbdkit but will remain valid for the lifetime of the plugin, so the plugin does not need to copy them.</p>
<p>The key will be a non-empty string beginning with an ASCII alphabetic character (&quot;A-Z&quot; &quot;a-z&quot;). The rest of the key must contain only ASCII alphanumeric plus period, underscore or dash characters (&quot;A-Z&quot; &quot;a-z&quot; &quot;0-9&quot; &quot;.&quot; &quot;_&quot; &quot;-&quot;). The value may be an arbitrary string, including an empty string.</p>
<p>The names of &quot;key&quot;s accepted by plugins is up to the plugin, but you should probably look at other plugins and follow the same conventions.</p>
<p>If the value is a relative path, then note that the server changes directory when it starts up. See <b>nbdkit_realpath</b>(3).</p>
<p>If <b>nbdkit_stdio_safe</b>(3) returns 1, the value of the configuration parameter may be used to trigger reading additional data through stdin (such as a password or inline script).</p>
<p>If the &quot;.config&quot; callback is not provided by the plugin, and the user tries to specify any &quot;key=value&quot; arguments, then nbdkit will exit with an error.</p>
<p>If there is an error, &quot;.config&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.magic_config_key&quot;</h3>
<pre> const char *magic_config_key;
</pre>
<p>This optional string can be used to set a &quot;magic&quot; key used when parsing plugin parameters. It affects how &quot;bare parameters&quot; (those which do not contain an &quot;=&quot; character) are parsed on the command line.</p>
<p>If &quot;magic_config_key != NULL&quot; then any bare parameters are passed to the &quot;.config&quot; method as: &quot;config (magic_config_key, argv[i]);&quot;.</p>
<p>If &quot;magic_config_key&quot; is not set then we behave as in nbdkit &lt; 1.7: If the first parameter on the command line is bare then it is passed to the &quot;.config&quot; method as: &quot;config (&quot;script&quot;, value);&quot;. Any other bare parameters give errors.</p> <h3>&quot;.config_complete&quot;</h3>
<pre> int config_complete (void);
</pre>
<p>This optional callback is called after all the configuration has been passed to the plugin. It is a good place to do checks, for example that the user has passed the required parameters to the plugin.</p>
<p>If there is an error, &quot;.config_complete&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.config_help&quot;</h3>
<pre> const char *config_help;
</pre>
<p>This optional multi-line help message should summarize any &quot;key=value&quot; parameters that it takes. It does <i>not</i> need to repeat what already appears in &quot;.description&quot;.</p>
<p>If the plugin doesn't take any config parameters you should probably omit this.</p> <h3>&quot;.thread_model&quot;</h3>
<pre> int thread_model (void)
</pre>
<p>This optional callback is called after all the configuration has been passed to the plugin. It can be used to force a stricter thread model based on configuration, compared to &quot;THREAD_MODEL&quot;. See &quot;Threads&quot; above for details. Attempts to request a looser (more parallel) model are silently ignored.</p>
<p>If there is an error, &quot;.thread_model&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.get_ready&quot;</h3>
<pre> int get_ready (void);
</pre>
<p>This optional callback is called before the server starts serving. It is called before the server forks or changes directory. It is ordinarily the last chance to do any global preparation that is needed to serve connections.</p>
<p>If there is an error, &quot;.get_ready&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.after_fork&quot;</h3>
<pre> int after_fork (void);
</pre>
<p>This optional callback is called before the server starts serving. It is called after the server forks and changes directory. If a plugin needs to create background threads (or uses an external library that creates threads) it should do so here, because background threads are killed by fork. However you should try to do as little as possible here because error reporting is difficult. See &quot;Callback lifecycle&quot; above.</p>
<p>If there is an error, &quot;.after_fork&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.cleanup&quot;</h3>
<pre> void cleanup (void);
</pre>
<p>This optional callback is called after the server has closed all connections and is preparing to unload. It is only reached in the same cases that the &quot;.after_fork&quot; callback was used, making it a good place to clean up any background threads. However, it is not guaranteed that this callback will be reached, so you should try to make the plugin as robust as possible by not requiring cleanup. See also &quot;SHUTDOWN&quot; below.</p> <h3>&quot;.preconnect&quot;</h3>
<pre> int preconnect (int readonly);
</pre>
<p>This optional callback is called when a TCP connection has been made to the server. This happens early, before NBD or TLS negotiation. If TLS authentication is required to access the server, then it has <b>not</b> been negotiated at this point.</p>
<p>For security reasons (to avoid denial of service attacks) this callback should be written to be as fast and take as few resources as possible. If you use this callback, only use it to do basic access control, such as checking <b>nbdkit_peer_name</b>(3), <b>nbdkit_peer_pid</b>(3), <b>nbdkit_peer_uid</b>(3), <b>nbdkit_peer_gid</b>(3) against a list of permitted source addresses (see &quot;PEER NAME&quot; and <b><a href="/docs/linux/man/1-nbdkit-ip-filter/">nbdkit-ip-filter</a></b>(1)). It may be better to do access control outside the server, for example using TCP wrappers or a firewall.</p>
<p>The &quot;readonly&quot; flag informs the plugin that the server was started with the <i>-r</i> flag on the command line.</p>
<p>Returning 0 will allow the connection to continue. If there is an error or you want to deny the connection, call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.list_exports&quot;</h3>
<pre> int list_exports (int readonly, int is_tls,
                   struct nbdkit_exports *exports);
</pre>
<p>This optional callback is called if the client tries to list the exports served by the plugin (using &quot;NBD_OPT_LIST&quot;). If the plugin does not supply this callback then the result of &quot;.default_export&quot; is advertised as the lone export. The NBD protocol defines &quot;&quot; as the default export, so this is suitable for plugins which ignore the export name and always serve the same content. See also &quot;EXPORT NAME&quot; below.</p>
<p>The &quot;readonly&quot; flag informs the plugin that the server was started with the <i>-r</i> flag on the command line, which is the same value passed to &quot;.preconnect&quot; and &quot;.open&quot;. However, the NBD protocol does not yet have a way to let the client advertise an intent to be read-only even when the server allows writes, so this parameter may not be as useful as it appears.</p>
<p>The &quot;is_tls&quot; flag informs the plugin whether this listing was requested after the client has completed TLS negotiation. When running the server in a mode that permits but does not require TLS, be careful that any exports listed when &quot;is_tls&quot; is &quot;false&quot; do not leak unintended information.</p>
<p>The &quot;exports&quot; parameter is an opaque object for collecting the list of exports. Call &quot;nbdkit_add_export&quot; as needed to add specific exports to the list.</p>

<pre> int nbdkit_add_export (struct nbdkit_export *exports,
                        const char *name, const char *description);
</pre>
<p>The &quot;name&quot; must be a non-NULL, UTF-8 string between 0 and 4096 bytes in length. Export names must be unique. &quot;description&quot; is an optional description of the export which some clients can display but which is otherwise unused (if you don't want a description, you can pass this parameter as &quot;NULL&quot;). The string(s) are copied into the exports list so you may free them immediately after calling this function. &quot;nbdkit_add_export&quot; returns 0 on success or -1 on failure; on failure <b>nbdkit_error</b>(3) has already been called, with &quot;errno&quot; set to a suitable value.</p>
<p>There are also situations where a plugin may wish to duplicate the nbdkit default behavior of supplying an export list containing only the result of &quot;.default_export&quot; when &quot;.list_exports&quot; is missing; this is most common in a language binding where it is not known at compile time whether the language script will be providing an implementation for &quot;.list_exports&quot;, and is done by calling &quot;nbdkit_use_default_export&quot;.</p>

<pre> int nbdkit_use_default_export (struct nbdkit_export *exports);
</pre>
<p>&quot;nbdkit_use_default_export&quot; returns 0 on success or -1 on failure; on failure <b>nbdkit_error</b>(3) has already been called, with &quot;errno&quot; set to a suitable value.</p>
<p>The plugin may also leave the export list empty, by not calling either helper. Once the plugin is happy with the list contents, returning 0 will send the list of exports back to the client. If there is an error, &quot;.list_exports&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.default_export&quot;</h3>
<pre> const char *default_export (int readonly, int is_tls);
</pre>
<p>This optional callback is called if the client tries to connect to the default export &quot;&quot;, where the plugin provides a UTF-8 string between 0 and 4096 bytes. If the plugin does not supply this callback, the connection continues with the empty name; if the plugin returns a valid string, nbdkit behaves as if the client had passed that string instead of an empty name, and returns that name to clients that support it (see the &quot;NBD_INFO_NAME&quot; response to &quot;NBD_OPT_GO&quot;). Similarly, if the plugin does not supply a &quot;.list_exports&quot; callback, the result of this callback determines what export name to advertise to a client requesting an export list.</p>
<p>The &quot;readonly&quot; flag informs the plugin that the server was started with the <i>-r</i> flag on the command line, which is the same value passed to &quot;.preconnect&quot; and &quot;.open&quot;. However, the NBD protocol does not yet have a way to let the client advertise an intent to be read-only even when the server allows writes, so this parameter may not be as useful as it appears.</p>
<p>The &quot;is_tls&quot; flag informs the plugin whether the canonical name for the default export is being requested after the client has completed TLS negotiation. When running the server in a mode that permits but does not require TLS, be careful that a default export name does not leak unintended information.</p>
<p>If the plugin returns &quot;NULL&quot; or an invalid string (such as longer than 4096 bytes), the client is not permitted to connect to the default export. However, this is not an error in the protocol, so it is not necessary to call <b>nbdkit_error</b>(3).</p> <h3>&quot;.open&quot;</h3>
<pre> void *open (int readonly);
</pre>
<p>This is called when a new client connects to the nbdkit server. The callback should allocate a handle and return it. This handle is passed back to other callbacks and could be freed in the &quot;.close&quot; callback.</p>
<p>Note that the handle is completely opaque to nbdkit, but it must not be NULL. If you don't need to use a handle, return &quot;NBDKIT_HANDLE_NOT_NEEDED&quot; which is a static non-NULL pointer.</p>
<p>The &quot;readonly&quot; flag informs the plugin that the server was started with the <i>-r</i> flag on the command line which forces connections to be read-only. Note that the plugin may <i>additionally</i> force the connection to be readonly (even if this flag is false) by returning false from the &quot;.can_write&quot; callback. So if your plugin can only serve read-only, you can ignore this parameter.</p>
<p>If the plugin wants to differentiate the content it serves based on client input, then this is the spot to use <b>nbdkit_export_name</b>(3) to determine which export the client requested. See also &quot;EXPORT NAME AND TLS&quot; below.</p>
<p>This callback is called after the NBD handshake has completed; if the server requires TLS authentication, then that has occurred as well. But if the server is set up to have optional TLS authentication, you may check <b>nbdkit_is_tls</b>(3) to learn whether the client has completed TLS authentication. When running the server in a mode that permits but does not require TLS, be careful that you do not allow unauthenticated clients to cause a denial of service against authentication.</p>
<p>If there is an error, &quot;.open&quot; should call <b>nbdkit_error</b>(3) with an error message and return &quot;NULL&quot;.</p> <h3>&quot;.close&quot;</h3>
<pre> void close (void *handle);
</pre>
<p>This is called when the client closes the connection. It should clean up any per-connection resources.</p>
<p>Note there is no way in the NBD protocol to communicate close errors back to the client, for example if your plugin calls <b><a href="/docs/linux/man/2-close/">close</a></b>(2) and you are checking for errors (as you should do). Therefore the best you can do is to log the error on the server. Well-behaved NBD clients <i>should</i> try to flush the connection before it is closed and check for errors, but obviously this is outside the scope of nbdkit.</p> <h3>&quot;.get_size&quot;</h3>
<pre> int64_t get_size (void *handle);
</pre>
<p>This is called during the option negotiation phase of the protocol to get the size (in bytes) of the block device being exported.</p>
<p>The returned size must be ≥ 0. If there is an error, &quot;.get_size&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.export_description&quot;</h3>
<pre> const char *export_description (void *handle);
</pre>
<p>This is called during the option negotiation phase only if the client specifically requested an export description (see the &quot;NBD_INFO_DESCRIPTION&quot; response to &quot;NBD_OPT_GO&quot;). Any description provided must be human-readable UTF-8, no longer than 4096 bytes. Ideally, this description should match any description set during &quot;.list_exports&quot;, but that is not enforced.</p>
<p>If the plugin returns &quot;NULL&quot; or an invalid string (such as longer than 4096 bytes), or if this callback is omitted, no description is offered to the client. As this is not an error in the protocol, it is not necessary to call <b>nbdkit_error</b>(3). If the callback will not be returning a compile-time constant string, you may find <b>nbdkit_strdup_intern</b>(3) helpful for returning a value that avoids a memory leak.</p> <h3>&quot;.block_size&quot;</h3>
<pre> int block_size (void *handle, uint32_t *minimum,
                 uint32_t *preferred, uint32_t *maximum);
</pre>
<p>This is called during the option negotiation phase of the protocol to get the minimum, preferred and maximum block size (all in bytes) of the block device. The client should obey these constraints by not making requests which are smaller than the minimum size or larger than the maximum size, and usually making requests of a multiple of the preferred size. Furthermore requests should be aligned to at least the minimum block size, and usually the preferred block size.</p>
<p>&quot;Preferred&quot; block size in the NBD specification can be misinterpreted. It means the I/O size which does not have a penalty for read-modify-write.</p>
<p>Even if the plugin implements this callback, this does <b>not</b> mean that all client requests will obey the constraints. A client could still ignore the constraints. nbdkit passes all requests through to the plugin, because what the plugin does depends on the plugin's policy. It might decide to serve the requests correctly anyway, or reject them with an error. Plugins can avoid this complexity by using <b><a href="/docs/linux/man/1-nbdkit-blocksize-policy-filter/">nbdkit-blocksize-policy-filter</a></b>(1) which allows both setting/adjusting the constraints, and selecting an error policy.</p>
<p>The minimum block size must be ≥ 1. The maximum block size must be ≤ 0xffff_ffff. minimum ≤ preferred ≤ maximum.</p>
<p>As a special case, the plugin may return minimum == preferred == maximum == 0, meaning no information.</p>
<p>If this callback is not used, then the NBD protocol assumes by default minimum = 1, preferred = 4096. (Maximum block size depends on various factors, see the NBD protocol specification, section &quot;Block size constraints&quot;).</p> <h3>&quot;.can_write&quot;</h3>
<pre> int can_write (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the handle supports writes.</p>
<p>If there is an error, &quot;.can_write&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then we return true iff a &quot;.pwrite&quot; callback has been defined.</p> <h3>&quot;.can_flush&quot;</h3>
<pre> int can_flush (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the handle supports the flush-to-disk operation.</p>
<p>If there is an error, &quot;.can_flush&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then we return true iff a &quot;.flush&quot; callback has been defined.</p> <h3>&quot;.is_rotational&quot;</h3>
<pre> int is_rotational (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the backing disk is a rotational medium (like a traditional hard disk) or not (like an SSD). If true, this may cause the client to reorder requests to make them more efficient for a slow rotating disk.</p>
<p>If there is an error, &quot;.is_rotational&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then we return false.</p> <h3>&quot;.can_trim&quot;</h3>
<pre> int can_trim (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the plugin supports the trim/discard operation for punching holes in the backing storage.</p>
<p>If there is an error, &quot;.can_trim&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then we return true iff a &quot;.trim&quot; callback has been defined.</p> <h3>&quot;.can_zero&quot;</h3>
<pre> int can_zero (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the plugin wants the &quot;.zero&quot; callback to be utilized. Support for writing zeroes is still advertised to the client (unless the <b><a href="/docs/linux/man/1-nbdkit-nozero-filter/">nbdkit-nozero-filter</a></b>(1) is also used), so returning false merely serves as a way to avoid complicating the &quot;.zero&quot; callback to have to fail with &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; on the connections where it will never be more efficient than using &quot;.pwrite&quot; up front.</p>
<p>If there is an error, &quot;.can_zero&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then for a normal zero request, nbdkit always tries &quot;.zero&quot; first if it is present, and gracefully falls back to &quot;.pwrite&quot; if &quot;.zero&quot; was absent or failed with &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot;.</p> <h3>&quot;.can_fast_zero&quot;</h3>
<pre> int can_fast_zero (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the plugin wants to advertise support for fast zero requests. If this support is not advertised, a client cannot attempt fast zero requests, and has no way to tell if writing zeroes offers any speedups compared to using &quot;.pwrite&quot; (other than compressed network traffic). If support is advertised, then &quot;.zero&quot; will have &quot;NBDKIT_FLAG_FAST_ZERO&quot; set when the client has requested a fast zero, in which case the plugin must fail with &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; up front if the request would not offer any benefits over &quot;.pwrite&quot;. Advertising support for fast zero requests does not require that writing zeroes be fast, only that the result (whether success or failure) is fast, so this should be advertised when feasible.</p>
<p>If there is an error, &quot;.can_fast_zero&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then nbdkit returns true if &quot;.zero&quot; is absent or &quot;.can_zero&quot; returns false (in those cases, nbdkit fails all fast zero requests, as its fallback to &quot;.pwrite&quot; is not inherently faster), otherwise false (since it cannot be determined in advance if the plugin's &quot;.zero&quot; will properly honor the semantics of &quot;NBDKIT_FLAG_FAST_ZERO&quot;).</p> <h3>&quot;.can_extents&quot;</h3>
<pre> int can_extents (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the plugin supports detecting allocated (non-sparse) regions of the disk with the &quot;.extents&quot; callback.</p>
<p>If there is an error, &quot;.can_extents&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then we return true iff a &quot;.extents&quot; callback has been defined.</p> <h3>&quot;.can_fua&quot;</h3>
<pre> int can_fua (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the plugin supports the Forced Unit Access (FUA) flag on write, zero, and trim requests. If this returns &quot;NBDKIT_FUA_NONE&quot;, FUA support is not advertised to the client; if this returns &quot;NBDKIT_FUA_EMULATE&quot;, the &quot;.flush&quot; callback must work (even if &quot;.can_flush&quot; returns false), and FUA support is emulated by calling &quot;.flush&quot; after any write operation; if this returns &quot;NBDKIT_FUA_NATIVE&quot;, then the &quot;.pwrite&quot;, &quot;.zero&quot;, and &quot;.trim&quot; callbacks (if implemented) must handle the flag &quot;NBDKIT_FLAG_FUA&quot;, by not returning until that action has landed in persistent storage.</p>
<p>If there is an error, &quot;.can_fua&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required unless a plugin wants to specifically handle FUA requests. If omitted, nbdkit checks whether &quot;.flush&quot; exists, and behaves as if this function returns &quot;NBDKIT_FUA_NONE&quot; or &quot;NBDKIT_FUA_EMULATE&quot; as appropriate.</p> <h3>&quot;.can_multi_conn&quot;</h3>
<pre> int can_multi_conn (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the plugin is prepared to handle multiple connections from a single client. If the plugin sets this to true then a client may try to open multiple connections to the nbdkit server and spread requests across all connections to maximize parallelism. If the plugin sets it to false (which is the default) then well-behaved clients should only open a single connection, although we cannot control what clients do in practice.</p>
<p>Specifically it means that either the plugin does not cache requests at all. Or if it does cache them then the effects of a &quot;.flush&quot; request or setting &quot;NBDKIT_FLAG_FUA&quot; on a request must be visible across all connections to the plugin before the plugin replies to that request.</p>
<p>Properly working clients should send the same export name for each of these connections.</p>
<p>If you use Linux <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8) option <i>-C num</i> with num &gt; 1 then Linux checks this flag and will refuse to connect if &quot;.can_multi_conn&quot; is false.</p>
<p>If there is an error, &quot;.can_multi_conn&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then we return false.</p> <h3>&quot;.can_cache&quot;</h3>
<pre> int can_cache (void *handle);
</pre>
<p>This is called during the option negotiation phase to find out if the plugin supports a cache or prefetch operation.</p>
<p>This can return:</p>
<dl> 
<dt>&quot;NBDKIT_CACHE_NONE&quot;</dt> 
<dd>Cache support is not advertised to the client.</dd> 
<dt>&quot;NBDKIT_CACHE_EMULATE&quot;</dt> 
<dd>Caching is emulated by the server calling &quot;.pread&quot; and discarding the result.</dd> 
<dt>&quot;NBDKIT_CACHE_NATIVE&quot;</dt> 
<dd>Cache support is advertised to the client. The &quot;.cache&quot; callback will be called if it exists, otherwise all cache requests instantly succeed.</dd>
</dl>
<p>If there is an error, &quot;.can_cache&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p>This callback is not required. If omitted, then we return &quot;NBDKIT_CACHE_NONE&quot; if the &quot;.cache&quot; callback is missing, or &quot;NBDKIT_CACHE_NATIVE&quot; if it is defined.</p> <h3>&quot;.pread&quot;</h3>
<pre> int pread (void *handle, void *buf, uint32_t count, uint64_t offset,
            uint32_t flags);
</pre>
<p>During the data serving phase, nbdkit calls this callback to read data from the backing store. &quot;count&quot; bytes starting at &quot;offset&quot; in the backing store should be read and copied into &quot;buf&quot;. nbdkit takes care of all bounds- and sanity-checking, so the plugin does not need to worry about that.</p>
<p>The parameter &quot;flags&quot; exists in case of future NBD protocol extensions; at this time, it will be 0 on input.</p>
<p>The callback must read the whole &quot;count&quot; bytes if it can. The NBD protocol doesn't allow partial reads (instead, these would be errors). If the whole &quot;count&quot; bytes was read, the callback should return 0 to indicate there was <i>no</i> error.</p>
<p>If there is an error (including a short read which couldn't be recovered from), &quot;.pread&quot; should call <b>nbdkit_error</b>(3) with an error message, and <b>nbdkit_set_error</b>(3) to record an appropriate error (unless &quot;errno&quot; is sufficient), then return -1.</p> <h3>&quot;.pwrite&quot;</h3>
<pre> int pwrite (void *handle, const void *buf, uint32_t count, uint64_t offset,
             uint32_t flags);
</pre>
<p>During the data serving phase, nbdkit calls this callback to write data to the backing store. &quot;count&quot; bytes starting at &quot;offset&quot; in the backing store should be written using the data in &quot;buf&quot;. nbdkit takes care of all bounds- and sanity-checking, so the plugin does not need to worry about that.</p>
<p>This function will not be called if &quot;.can_write&quot; returned false. The parameter &quot;flags&quot; may include &quot;NBDKIT_FLAG_FUA&quot; on input based on the result of &quot;.can_fua&quot;.</p>
<p>The callback must write the whole &quot;count&quot; bytes if it can. The NBD protocol doesn't allow partial writes (instead, these would be errors). If the whole &quot;count&quot; bytes was written successfully, the callback should return 0 to indicate there was <i>no</i> error.</p>
<p>If there is an error (including a short write which couldn't be recovered from), &quot;.pwrite&quot; should call <b>nbdkit_error</b>(3) with an error message, and <b>nbdkit_set_error</b>(3) to record an appropriate error (unless &quot;errno&quot; is sufficient), then return -1.</p> <h3>&quot;.flush&quot;</h3>
<pre> int flush (void *handle, uint32_t flags);
</pre>
<p>During the data serving phase, this callback is used to <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) the backing store, ie. to ensure it has been completely written to a permanent medium. If that is not possible then you can omit this callback.</p>
<p>This function will not be called directly by the client if &quot;.can_flush&quot; returned false; however, it may still be called by nbdkit if &quot;.can_fua&quot; returned &quot;NBDKIT_FUA_EMULATE&quot;. The parameter &quot;flags&quot; exists in case of future NBD protocol extensions; at this time, it will be 0 on input.</p>
<p>If there is an error, &quot;.flush&quot; should call <b>nbdkit_error</b>(3) with an error message, and <b>nbdkit_set_error</b>(3) to record an appropriate error (unless &quot;errno&quot; is sufficient), then return -1.</p> <h3>&quot;.trim&quot;</h3>
<pre> int trim (void *handle, uint32_t count, uint64_t offset, uint32_t flags);
</pre>
<p>During the data serving phase, this callback is used to &quot;punch holes&quot; in the backing store. If that is not possible then you can omit this callback.</p>
<p>This function will not be called if &quot;.can_trim&quot; returned false. The parameter &quot;flags&quot; may include &quot;NBDKIT_FLAG_FUA&quot; on input based on the result of &quot;.can_fua&quot;.</p>
<p>If there is an error, &quot;.trim&quot; should call <b>nbdkit_error</b>(3) with an error message, and <b>nbdkit_set_error</b>(3) to record an appropriate error (unless &quot;errno&quot; is sufficient), then return -1.</p> <h3>&quot;.zero&quot;</h3>
<pre> int zero (void *handle, uint32_t count, uint64_t offset, uint32_t flags);
</pre>
<p>During the data serving phase, this callback is used to write &quot;count&quot; bytes of zeroes at &quot;offset&quot; in the backing store.</p>
<p>This function will not be called if &quot;.can_zero&quot; returned false. On input, the parameter &quot;flags&quot; may include &quot;NBDKIT_FLAG_MAY_TRIM&quot; unconditionally, &quot;NBDKIT_FLAG_FUA&quot; based on the result of &quot;.can_fua&quot;, and &quot;NBDKIT_FLAG_FAST_ZERO&quot; based on the result of &quot;.can_fast_zero&quot;.</p>
<p>If &quot;NBDKIT_FLAG_MAY_TRIM&quot; is requested, the operation can punch a hole instead of writing actual zero bytes, but only if subsequent reads from the hole read as zeroes.</p>
<p>If &quot;NBDKIT_FLAG_FAST_ZERO&quot; is requested, the plugin must decide up front if the implementation is likely to be faster than a corresponding &quot;.pwrite&quot;; if not, then it must immediately fail with &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; (whether by <b>nbdkit_set_error</b>(3) or &quot;errno&quot;) and preferably without modifying the exported image. It is acceptable to always fail a fast zero request (as a fast failure is better than attempting the write only to find out after the fact that it was not fast after all). Note that on Linux, support for ioctl(BLKZEROOUT) is insufficient for determining whether a zero request to a block device will be fast (because the kernel will perform a slow fallback when needed).</p>
<p>The callback must write the whole &quot;count&quot; bytes if it can. The NBD protocol doesn't allow partial writes (instead, these would be errors). If the whole &quot;count&quot; bytes was written successfully, the callback should return 0 to indicate there was <i>no</i> error.</p>
<p>If there is an error, &quot;.zero&quot; should call <b>nbdkit_error</b>(3) with an error message, and <b>nbdkit_set_error</b>(3) to record an appropriate error (unless &quot;errno&quot; is sufficient), then return -1.</p>
<p>If this callback is omitted, or if it fails with &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; (whether by <b>nbdkit_set_error</b>(3) or &quot;errno&quot;), then &quot;.pwrite&quot; will be used as an automatic fallback except when the client requested a fast zero.</p> <h3>&quot;.extents&quot;</h3>
<pre> int extents (void *handle, uint32_t count, uint64_t offset,
              uint32_t flags, struct nbdkit_extents *extents);
</pre>
<p>During the data serving phase, this callback is used to detect allocated, sparse and zeroed regions of the disk.</p>
<p>This function will not be called if &quot;.can_extents&quot; returned false. nbdkit's default behaviour in this case is to treat the whole virtual disk as if it was allocated. Also, this function will not be called by a client that does not request structured replies (the <i>--no-sr</i> option of nbdkit can be used to test behavior when &quot;.extents&quot; is unavailable to the client).</p>
<p>The callback should detect and return the list of extents overlapping the range &quot;[offset...offset+count-1]&quot;. The &quot;extents&quot; parameter points to an opaque object which the callback should fill in by calling &quot;nbdkit_add_extent&quot;. See &quot;Extents list&quot; below.</p>
<p>If there is an error, &quot;.extents&quot; should call <b>nbdkit_error</b>(3) with an error message, and <b>nbdkit_set_error</b>(3) to record an appropriate error (unless &quot;errno&quot; is sufficient), then return -1.</p>
<p><i>Extents list</i></p>
<p>The plugin &quot;extents&quot; callback is passed an opaque pointer &quot;struct nbdkit_extents *extents&quot;. This structure represents a list of filesystem extents describing which areas of the disk are allocated, which are sparse (“holes”), and, if supported, which are zeroes.</p>
<p>The &quot;extents&quot; callback should scan the disk starting at &quot;offset&quot; and call &quot;nbdkit_add_extent&quot; for each extent found.</p>
<p>Extents overlapping the range &quot;[offset...offset+count-1]&quot; should be returned if possible. However nbdkit ignores extents &lt; offset so the plugin may, if it is easier to implement, return all extent information for the whole disk. The plugin may return extents beyond the end of the range. It may also return extent information for less than the whole range, but it must return at least one extent overlapping &quot;offset&quot;.</p>
<p>The extents <b>must</b> be added in ascending order, and <b>must</b> be contiguous.</p>
<p>The &quot;flags&quot; parameter of the &quot;.extents&quot; callback may contain the flag &quot;NBDKIT_FLAG_REQ_ONE&quot;. This means that the client is only requesting information about the extent overlapping &quot;offset&quot;. The plugin may ignore this flag, or as an optimization it may return just a single extent for &quot;offset&quot;.</p>

<pre> int nbdkit_add_extent (struct nbdkit_extents *extents,
                        uint64_t offset, uint64_t length, uint32_t type);
</pre>
<p>Add an extent covering &quot;[offset...offset+length-1]&quot; of one of the following four types:</p>
<dl> 
<dt>&quot;type = 0&quot;</dt> 
<dd>A normal, allocated data extent.</dd> 
<dt>&quot;type = NBDKIT_EXTENT_HOLE|NBDKIT_EXTENT_ZERO&quot;</dt> 
<dd>An unallocated extent, a.k.a. a “hole”, which reads back as zeroes. This is the normal type of hole applicable to most disks.</dd> 
<dt>&quot;type = NBDKIT_EXTENT_ZERO&quot;</dt> 
<dd>An allocated extent which is known to contain only zeroes.</dd> 
<dt>&quot;type = NBDKIT_EXTENT_HOLE&quot;</dt> 
<dd>An unallocated extent (hole) which does not read back as zeroes. Note this should only be used in specialized circumstances such as when writing a plugin for (or to emulate) certain SCSI drives which do not guarantee that trimmed blocks read back as zeroes.</dd>
</dl>
<p>&quot;nbdkit_add_extent&quot; returns 0 on success or -1 on failure. On failure <b>nbdkit_error</b>(3) and/or <b>nbdkit_set_error</b>(3) has already been called. &quot;errno&quot; will be set to a suitable value.</p> <h3>&quot;.cache&quot;</h3>
<pre> int cache (void *handle, uint32_t count, uint64_t offset, uint32_t flags);
</pre>
<p>During the data serving phase, this callback is used to give the plugin a hint that the client intends to make further accesses to the given region of the export.</p>
<p>The nature of caching/prefetching is not specified further by the NBD specification. For example, a server may place limits on how much may be cached at once, and there is no way to control if writes to a cached area have write-through or write-back semantics. In fact, the cache command can always fail and still be compliant, and success might not guarantee a performance gain.</p>
<p>If this callback is omitted, then the results of &quot;.can_cache&quot; determine whether nbdkit will reject cache requests, treat them as instant success, or emulate caching by calling &quot;.pread&quot; over the same region and ignoring the results.</p>
<p>This function will not be called if &quot;.can_cache&quot; did not return &quot;NBDKIT_CACHE_NATIVE&quot;.</p>
<p>The &quot;flags&quot; parameter exists in case of future NBD protocol extensions; at this time, it will be 0 on input. A plugin must fail this function if &quot;flags&quot; includes an unrecognized flag, as that may indicate a requirement that the plugin must comply with to provide a specific caching semantic.</p>
<p>If there is an error, &quot;.cache&quot; should call <b>nbdkit_error</b>(3) with an error message, and <b>nbdkit_set_error</b>(3) to record an appropriate error (unless &quot;errno&quot; is sufficient), then return -1.</p> <h3>&quot;.errno_is_preserved&quot;</h3>
<p>This field defaults to 0; if non-zero, nbdkit can reliably use the value of &quot;errno&quot; when a callback reports failure, rather than the plugin having to call <b>nbdkit_set_error</b>(3).</p> <h2>UMASK</h2>
<p>All plugins will see a <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2) of 0022.</p> <h2>PARSING COMMAND LINE PARAMETERS</h2>
<p>nbdkit provides several functions to help plugins and filters to parse command line parameters. These are documented in separate man pages:</p>
<dl> 
<dt>Parse disk sizes (eg. &quot;size=100M&quot;)</dt> 
<dd><b>nbdkit_parse_size</b>(3)</dd> 
<dt>Parse numbers</dt> 
<dd><b>nbdkit_parse_int</b>(3) <b>nbdkit_parse_unsigned</b>(3) <b>nbdkit_parse_int8_t</b>(3) <b>nbdkit_parse_uint8_t</b>(3) <b>nbdkit_parse_int16_t</b>(3) <b>nbdkit_parse_uint16_t</b>(3) <b>nbdkit_parse_int32_t</b>(3) <b>nbdkit_parse_uint32_t</b>(3) <b>nbdkit_parse_int64_t</b>(3) <b>nbdkit_parse_uint64_t</b>(3)</dd> 
<dt>Parse booleans (eg. &quot;setting=true&quot;)</dt> 
<dd><b>nbdkit_parse_bool</b>(3)</dd> 
<dt>Parse probabilities (eg. &quot;rate=50%&quot;)</dt> 
<dd><b>nbdkit_parse_probability</b>(3)</dd> 
<dt>Parse delays and sleeps (eg. &quot;delay=33ms&quot;)</dt> 
<dd><b>nbdkit_parse_delay</b>(3)</dd> 
<dt>Reading passwords and other secrets</dt> 
<dd><b>nbdkit_read_password</b>(3)</dd> 
<dt>Safely interacting with stdin and stdout</dt> 
<dd><b>nbdkit_stdio_safe</b>(3)</dd> 
<dt>Filenames and paths</dt> 
<dd><b>nbdkit_absolute_path</b>(3) <b>nbdkit_realpath</b>(3)</dd>
</dl> <h2>SLEEPING</h2>
<p>A plugin or filter that needs to sleep may call <b>sleep</b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2) and similar. However that can cause nbdkit to delay excessively when shutting down (since it must wait for any plugin or filter which is sleeping). To avoid this plugins and filters should call <b>nbdkit_nanosleep</b>(3) instead.</p> <h2>EXPORT NAME AND TLS</h2>
<p>If the client negotiated an NBD export name with nbdkit then plugins may read this from any connected callback. Nbdkit's normal behaviour is to accept any export name passed by the client, log it in debug output, but otherwise ignore it. By calling <b>nbdkit_export_name</b>(3) plugins may choose to filter by export name or serve different content.</p>
<p><b>nbdkit_is_tls</b>(3) can be used to find the status of TLS negotiation on the current connection.</p> <h2>STRING LIFETIME</h2>
<p>Some callbacks are specified to return &quot;const char *&quot;, even when a plugin may not have a suitable compile-time constant to return. Returning dynamically-allocated memory for such a callback would induce a memory leak or otherwise complicate the plugin to perform additional bookkeeping. For these cases, nbdkit provides several convenience functions for creating a copy of a string for better lifetime management:</p>
<p><b>nbdkit_strdup_intern</b>(3), <b>nbdkit_strndup_intern</b>(3), <b>nbdkit_printf_intern</b>(3), <b>nbdkit_vprintf_intern</b>(3).</p> <h2>PEER NAME</h2>
<p>In any connected callback you can get the source address of the client using <b>nbdkit_peer_name</b>(3). If the client is connected over a Unix domain socket, you may also be able to get the client process ID, user ID, group ID and security context using: <b>nbdkit_peer_pid</b>(3), <b>nbdkit_peer_uid</b>(3), <b>nbdkit_peer_gid</b>(3) and <b>nbdkit_peer_security_context</b>(3). If the client is connected using TLS and presented a client certificate then the Distinguished Name (DN) may be read using <b>nbdkit_peer_tls_dn</b>(3) and the issuer's DN by <b>nbdkit_peer_tls_issuer_dn</b>(3).</p> <h2>SHUTDOWN</h2>
<p>When nbdkit receives certain signals it will shut down (see &quot;SIGNALS&quot; in <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1)). The server will wait for any currently running plugin callbacks to finish, call &quot;.close&quot; on those connections, then call the &quot;.cleanup&quot; and &quot;.unload&quot; callbacks before unloading the plugin.</p>
<p>Note that it's not guaranteed this can always happen (eg. the server might be killed by &quot;SIGKILL&quot; or segfault).</p>
<p>See <b>nbdkit_shutdown</b>(3) and <b>nbdkit_disconnect</b>(3) for how to request server shutdown or client disconnection from within plugins.</p> <h2>VERSION</h2> <h3>Compile-time version of nbdkit</h3>
<p>The macros &quot;NBDKIT_VERSION_MAJOR&quot;, &quot;NBDKIT_VERSION_MINOR&quot; and &quot;NBDKIT_VERSION_MICRO&quot; expand to integers containing the version of the nbdkit headers that you are compiling against.</p>
<p>&quot;NBDKIT_VERSION_MAJOR&quot; is always 1. &quot;NBDKIT_VERSION_MINOR&quot; is even for stable releases of nbdkit and odd for development releases.</p>
<p>The macro &quot;NBDKIT_VERSION_STRING&quot; expands to the same version as a string.</p> <h3>Run-time version of nbdkit</h3>
<p>When the plugin is loaded into nbdkit, it may not be the same version that it was compiled against. nbdkit guarantees backwards compatibility of the API and ABI, so provided that nbdkit is the same version or newer, the plugin will still work. There is no way to get the version of nbdkit from the plugin.</p> <h3>Version of the plugin</h3>
<p>The plugin itself can use any versioning scheme you want, and put any string into the &quot;.version&quot; field of the plugin struct (or leave the field NULL).</p> <h3>API version</h3>
<p>See &quot;WRITING AN NBDKIT PLUGIN&quot; above.</p> <h2>DEBUGGING</h2>
<p>Run the server with <i>-f</i> and <i>-v</i> options so it doesn't fork and you can see debugging information:</p>

<pre> nbdkit -fv ./myplugin.so [key=value [key=value [...]]]
</pre>
<p>To print debugging information from within the plugin, call <b>nbdkit_debug</b>(3). Note that <b>nbdkit_debug</b>(3) only prints things when the server is in verbose mode (<i>-v</i> option).</p> <h3>Debug Flags</h3>
<p>The <i>-v</i> option switches general debugging on or off, and this debugging should be used for messages which are useful for all users of your plugin.</p>
<p>In cases where you want to enable specific extra debugging to troubleshoot bugs in plugins or filters — mainly for use by the plugin/filter developers themselves — you can define Debug Flags. These are global ints called &quot;myplugin_debug_*&quot;:</p>

<pre> int myplugin_debug_foo;
 int myplugin_debug_bar;
 ...
 if (myplugin_debug_foo) {
   nbdkit_debug (&quot;lots of extra debugging about foo: ...&quot;);
 }
</pre>
<p>Debug Flags can be controlled on the command line using the <i>-D</i> (or <i>--debug</i>) option:</p>

<pre> nbdkit -f -v -D myplugin.foo=1 -D myplugin.bar=2 myplugin [...]
</pre>
<p>Note &quot;myplugin&quot; is the name passed to &quot;.name&quot; in the &quot;struct nbdkit_plugin&quot;. You don't have to declare debug flags, they are found automatically using <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3).</p>
<p>You should only use this feature for debug settings. For general settings use ordinary plugin parameters. Debug Flags can only be C ints. They are not supported by non-C language plugins.</p>
<p>For convenience '.' characters are replaced with '_' characters in the variable name, so both of these parameters:</p>

<pre> -D myplugin.foo_bar=1
 -D myplugin.foo.bar=1
</pre>
<p>correspond to the plugin variable &quot;myplugin_debug_foo_bar&quot;.</p> <h2>COMPILING THE PLUGIN</h2>
<p>Plugins should be compiled as shared libraries. There are various ways to achieve this, but most Linux compilers support a <i>-shared</i> option to create the shared library directly, for example:</p>

<pre> gcc -fPIC -shared myplugin.c -o myplugin.so
</pre>
<p>Note that the shared library will have undefined symbols for functions that you call like <b>nbdkit_parse_int</b>(3) or <b>nbdkit_error</b>(3). These will be resolved by the server binary when nbdkit dlopens the plugin.</p> <h3>PKG-CONFIG/PKGCONF</h3>
<p>nbdkit provides a pkg-config/pkgconf file called &quot;nbdkit.pc&quot; which should be installed on the correct path when the nbdkit plugin development environment is installed. You can use this in autoconf <i>configure.ac</i> scripts to test for the development environment:</p>

<pre> PKG_CHECK_MODULES([NBDKIT], [nbdkit &gt;= 1.2.3])
</pre>
<p>The above will fail unless nbdkit ≥ 1.2.3 and the header file is installed, and will set &quot;NBDKIT_CFLAGS&quot; and &quot;NBDKIT_LIBS&quot; appropriately for compiling plugins.</p>
<p>You can also run pkg-config/pkgconf directly, for example:</p>

<pre> if ! pkg-config nbdkit --exists; then
   echo &quot;you must install the nbdkit plugin development environment&quot;
   exit 1
 fi
</pre>
<p>You can also substitute the plugindir variable by doing:</p>

<pre> PKG_CHECK_VAR([NBDKIT_PLUGINDIR], [nbdkit], [plugindir])
</pre>
<p>which defines &quot;$(NBDKIT_PLUGINDIR)&quot; in automake-generated Makefiles.</p>
<p>If nbdkit development headers are installed in a non-standard location then you may need to compile plugins using:</p>

<pre> gcc -fPIC -shared myplugin.c -o myplugin.so \
   `pkg-config nbdkit --cflags --libs`
</pre> <h2>INSTALLING THE PLUGIN</h2>
<p>The plugin is a &quot;*.so&quot; file and possibly a manual page. You can of course install the plugin &quot;*.so&quot; file wherever you want, and users will be able to use it by running:</p>

<pre> nbdkit /path/to/plugin.so [args]
</pre>
<p>However <b>if</b> the shared library has a name of the form &quot;nbdkit-<i>name</i>-plugin.so&quot; <b>and if</b> the library is installed in the $plugindir directory, then users can be run it by only typing:</p>

<pre> nbdkit name [args]
</pre>
<p>The location of the $plugindir directory is set when nbdkit is compiled and can be found by doing:</p>

<pre> nbdkit --dump-config
</pre>
<p>If using the pkg-config/pkgconf system then you can also find the plugin directory at compile time by doing:</p>

<pre> pkg-config nbdkit --variable=plugindir
</pre> <h2>WRITING PLUGINS IN C++</h2>
<p>Plugins in C++ work almost exactly like those in C, but the way you define the &quot;nbdkit_plugin&quot; struct is slightly different:</p>

<pre> namespace {
   nbdkit_plugin create_plugin() {
     nbdkit_plugin plugin = nbdkit_plugin ();
     plugin.name     = &quot;myplugin&quot;;
     plugin.open     = myplugin_open;
     plugin.get_size = myplugin_get_size;
     plugin.pread    = myplugin_pread;
     plugin.pwrite   = myplugin_pwrite;
     return plugin;
   }
 }
 static struct nbdkit_plugin plugin = create_plugin ();
 NBDKIT_REGISTER_PLUGIN(plugin)
</pre> <h2>WRITING PLUGINS IN OTHER PROGRAMMING LANGUAGES</h2>
<p>You can also write nbdkit plugins in Go, Lua, OCaml, Perl, Python, Rust, shell script or Tcl. Other programming languages may be offered in future.</p>
<p>Ruby plugin support was removed in nbdkit 1.40.</p>
<p>For more information see: <b><a href="/docs/linux/man/3-nbdkit-cc-plugin/">nbdkit-cc-plugin</a></b>(3), <b>nbdkit-golang-plugin</b>(3), <b>nbdkit-lua-plugin</b>(3), <b>nbdkit-ocaml-plugin</b>(3), <b>nbdkit-perl-plugin</b>(3), <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3), <b>nbdkit-rust-plugin</b>(3), <b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3), <b>nbdkit-tcl-plugin</b>(3) .</p>
<p>Plugins written in scripting languages may also be installed in $plugindir. These must be called &quot;nbdkit-<i>name</i>-plugin&quot; without any extension. They must be executable, and they must use the shebang header (see &quot;Shebang scripts&quot; in <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1)). For example a plugin written in Perl called &quot;foo.pl&quot; might be installed like this:</p>

<pre> $ head -1 foo.pl
 #!/usr/sbin/nbdkit perl
</pre>

<pre> $ sudo install -m 0755 foo.pl $plugindir/nbdkit-foo-plugin
</pre>
<p>and then users will be able to run it like this:</p>

<pre> $ nbdkit foo [args ...]
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-nozero-filter/">nbdkit-nozero-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-tls-fallback-filter/">nbdkit-tls-fallback-filter</a></b>(1), <b>nbdkit-filter</b>(3).</p>
<p>Utility functions provided by nbdkit for plugins and filters to use:</p>
<p><b>nbdkit_absolute_path</b>(3), <b>nbdkit_debug</b>(3), <b>nbdkit_debug_hexdiff</b>(3), <b>nbdkit_debug_hexdump</b>(3), <b>nbdkit_disconnect</b>(3), <b>nbdkit_error</b>(3), <b>nbdkit_export_name</b>(3), <b>nbdkit_is_tls</b>(3), <b>nbdkit_name</b>(3), <b>nbdkit_nanosleep</b>(3), <b>nbdkit_parse_bool</b>(3), <b>nbdkit_parse_delay</b>(3), <b>nbdkit_parse_int</b>(3), <b>nbdkit_parse_int16_t</b>(3), <b>nbdkit_parse_int32_t</b>(3), <b>nbdkit_parse_int64_t</b>(3), <b>nbdkit_parse_int8_t</b>(3), <b>nbdkit_parse_probability</b>(3), <b>nbdkit_parse_size</b>(3), <b>nbdkit_parse_uint16_t</b>(3), <b>nbdkit_parse_uint32_t</b>(3), <b>nbdkit_parse_uint64_t</b>(3), <b>nbdkit_parse_uint8_t</b>(3), <b>nbdkit_parse_unsigned</b>(3), <b>nbdkit_peer_gid</b>(3), <b>nbdkit_peer_name</b>(3), <b>nbdkit_peer_pid</b>(3), <b>nbdkit_peer_security_context</b>(3), <b>nbdkit_peer_tls_dn</b>(3). <b>nbdkit_peer_tls_issuer_dn</b>(3). <b>nbdkit_peer_uid</b>(3), <b>nbdkit_printf_intern</b>(3), <b>nbdkit_read_password</b>(3), <b>nbdkit_realpath</b>(3), <b>nbdkit_set_error</b>(3), <b>nbdkit_shutdown</b>(3), <b>nbdkit_stdio_safe</b>(3), <b>nbdkit_strdup_intern</b>(3), <b>nbdkit_strndup_intern</b>(3), <b>nbdkit_timestamp</b>(3), <b>nbdkit_vdebug</b>(3), <b>nbdkit_verror</b>(3), <b>nbdkit_vprintf_intern</b>(3).</p>
<p>Standard plugins provided by nbdkit:</p>
<p><b><a href="/docs/linux/man/1-nbdkit-blkio-plugin/">nbdkit-blkio-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-cdi-plugin/">nbdkit-cdi-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-curl-plugin/">nbdkit-curl-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-data-plugin/">nbdkit-data-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-eval-plugin/">nbdkit-eval-plugin</a></b>(1), <b>nbdkit-example1-plugin</b>(1), <b>nbdkit-example2-plugin</b>(1), <b>nbdkit-example3-plugin</b>(1), <b>nbdkit-example4-plugin</b>(1), <b><a href="/docs/linux/man/1-nbdkit-file-plugin/">nbdkit-file-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-floppy-plugin/">nbdkit-floppy-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-full-plugin/">nbdkit-full-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-gcs-plugin/">nbdkit-gcs-plugin</a></b>(1), <b>nbdkit-guestfs-plugin</b>(1), <b><a href="/docs/linux/man/1-nbdkit-info-plugin/">nbdkit-info-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-iso-plugin/">nbdkit-iso-plugin</a></b>(1), <b>nbdkit-libvirt-plugin</b>(1), <b><a href="/docs/linux/man/1-nbdkit-linuxdisk-plugin/">nbdkit-linuxdisk-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-memory-plugin/">nbdkit-memory-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-nbd-plugin/">nbdkit-nbd-plugin</a></b>(1), <b>nbdkit-nfs-plugin</b>(1), <b><a href="/docs/linux/man/1-nbdkit-null-plugin/">nbdkit-null-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-ondemand-plugin/">nbdkit-ondemand-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-ones-plugin/">nbdkit-ones-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-partitioning-plugin/">nbdkit-partitioning-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-pattern-plugin/">nbdkit-pattern-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-random-plugin/">nbdkit-random-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-s3-plugin/">nbdkit-S3-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-sparse-random-plugin/">nbdkit-sparse-random-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-split-plugin/">nbdkit-split-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-ssh-plugin/">nbdkit-ssh-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-tmpdisk-plugin/">nbdkit-tmpdisk-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-torrent-plugin/">nbdkit-torrent-plugin</a></b>(1), <b>nbdkit-vddk-plugin</b>(1), <b><a href="/docs/linux/man/1-nbdkit-vram-plugin/">nbdkit-vram-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-zero-plugin/">nbdkit-zero-plugin</a></b>(1) ; <b><a href="/docs/linux/man/3-nbdkit-cc-plugin/">nbdkit-cc-plugin</a></b>(3), <b>nbdkit-golang-plugin</b>(3), <b>nbdkit-lua-plugin</b>(3), <b>nbdkit-ocaml-plugin</b>(3), <b>nbdkit-perl-plugin</b>(3), <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3), <b>nbdkit-rust-plugin</b>(3), <b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3), <b>nbdkit-tcl-plugin</b>(3) .</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p>
<p>Pino Toscano</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
