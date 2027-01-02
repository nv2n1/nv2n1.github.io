---
title: "nbdkit-filter(3)"
name: "nbdkit-filter"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit-filter/"
description: "nbdkit-filter – how to write nbdkit filters"
---

<p>nbdkit-filter – how to write nbdkit filters</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-filter.h&gt;
 static int
 myfilter_config (nbdkit_next_config *next, void *nxdata,
                  const char *key, const char *value)
 {
   if (strcmp (key, "myparameter") == 0) {
     // ...
     return 0;
   }
   else {
     // pass through to next filter or plugin
     return next (nxdata, key, value);
   }
 }
 static struct nbdkit_filter filter = {
   .name              = "filter",
   .config            = myfilter_config,
   /* etc */
 };
 NBDKIT_REGISTER_FILTER(filter)</code></pre><p>When this has been compiled to a shared library, do:</p><pre><code> nbdkit [--args ...] --filter=./myfilter.so plugin [key=value ...]</code></pre><p>When debugging, use the -fv options:</p><pre><code> nbdkit -fv --filter=./myfilter.so plugin [key=value ...]</code></pre><h2>DESCRIPTION</h2>
<p>One or more nbdkit filters can be placed in front of an nbdkit plugin to modify the behaviour of the plugin. This manual page describes how to create an nbdkit filter.</p>
<p>Filters can be used for example to limit requests to an offset/limit, add copy-on-write support, or inject delays or errors (for testing).</p>
<p>Different filters can be stacked:</p>

<pre>     NBD     ┌─────────┐    ┌─────────┐          ┌────────┐
  client ───▶│ filter1 │───▶│ filter2 │── ─ ─ ──▶│ plugin │
 request     └─────────┘    └─────────┘          └────────┘
</pre>
<p>Each filter intercepts plugin functions (see <b>nbdkit-plugin</b>(3)) and can call the next filter or plugin in the chain, modifying parameters, calling before the filter function, in the middle or after. Filters may even short-cut the chain. As an example, to process its own parameters the filter can intercept the &quot;.config&quot; method:</p>

<pre> static int
 myfilter_config (nbdkit_next_config *next, void *nxdata,
                  const char *key, const char *value)
 {
   if (strcmp (key, &quot;myparameter&quot;) == 0) {
     // ...
     // here you would handle this key, value
     // ...
     return 0;
   }
   else {
     // pass through to next filter or plugin
     return next (nxdata, key, value);
   }
 }
 static struct nbdkit_filter filter = {
   // ...
   .config            = myfilter_config,
   // ...
 };
</pre>
<p>The call to &quot;next (nxdata, ...)&quot; calls the &quot;.config&quot; method of the next filter or plugin in the chain. In the example above any instances of &quot;myparameter=...&quot; on the command line would not be seen by the plugin.</p>
<p>To see example filters: https://gitlab.com/nbdkit/nbdkit/tree/master/filters</p>
<p>Filters must be written in C.</p>
<p>Unlike plugins, where we provide a stable ABI guarantee that permits operation across version differences, filters can only be run with the same version of nbdkit that they were compiled with. The reason for this is two-fold: the filter API includes access to struct nbdkit_next_ops that is likely to change if new callbacks are added (old nbdkit cannot safely run new filters that access new methods); and if we added new methods then an old filter would not see them and so they would be passed unmodified through the filter, and in some cases that leads to data corruption (new nbdkit cannot safely run old filters unaware of new methods). Therefore, unlike plugins, you should not expect to distribute filters separately from nbdkit.</p> <h2>&quot;#include &lt;nbdkit-filter.h&gt;&quot;</h2>
<p>All filters should start by including this header file.</p> <h2>&quot;struct nbdkit_filter&quot;</h2>
<p>All filters must define and register one &quot;struct nbdkit_filter&quot;, which contains the name of the filter and pointers to plugin methods that the filter wants to intercept.</p>

<pre> static struct nbdkit_filter filter = {
   .name              = &quot;filter&quot;,
   .longname          = &quot;My Filter&quot;,
   .description       = &quot;This is my great filter for nbdkit&quot;,
   .config            = myfilter_config,
   /* etc */
 };
 NBDKIT_REGISTER_FILTER(filter)
</pre>
<p>The &quot;.name&quot; field is the name of the filter. This is the only field which is required.</p> <h2>NEXT PLUGIN</h2>
<p><i>nbdkit-filter.h</i> defines some function types (&quot;nbdkit_next_config&quot;, &quot;nbdkit_next_config_complete&quot;, &quot;nbdkit_next_preconnect&quot;, &quot;nbdkit_next_list_exports&quot;, &quot;nbdkit_next_default_export&quot;, &quot;nbdkit_next_open&quot;) and a structure called &quot;struct nbdkit_next_ops&quot;. These abstract the next plugin or filter in the chain. There is also an opaque pointer &quot;backend&quot;, &quot;context&quot; or &quot;nxdata&quot; which must be passed along when calling these functions. The value of &quot;backend&quot; is stable between &quot;.after_fork&quot;, &quot;.preconnect&quot;, &quot;.list_exports&quot;, and &quot;.default_export&quot;, and can also be obtained by using &quot;nbdkit_context_get_backend&quot; on the &quot;context&quot; parameter to &quot;.open&quot;.</p>
<p>Meanwhile, if the filter does not use &quot;nbdkit_context_set_next&quot;, the value of &quot;next&quot; passed to &quot;.prepare&quot; has a stable lifetime that lasts to the corresponding &quot;.finalize&quot;, with all intermediate functions (such as &quot;.pread&quot;) receiving the same value for convenience. Functions where &quot;nxdata&quot; is not reused are &quot;.config&quot;, &quot;.config_complete&quot;, and &quot;.get_ready&quot;, which are all called during initialization outside any connections. The value of &quot;backend&quot; passed to &quot;.after_fork&quot; also occurs without connections, but is shared with &quot;.preconnect&quot;, &quot;.list_exports&quot;, and &quot;.default_export&quot;, and can also be obtained from the &quot;context&quot; passed to &quot;.open&quot;, and has a lifetime that lasts to &quot;.cleanup&quot; for use by &quot;nbdkit_next_context_open&quot;. In turn, the value of &quot;context&quot; passed to &quot;.open&quot; has a lifetime that lasts until the matching &quot;.close&quot; for use by &quot;nbdkit_context_get_backend&quot; and &quot;nbdkit_context_set_next&quot;.</p> <h3>Next config, open and close</h3>
<p>The filter’s &quot;.config&quot;, &quot;.config_complete&quot;, &quot;.get_ready&quot;, &quot;.after_fork&quot;, &quot;.preconnect&quot;, &quot;.list_exports&quot;, &quot;.default_export&quot; and &quot;.open&quot; methods may only call the next &quot;.config&quot;, &quot;.config_complete&quot;, &quot;.get_ready&quot;, &quot;.after_fork&quot;, &quot;.preconnect&quot;, &quot;.list_exports&quot;, &quot;.default_export&quot; and &quot;.open&quot; method in the chain (optionally for &quot;.config&quot; and &quot;.open&quot;).</p>
<p>The filter’s &quot;.close&quot; method is called when an old connection closed, and this has no &quot;next&quot; parameter because it cannot be short-circuited.</p> <h3>&quot;nbdkit_next&quot;</h3>
<p>The filter generally needs to call into the underlying plugin, which is done via a pointer to &quot;struct nbdkit_next_ops&quot;, also available as the typedef &quot;nbdkit_next&quot;. The most common behavior is to create a next context per connection by calling the &quot;next_open&quot; parameter during &quot;.open&quot;, at which point the next context will be automatically provided to the filter’s other methods like &quot;.prepare&quot;, &quot;.get_size&quot;, &quot;.pread&quot; etc. The &quot;nbdkit_next&quot; struct contains a comparable set of accessors to plugin methods that can be called during a connection. When using automatic registration, the &quot;next&quot; parameter is stable between &quot;.prepare&quot; and &quot;.finalize&quot;, and nbdkit automatically prepares, finalizes, and closes the next context at the right point in the filter connection lifecycle.</p>
<p>Alternatively, the filter can manage plugin contexts manually, whether to multiplex multiple client connections through a single context into the plugin, or to open multiple plugin contexts to perform retries or otherwise service a single client connection more efficiently. In this mode of operation, the filter uses &quot;nbdkit_next_context_open&quot; to open a plugin context using the &quot;backend&quot; parameter passed to &quot;.after_fork&quot;, &quot;.preconnect&quot;, &quot;.list_exports&quot;, &quot;.default_export&quot;, or obtained from using &quot;nbdkit_context_get_backend&quot; on the &quot;context&quot; parameter to &quot;.open&quot;. The resulting next context has a lifecycle under manual control, where the filter must use &quot;next-&gt;prepare (next)&quot; before using any other function pointers within the next context, and must reclaim the memory using &quot;next-&gt;finalize (next)&quot; and &quot;nbdkit_next_context_close&quot; when done. A filter using manual lifecycle management may use &quot;nbdkit_context_set_next&quot; to associate the next context into the current connection, which lets nbdkit then pass that context as the &quot;next&quot; parameter to future connection-related functions like &quot;.pread&quot; and take over lifecycle responsibility.</p>
<p><i>&quot;nbdkit_context_get_backend&quot;</i><i></i></p>
<p><i>&quot;nbdkit_next_context_open&quot;</i><i></i></p>
<p><i>&quot;nbdkit_next_context_close&quot;</i><i></i></p>
<p><i>&quot;nbdkit_context_set_next&quot;</i><i></i></p>

<pre> nbdkit_backend *nbdkit_context_get_backend (nbdkit_context *context);
</pre>
<p>Obtains the backend pointer from the &quot;context&quot; parameter to &quot;.open&quot;, matching the backend pointer available to &quot;.after_fork&quot;, &quot;.preconnect&quot;, &quot;.list_exports&quot;, and &quot;.default_export&quot;. This backend pointer has a stable lifetime from the time of &quot;.after_fork&quot; until &quot;.cleanup&quot;.</p>

<pre> nbdkit_next *nbdkit_next_context_open (nbdkit_backend *backend,
                                        int readonly, const char *exportname,
                                        int shared);
</pre>
<p>This function attempts to open a new context into the plugin in relation to the filter's current &quot;backend&quot;. The &quot;readonly&quot; and &quot;exportname&quot; parameters behave the same as documented in &quot;.open&quot;. The resulting context will be under the filter's manual lifecycle control unless the filter associates it into the connection with &quot;nbdkit_context_set_next&quot;. The filter should be careful to not violate any threading model restrictions of the plugin if it opens more than one context.</p>
<p>If &quot;shared&quot; is false, this function must be called while servicing an existing client connection, and the new context will share the same connection details (export name, tls status, and shorter interned string lifetimes) as the current connection, and thus should not be used after the client connection ends. Conversely, if &quot;shared&quot; is true, this function may be called outside of a current client connection (such as during &quot;.after_fork&quot;), and the resulting context may be freely shared among multiple client connections. In shared mode, it will not be possible for the plugin to differentiate content based on the client export name, the result of the plugin calling <b>nbdkit_is_tls</b>(3) will depend solely whether <i>--tls=require</i> was on the command line, the lifetime of interned strings (via <b>nbdkit_strdup_intern</b>(3) and friends) lasts for the life of the filter, and the filter must take care to not expose potentially-secure information from the backend to an insecure client.</p>

<pre> void nbdkit_next_context_close (nbdkit_next *next);
</pre>
<p>This function closes a context into the plugin. If the context has previously been prepared, it should first be finalized before using this function. This function does not need to be called for a plugin context that has been associated with the filter connection via &quot;nbdkit_context_set_next&quot; prior to the &quot;.close&quot; callback.</p>

<pre> nbdkit_next *nbdkit_context_set_next (nbdkit_context *context,
                                       nbdkit_next *next);
</pre>
<p>This function associates a plugin context with the filter's current connection context, given by the &quot;context&quot; parameter to &quot;.open&quot;. Once associated, this plugin context will be given as the &quot;next&quot; parameter to all other connection-specific callbacks. If associated during &quot;.open&quot;, nbdkit will take care of preparing the context prior to &quot;.prepare&quot;; if still associated before &quot;.finalize&quot;, nbdkit will take care of finalizing the context, and also for closing it. A filter may also pass &quot;NULL&quot; for &quot;next&quot;, to remove any association; if no plugin context is associated with the connection, then filter callbacks such as &quot;.pread&quot; will receive &quot;NULL&quot; for their &quot;next&quot; parameter.</p>
<p>This function returns the previous context that had been associated with the connection prior to switching the association to &quot;next&quot;; this result will be &quot;NULL&quot; if there was no previous association. The filter assumes manual responsibility for any remaining lifecycle functions that must be called on the returned context.</p> <h3>Using &quot;nbdkit_next&quot;</h3>
<p>Regardless of whether the plugin context is managed automatically or manually, it is possible for a filter to issue (for example) extra &quot;next-&gt;pread&quot; calls in response to a single &quot;.pwrite&quot; call.</p>
<p>The &quot;next&quot; parameter serves two purposes: it serves as the struct to access the pointers to all the plugin connection functions, and it serves as the opaque data that must be passed as the first parameter to those functions. For example, calling the plugin's can_flush functionality would be done via</p>

<pre> next-&gt;can_flush (next)
</pre>
<p>Note that the semantics of the functions in &quot;struct nbdkit_next_ops&quot; are slightly different from what a plugin implements: for example, when a plugin's &quot;.pread&quot; returns -1 on error, the error value to advertise to the client is implicit (via the plugin calling <b>nbdkit_set_error</b>(3) or setting &quot;errno&quot;), whereas &quot;next-&gt;pread&quot; exposes this via an explicit parameter, allowing a filter to learn or modify this error if desired.</p>
<p>Use of &quot;next-&gt;prepare&quot; and &quot;next-&gt;finalize&quot; is only needed when manually managing the plugin context lifetime.</p> <h3>Other considerations</h3>
<p>You can modify parameters when you call the &quot;next&quot; function. However be careful when modifying strings because for some methods (eg. &quot;.config&quot;) the plugin may save the string pointer that you pass along. So you may have to ensure that the string is not freed for the lifetime of the server; you may find <b>nbdkit_strdup_intern</b>(3) helpful for avoiding a memory leak while still obeying lifecycle constraints.</p>
<p>Note that if your filter registers a callback but in that callback it doesn't call the &quot;next&quot; function then the corresponding method in the plugin will never be called. In particular, your &quot;.open&quot; method, if you have one, <b>must</b> call the &quot;next&quot; method if you want the underlying plugin to be available to all further &quot;nbdkit_next&quot; use.</p> <h2>CALLBACKS</h2>
<p>&quot;struct nbdkit_filter&quot; has some static fields describing the filter and optional callback functions which can be used to intercept plugin methods.</p> <h3>&quot;.name&quot;</h3>
<pre> const char *name;
</pre>
<p>This field (a string) is required, and <b>must</b> contain only ASCII alphanumeric characters or non-leading dashes, and be unique amongst all filters.</p> <h3>&quot;.longname&quot;</h3>
<pre> const char *longname;
</pre>
<p>An optional free text name of the filter. This field is used in error messages.</p> <h3>&quot;.description&quot;</h3>
<pre> const char *description;
</pre>
<p>An optional multi-line description of the filter.</p> <h3>&quot;.load&quot;</h3>
<pre> void load (void);
</pre>
<p>This is called once just after the filter is loaded into memory. You can use this to perform any global initialization needed by the filter.</p> <h3>&quot;.unload&quot;</h3>
<pre> void unload (void);
</pre>
<p>This may be called once just before the filter is unloaded from memory. Note that it's not guaranteed that &quot;.unload&quot; will always be called (eg. the server might be killed or segfault), so you should try to make the filter as robust as possible by not requiring cleanup. See also &quot;SHUTDOWN&quot; in <b>nbdkit-plugin</b>(3).</p> <h3>&quot;.config&quot;</h3>
<pre> int (*config) (nbdkit_next_config *next, void *nxdata,
                const char *key, const char *value);
</pre>
<p>This intercepts the plugin &quot;.config&quot; method and can be used by the filter to parse its own command line parameters. You should try to make sure that command line parameter keys that the filter uses do not conflict with ones that could be used by a plugin.</p>
<p>If there is an error, &quot;.config&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.config_complete&quot;</h3>
<pre> int (*config_complete) (nbdkit_next_config_complete *next, void *nxdata);
</pre>
<p>This intercepts the plugin &quot;.config_complete&quot; method and can be used to ensure that all parameters needed by the filter were supplied on the command line.</p>
<p>If there is an error, &quot;.config_complete&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.config_help&quot;</h3>
<pre> const char *config_help;
</pre>
<p>This optional multi-line help message should summarize any &quot;key=value&quot; parameters that it takes. It does <i>not</i> need to repeat what already appears in &quot;.description&quot;.</p>
<p>If the filter doesn't take any config parameters you should probably omit this.</p> <h3>&quot;.thread_model&quot;</h3>
<pre> int (*thread_model) (int next_thread_model);
</pre>
<p>Filters may tighten (but not relax) the thread model of the plugin, by defining this callback. The &quot;next_thread_model&quot; parameter passed in is the thread model of the underlying layer (for a plugin, its thread model, for a filter, what it returned from &quot;.thread_model&quot;).</p>
<p>See &quot;THREADS&quot; in <b>nbdkit-plugin</b>(3) for a discussion of thread models.</p>
<p>The final thread model used by nbdkit is the smallest (ie. most serialized) out of all the filters and the plugin, and applies for all connections. Requests for a model larger than permitted by the plugin are silently ignored. It is acceptable for decisions made during &quot;.config&quot; and &quot;.config_complete&quot; to determine which model to request.</p>
<p>This callback is optional; if it is not present, the filter must be written to handle fully parallel requests, including when multiple requests are issued in parallel on the same connection, similar to a plugin requesting &quot;NBDKIT_THREAD_MODEL_PARALLEL&quot;. This ensures the filter doesn't slow down other filters or plugins.</p>
<p>If there is an error, &quot;.thread_model&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.dump_plugin&quot;</h3>
<pre> void (*dump_plugin) (void);
</pre>
<p>This optional callback is called when the &quot;nbdkit null --filter=filtername --dump-plugin&quot; command is used. It should print any additional informative &quot;key=value&quot; fields to stdout as needed. Prefixing the keys with the name of the filter will avoid conflicts.</p> <h3>&quot;.get_ready&quot;</h3>
<pre> int (*get_ready) (int final_thread_model);
</pre>
<p>This optional callback is reached if the plugin &quot;.get_ready&quot; method succeeded (if the plugin failed, nbdkit has already exited), and can be used by the filter to get ready to serve requests.</p>
<p>The &quot;final_thread_model&quot; parameter informs the filter about the final thread model chosen by nbdkit after considering the results of &quot;.thread_model&quot; of all filters in the chain after &quot;.config_complete&quot;.</p>
<p>If there is an error, &quot;.get_ready&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.after_fork&quot;</h3>
<pre> int (*after_fork) (nbdkit_backend *backend);
</pre>
<p>This optional callback is reached after the plugin &quot;.after_fork&quot; method has succeeded (if the plugin failed, nbdkit has already exited), and can be used by the filter to start background threads. The &quot;backend&quot; parameter is valid until &quot;.cleanup&quot;, for creating manual contexts into the backend with &quot;nbdkit_next_context_open&quot;.</p>
<p>If there is an error, &quot;.after_fork&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.cleanup&quot;</h3>
<pre> int (cleanup) (nbdkit_backend *backend);
</pre>
<p>This optional callback is reached once after all client connections have been closed, but before the underlying plugin &quot;.cleanup&quot; or any &quot;.unload&quot; callbacks. It can be used by the filter to gracefully close any background threads created during &quot;.after_fork&quot;, as well as close any manual contexts into &quot;backend&quot; previously opened with &quot;nbdkit_next_context_open&quot;.</p>
<p>Note that it's not guaranteed that &quot;.cleanup&quot; will always be called (eg. the server might be killed or segfault), so you should try to make the filter as robust as possible by not requiring cleanup. See also &quot;SHUTDOWN&quot; in <b>nbdkit-plugin</b>(3).</p> <h3>&quot;.preconnect&quot;</h3>
<pre> int (*preconnect) (nbdkit_next_preconnect *next, nbdkit_backend *nxdata,
                    int readonly);
</pre>
<p>This intercepts the plugin &quot;.preconnect&quot; method and can be used to filter access to the server.</p>
<p>If there is an error, &quot;.preconnect&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p> <h3>&quot;.list_exports&quot;</h3>
<pre> int (*list_exports) (nbdkit_next_list_exports *next, nbdkit_backend *nxdata,
                      int readonly, int is_tls,
                      struct nbdkit_exports *exports);
</pre>
<p>This intercepts the plugin &quot;.list_exports&quot; method and can be used to filter which exports are advertised.</p>
<p>The &quot;readonly&quot; parameter matches what is passed to &quot;.preconnect&quot; and &quot;.open&quot;, and may be changed by the filter when calling into the plugin. The &quot;is_tls&quot; parameter informs the filter whether TLS negotiation has been completed by the client, but is not passed on to &quot;next&quot; because it cannot be altered.</p>
<p>It is possible for filters to transform the exports list received back from the layer below. Without error checking it would look like this:</p>

<pre> myfilter_list_exports (...)
 {
   size_t i;
   struct nbdkit_exports *exports2;
   struct nbdkit_export e;
   char *name, *desc;
   exports2 = nbdkit_exports_new ();
   next_list_exports (nxdata, readonly, exports);
   for (i = 0; i &lt; nbdkit_exports_count (exports2); ++i) {
     e = nbdkit_get_export (exports2, i);
     name = adjust (e.name);
     desc = adjust (e.desc);
     nbdkit_add_export (exports, name, desc);
     free (name);
     free (desc);
   }
   nbdkit_exports_free (exports2);
 }
</pre>
<p>If there is an error, &quot;.list_exports&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1.</p>
<p><i>Allocating and freeing nbdkit_exports list</i></p>
<p>Two functions are provided to filters only for allocating and freeing the list:</p>

<pre> struct nbdkit_exports *nbdkit_exports_new (void);
</pre>
<p>Allocates and returns a new, empty exports list.</p>
<p>On error this function can return &quot;NULL&quot;. In this case it calls <b>nbdkit_error</b>(3) as required. &quot;errno&quot; will be set to a suitable value.</p>

<pre> void nbdkit_exports_free (struct nbdkit_exports *);
</pre>
<p>Frees an existing exports list.</p>
<p><i>Iterating over nbdkit_exports list</i></p>
<p>Two functions are provided to filters only to iterate over the exports in order:</p>

<pre> size_t nbdkit_exports_count (const struct nbdkit_exports *);
</pre>
<p>Returns the number of exports in the list.</p>

<pre> struct nbdkit_export {
   char *name;
   char *description;
 };
 const struct nbdkit_export nbdkit_get_export (const struct nbdkit_exports *,
                                               size_t i);
</pre>
<p>Returns a copy of the &quot;i&quot;'th export.</p> <h3>&quot;.default_export&quot;</h3>
<pre> const char *default_export (nbdkit_next_default_export *next,
                             nbdkit_backend *nxdata,
                             int readonly, int is_tls)
</pre>
<p>This intercepts the plugin &quot;.default_export&quot; method and can be used to alter the canonical export name used in place of the default &quot;&quot;.</p>
<p>The &quot;readonly&quot; parameter matches what is passed to &quot;.preconnect&quot; and &quot;.open&quot;, and may be changed by the filter when calling into the plugin. The &quot;is_tls&quot; parameter informs the filter whether TLS negotiation has been completed by the client, but is not passed on to &quot;next&quot; because it cannot be altered.</p> <h3>&quot;.open&quot;</h3>
<pre> void * (*open) (nbdkit_next_open *next, nbdkit_context *context,
                 int readonly, const char *exportname, int is_tls);
</pre>
<p>This is called when a new client connection is opened and can be used to allocate any per-connection data structures needed by the filter. The handle (which is not the same as the plugin handle) is passed back to other filter callbacks and could be freed in the &quot;.close&quot; callback.</p>
<p>Note that the handle is completely opaque to nbdkit, but it must not be NULL. If you don't need to use a handle, return &quot;NBDKIT_HANDLE_NOT_NEEDED&quot; which is a static non-NULL pointer.</p>
<p>If there is an error, &quot;.open&quot; should call <b>nbdkit_error</b>(3) with an error message and return &quot;NULL&quot;.</p>
<p>This callback is optional, but if provided, it should call &quot;next&quot;, passing &quot;readonly&quot; and &quot;exportname&quot; possibly modified according to how the filter plans to use the plugin (&quot;is_tls&quot; is not passed, because a filter cannot modify it). Typically, the filter passes the same values as it received, or passes readonly=true to provide a writable layer on top of a read-only backend. However, it is also acceptable to attempt write access to the plugin even if this filter is readonly, such as when a file system mounted read-only still requires write access to the underlying device in case a journal needs to be replayed for consistency as part of the mounting process.</p>
<p>The &quot;exportname&quot; string is only guaranteed to be available during the call (different than the lifetime for the return of <b>nbdkit_export_name</b>(3) used by plugins). If the filter needs to use it (other than immediately passing it down to the next layer) it must take a copy, although <b>nbdkit_strdup_intern</b>(3) is useful for this task. The &quot;exportname&quot; and &quot;is_tls&quot; parameters are provided so that filters do not need to use the plugin-only interfaces of <b>nbdkit_export_name</b>(3) and <b>nbdkit_is_tls</b>(3).</p>
<p>The filter should generally call &quot;next&quot; as its first step, to allocate from the plugin outwards, so that &quot;.close&quot; running from the outer filter to the plugin will be in reverse. Skipping a call to &quot;next&quot; is acceptable if the filter will not access &quot;nbdkit_next&quot; during any of the remaining callbacks reached on the same connection. The &quot;next&quot; function is provided for convenience; the same functionality can be obtained manually (other than error checking) by using the following:</p>

<pre> nbdkit_context_set_next (context, nbdkit_next_context_open
    (nbdkit_context_get_backend (context), readonly, exportname, false));
</pre>
<p>The value of &quot;context&quot; in this call has a lifetime that lasts until the counterpart &quot;.close&quot;, and it is this value that may be passed to &quot;nbdkit_context_get_backend&quot; to obtain the &quot;backend&quot; parameter used to open a plugin context with &quot;nbdkit_next_context_open&quot;, as well as the &quot;context&quot; parameter used to associate a plugin context into the current connection with &quot;nbdkit_context_set_next&quot;.</p> <h3>&quot;.close&quot;</h3>
<pre> void (*close) (void *handle);
</pre>
<p>This is called when the client closes the connection. It should clean up any per-connection resources used by the filter. It is called beginning with the outermost filter and ending with the plugin (the opposite order of &quot;.open&quot; if all filters call &quot;next&quot; first), although this order technically does not matter since the callback cannot report failures or access the underlying plugin.</p> <h3>&quot;.prepare&quot;</h3> <h3>&quot;.finalize&quot;</h3>
<pre>  int (*prepare) (nbdkit_next *next, void *handle, int readonly);
  int (*finalize) (nbdkit_next *next, void *handle);
</pre>
<p>These two methods can be used to perform any necessary operations just after opening the connection (&quot;.prepare&quot;) or just before closing the connection (&quot;.finalize&quot;).</p>
<p>For example if you need to scan the underlying disk to check for a partition table, you could do it in your &quot;.prepare&quot; method (calling the plugin's &quot;.get_size&quot; and &quot;.pread&quot; methods via &quot;next&quot;). Or if you need to cleanly update superblock data in the image on close you can do it in your &quot;.finalize&quot; method (calling the plugin's &quot;.pwrite&quot; method). Doing these things in the filter's &quot;.open&quot; or &quot;.close&quot; method is not possible without using manual context lifecycle management.</p>
<p>For &quot;.prepare&quot;, the value of &quot;readonly&quot; is the same as was passed to &quot;.open&quot;, declaring how this filter will be used.</p>
<p>Note that nbdkit performs sanity checking on requests made to the underlying plugin; for example, &quot;next-&gt;pread&quot; cannot be called on a given connection unless &quot;next-&gt;get_size&quot; has first been called at least once in the same connection (to ensure the read requests are in bounds), and &quot;next-&gt;pwrite&quot; further requires an earlier successful call to &quot;next-&gt;can_write&quot;. In many filters, these prerequisites will be automatically called during the client negotiation phase, but there are cases where a filter overrides query functions or makes I/O calls into the plugin before handshaking is complete, where the filter needs to make those prerequisite calls manually during &quot;.prepare&quot;.</p>
<p>While there are &quot;next-&gt;prepare&quot; and &quot;next-&gt;finalize&quot; functions, these are different from other filter methods, in that any plugin context associated with the current connection (via the &quot;next&quot; parameter to &quot;.open&quot;, or via &quot;nbdkit_context_set_next&quot;, is prepared and finalized automatically by nbdkit, so they are only used during manual lifecycle management. Prepare methods are called starting with the filter closest to the plugin and proceeding outwards (matching the order of &quot;.open&quot; if all filters call &quot;next&quot; before doing anything locally), and only when an outer filter did not skip the &quot;next&quot; call during &quot;.open&quot;. Finalize methods are called in the reverse order of prepare methods, with the outermost filter first (and matching the order of &quot;.close&quot;), and only if the prepare method succeeded.</p>
<p>If there is an error, both callbacks should call <b>nbdkit_error</b>(3) with an error message and return -1. An error in &quot;.prepare&quot; is reported to the client, but leaves the connection open (a client may try again with a different export name, for example); while an error in &quot;.finalize&quot; forces the client to disconnect.</p> <h3>&quot;.get_size&quot;</h3>
<pre> int64_t (*get_size) (nbdkit_next *next, void *handle);
</pre>
<p>This intercepts the plugin &quot;.get_size&quot; method and can be used to read or modify the apparent size of the block device that the NBD client will see.</p>
<p>The returned size must be ≥ 0. If there is an error, &quot;.get_size&quot; should call <b>nbdkit_error</b>(3) with an error message and return -1. This function is only called once per connection and cached by nbdkit. Similarly, repeated calls to &quot;next-&gt;get_size&quot; will return a cached value.</p> <h3>&quot;.export_description&quot;</h3>
<pre> const char *export_description (nbdkit_next *next, void *handle);
</pre>
<p>This intercepts the plugin &quot;.export_description&quot; method and can be used to read or modify the export description that the NBD client will see.</p> <h3>&quot;.block_size&quot;</h3>
<pre> int block_size (nbdkit_next *next, void *handle, uint32_t *minimum,
                 uint32_t *preferred, uint32_t *maximum);
</pre>
<p>This intercepts the plugin &quot;.block_size&quot; method and can be used to read or modify the block size constraints that the NBD client will see.</p> <h3>&quot;.can_write&quot;</h3> <h3>&quot;.can_flush&quot;</h3> <h3>&quot;.is_rotational&quot;</h3> <h3>&quot;.can_trim&quot;</h3> <h3>&quot;.can_zero&quot;</h3> <h3>&quot;.can_fast_zero&quot;</h3> <h3>&quot;.can_extents&quot;</h3> <h3>&quot;.can_fua&quot;</h3> <h3>&quot;.can_multi_conn&quot;</h3> <h3>&quot;.can_cache&quot;</h3>
<pre> int (*can_write) (nbdkit_next *next, void *handle);
 int (*can_flush) (nbdkit_next *next, void *handle);
 int (*is_rotational) (nbdkit_next *next, void *handle);
 int (*can_trim) (nbdkit_next *next, void *handle);
 int (*can_zero) (nbdkit_next *next, void *handle);
 int (*can_fast_zero) (nbdkit_next *next, void *handle);
 int (*can_extents) (nbdkit_next *next, void *handle);
 int (*can_fua) (nbdkit_next *next, void *handle);
 int (*can_multi_conn) (nbdkit_next *next, void *handle);
 int (*can_cache) (nbdkit_next *next, void *handle);
</pre>
<p>These intercept the corresponding plugin methods, and control feature bits advertised to the client.</p>
<p>Of note, the semantics of &quot;.can_zero&quot; callback in the filter are slightly different from the plugin, and must be one of three success values visible only to filters:</p>
<dl> 
<dt>&quot;NBDKIT_ZERO_NONE&quot;</dt> 
<dd>Completely suppress advertisement of write zero support (this can only be done from filters, not plugins).</dd> 
<dt>&quot;NBDKIT_ZERO_EMULATE&quot;</dt> 
<dd>Inform nbdkit that write zeroes should immediately fall back to &quot;.pwrite&quot; emulation without trying &quot;.zero&quot; (this value is returned by &quot;next-&gt;can_zero&quot; if the plugin returned false in its &quot;.can_zero&quot;).</dd> 
<dt>&quot;NBDKIT_ZERO_NATIVE&quot;</dt> 
<dd>Inform nbdkit that write zeroes should attempt to use &quot;.zero&quot;, although it may still fall back to &quot;.pwrite&quot; emulation for &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; failures (this value is returned by &quot;next-&gt;can_zero&quot; if the plugin returned true in its &quot;.can_zero&quot;).</dd>
</dl>
<p>Remember that most of the feature check functions return merely a boolean success value, while &quot;.can_zero&quot;, &quot;.can_fua&quot; and &quot;.can_cache&quot; have three success values.</p>
<p>The difference between &quot;.can_fua&quot; values may affect choices made in the filter: when splitting a write request that requested FUA from the client, if &quot;next-&gt;can_fua&quot; returns &quot;NBDKIT_FUA_NATIVE&quot;, then the filter should pass the FUA flag on to each sub-request; while if it is known that FUA is emulated by a flush because of a return of &quot;NBDKIT_FUA_EMULATE&quot;, it is more efficient to only flush once after all sub-requests have completed (often by passing &quot;NBDKIT_FLAG_FUA&quot; on to only the final sub-request, or by dropping the flag and ending with a direct call to &quot;next-&gt;flush&quot;).</p>
<p>If there is an error, the callback should call <b>nbdkit_error</b>(3) with an error message and return -1. These functions are called at most once per connection and cached by nbdkit. Similarly, repeated calls to any of the &quot;nbdkit_next&quot; counterparts will return a cached value; by calling into the plugin during &quot;.prepare&quot;, you can ensure that later use of the cached values during data commands like &quot;.pwrite&quot; will not fail.</p> <h3>&quot;.pread&quot;</h3>
<pre> int (*pread) (nbdkit_next *next,
               void *handle, void *buf, uint32_t count, uint64_t offset,
               uint32_t flags, int *err);
</pre>
<p>This intercepts the plugin &quot;.pread&quot; method and can be used to read or modify data read by the plugin.</p>
<p>The parameter &quot;flags&quot; exists in case of future NBD protocol extensions; at this time, it will be 0 on input, and the filter should not pass any flags to &quot;next-&gt;pread&quot;.</p>
<p>If there is an error (including a short read which couldn't be recovered from), &quot;.pread&quot; should call <b>nbdkit_error</b>(3) with an error message <b>and</b> return -1 with &quot;err&quot; set to the positive errno value to return to the client.</p> <h3>&quot;.pwrite&quot;</h3>
<pre> int (*pwrite) (nbdkit_next *next,
                void *handle,
                const void *buf, uint32_t count, uint64_t offset,
                uint32_t flags, int *err);
</pre>
<p>This intercepts the plugin &quot;.pwrite&quot; method and can be used to modify data written by the plugin.</p>
<p>This function will not be called if &quot;.can_write&quot; returned false; in turn, the filter should not call &quot;next-&gt;pwrite&quot; if &quot;next-&gt;can_write&quot; did not return true.</p>
<p>The parameter &quot;flags&quot; may include &quot;NBDKIT_FLAG_FUA&quot; on input based on the result of &quot;.can_fua&quot;. In turn, the filter should only pass &quot;NBDKIT_FLAG_FUA&quot; on to &quot;next-&gt;pwrite&quot; if &quot;next-&gt;can_fua&quot; returned a positive value.</p>
<p>If there is an error (including a short write which couldn't be recovered from), &quot;.pwrite&quot; should call <b>nbdkit_error</b>(3) with an error message <b>and</b> return -1 with &quot;err&quot; set to the positive errno value to return to the client.</p> <h3>&quot;.flush&quot;</h3>
<pre> int (*flush) (nbdkit_next *next,
               void *handle, uint32_t flags, int *err);
</pre>
<p>This intercepts the plugin &quot;.flush&quot; method and can be used to modify flush requests.</p>
<p>This function will not be called if &quot;.can_flush&quot; returned false; in turn, the filter should not call &quot;next-&gt;flush&quot; if &quot;next-&gt;can_flush&quot; did not return true.</p>
<p>The parameter &quot;flags&quot; exists in case of future NBD protocol extensions; at this time, it will be 0 on input, and the filter should not pass any flags to &quot;next-&gt;flush&quot;.</p>
<p>If there is an error, &quot;.flush&quot; should call <b>nbdkit_error</b>(3) with an error message <b>and</b> return -1 with &quot;err&quot; set to the positive errno value to return to the client.</p> <h3>&quot;.trim&quot;</h3>
<pre> int (*trim) (nbdkit_next *next,
              void *handle, uint32_t count, uint64_t offset,
              uint32_t flags, int *err);
</pre>
<p>This intercepts the plugin &quot;.trim&quot; method and can be used to modify trim requests.</p>
<p>This function will not be called if &quot;.can_trim&quot; returned false; in turn, the filter should not call &quot;next-&gt;trim&quot; if &quot;next-&gt;can_trim&quot; did not return true.</p>
<p>The parameter &quot;flags&quot; may include &quot;NBDKIT_FLAG_FUA&quot; on input based on the result of &quot;.can_fua&quot;. In turn, the filter should only pass &quot;NBDKIT_FLAG_FUA&quot; on to &quot;next-&gt;trim&quot; if &quot;next-&gt;can_fua&quot; returned a positive value.</p>
<p>If there is an error, &quot;.trim&quot; should call <b>nbdkit_error</b>(3) with an error message <b>and</b> return -1 with &quot;err&quot; set to the positive errno value to return to the client.</p> <h3>&quot;.zero&quot;</h3>
<pre> int (*zero) (nbdkit_next *next,
              void *handle, uint32_t count, uint64_t offset, uint32_t flags,
              int *err);
</pre>
<p>This intercepts the plugin &quot;.zero&quot; method and can be used to modify zero requests.</p>
<p>This function will not be called if &quot;.can_zero&quot; returned &quot;NBDKIT_ZERO_NONE&quot; or &quot;NBDKIT_ZERO_EMULATE&quot;; in turn, the filter should not call &quot;next-&gt;zero&quot; if &quot;next-&gt;can_zero&quot; returned &quot;NBDKIT_ZERO_NONE&quot;.</p>
<p>On input, the parameter &quot;flags&quot; may include &quot;NBDKIT_FLAG_MAY_TRIM&quot; unconditionally, &quot;NBDKIT_FLAG_FUA&quot; based on the result of &quot;.can_fua&quot;, and &quot;NBDKIT_FLAG_FAST_ZERO&quot; based on the result of &quot;.can_fast_zero&quot;. In turn, the filter may pass &quot;NBDKIT_FLAG_MAY_TRIM&quot; unconditionally, but should only pass &quot;NBDKIT_FLAG_FUA&quot; or &quot;NBDKIT_FLAG_FAST_ZERO&quot; on to &quot;next-&gt;zero&quot; if the corresponding &quot;next-&gt;can_fua&quot; or &quot;next-&gt;can_fast_zero&quot; returned a positive value.</p>
<p>Note that unlike the plugin &quot;.zero&quot; which is permitted to fail with &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; to force a fallback to &quot;.pwrite&quot;, the function &quot;next-&gt;zero&quot; will not fail with &quot;err&quot; set to &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; unless &quot;NBDKIT_FLAG_FAST_ZERO&quot; was used, because otherwise the fallback has already taken place.</p>
<p>If there is an error, &quot;.zero&quot; should call <b>nbdkit_error</b>(3) with an error message <b>and</b> return -1 with &quot;err&quot; set to the positive errno value to return to the client. The filter should not fail with &quot;ENOTSUP&quot; or &quot;EOPNOTSUPP&quot; unless &quot;flags&quot; includes &quot;NBDKIT_FLAG_FAST_ZERO&quot; (while plugins have automatic fallback to &quot;.pwrite&quot;, filters do not).</p> <h3>&quot;.extents&quot;</h3>
<pre> int (*extents) (nbdkit_next *next,
                 void *handle, uint32_t count, uint64_t offset, uint32_t flags,
                 struct nbdkit_extents *extents,
                 int *err);
</pre>
<p>This intercepts the plugin &quot;.extents&quot; method and can be used to modify extent requests.</p>
<p>This function will not be called if &quot;.can_extents&quot; returned false; in turn, the filter should not call &quot;next-&gt;extents&quot; if &quot;next-&gt;can_extents&quot; did not return true.</p>
<p>It is possible for filters to transform the extents list received back from the layer below. Without error checking it would look like this:</p>

<pre> myfilter_extents (..., uint32_t count, uint64_t offset, ...)
 {
   size_t i;
   struct nbdkit_extents *extents2;
   struct nbdkit_extent e;
   int64_t size;
   size = next-&gt;get_size (next);
   extents2 = nbdkit_extents_new (offset + shift, size);
   next-&gt;extents (next, count, offset + shift, flags, extents2, err);
   for (i = 0; i &lt; nbdkit_extents_count (extents2); ++i) {
     e = nbdkit_get_extent (extents2, i);
     e.offset -= shift;
     nbdkit_add_extent (extents, e.offset, e.length, e.type);
   }
   nbdkit_extents_free (extents2);
 }
</pre>
<p>If there is an error, &quot;.extents&quot; should call <b>nbdkit_error</b>(3) with an error message <b>and</b> return -1 with &quot;err&quot; set to the positive errno value to return to the client.</p>
<p><i>Allocating and freeing nbdkit_extents list</i></p>
<p>Two functions are provided to filters only for allocating and freeing the map:</p>

<pre> struct nbdkit_extents *nbdkit_extents_new (uint64_t start, uint64_t end);
</pre>
<p>Allocates and returns a new, empty extents list. The &quot;start&quot; parameter is the start of the range described in the list, and the &quot;end&quot; parameter is the offset of the byte beyond the end. Normally you would pass in &quot;offset&quot; as the start and the size of the plugin as the end, but for filters which adjust offsets, they should pass in the adjusted offset.</p>
<p>On error this function can return &quot;NULL&quot;. In this case it calls <b>nbdkit_error</b>(3) and/or <b>nbdkit_set_error</b>(3) as required. &quot;errno&quot; will be set to a suitable value.</p>

<pre> void nbdkit_extents_free (struct nbdkit_extents *);
</pre>
<p>Frees an existing extents list.</p>
<p><i>Iterating over nbdkit_extents list</i></p>
<p>Two functions are provided to filters only to iterate over the extents in order:</p>

<pre> size_t nbdkit_extents_count (const struct nbdkit_extents *);
</pre>
<p>Returns the number of extents in the list.</p>

<pre> struct nbdkit_extent {
   uint64_t offset;
   uint64_t length;
   uint32_t type;
 };
 struct nbdkit_extent nbdkit_get_extent (const struct nbdkit_extents *,
                                         size_t i);
</pre>
<p>Returns a copy of the &quot;i&quot;'th extent.</p>
<p><i>Reading the full extents from the plugin</i></p>
<p>A convenience function is provided to filters only which makes one or more requests to the underlying plugin until we have a full set of extents covering the exact region &quot;[offset..offset+count-1]&quot;.</p>

<pre> struct nbdkit_extents *nbdkit_extents_full (
                             nbdkit_next *next,
                             uint32_t count, uint64_t offset,
                             uint32_t flags, int *err);
</pre>
<p>Note this allocates a new &quot;struct nbdkit_extents&quot; which the caller must free. &quot;flags&quot; is passed through to the underlying plugin, but &quot;NBDKIT_FLAG_REQ_ONE&quot; is removed from the set of flags so that the plugin returns as much information as possible (this is usually what you want). Any information the plugin provides beyond &quot;count+offset&quot; is discarded.</p>
<p>On error this function can return &quot;NULL&quot;. In this case it calls <b>nbdkit_error</b>(3) and/or <b>nbdkit_set_error</b>(3) as required. *err will be set to a suitable value.</p>
<p><i>Enforcing alignment of an nbdkit_extents list</i></p>
<p>A convenience function is provided to filters only which makes it easier to ensure that the client only encounters aligned extents.</p>

<pre> int nbdkit_extents_aligned (nbdkit_next *next,
                             uint64_t count, uint64_t offset,
                             uint32_t flags, uint32_t align,
                             struct nbdkit_extents *extents, int *err);
</pre>
<p>Calls &quot;next-&gt;extents&quot; as needed until at least &quot;align&quot; bytes are obtained, where &quot;align&quot; is a power of 2. Anywhere the underlying plugin returns differing extents within &quot;align&quot; bytes, this function treats that portion of the disk as a single extent with zero and sparse status bits determined by the intersection of all underlying extents. This function supports unaligned &quot;offset&quot; or &quot;count&quot;, but the given &quot;extents&quot; must begin at &quot;offset&quot; and not have any extents added yet.</p> <h3>&quot;.cache&quot;</h3>
<pre> int (*cache) (nbdkit_next *next,
               void *handle, uint32_t count, uint64_t offset,
               uint32_t flags, int *err);
</pre>
<p>This intercepts the plugin &quot;.cache&quot; method and can be used to modify cache requests.</p>
<p>This function will not be called if &quot;.can_cache&quot; returned &quot;NBDKIT_CACHE_NONE&quot; or &quot;NBDKIT_CACHE_EMULATE&quot;; in turn, the filter should not call &quot;next-&gt;cache&quot; if &quot;next-&gt;can_cache&quot; returned &quot;NBDKIT_CACHE_NONE&quot;.</p>
<p>The parameter &quot;flags&quot; exists in case of future NBD protocol extensions; at this time, it will be 0 on input, and the filter should not pass any flags to &quot;next-&gt;cache&quot;.</p>
<p>If there is an error, &quot;.cache&quot; should call <b>nbdkit_error</b>(3) with an error message <b>and</b> return -1 with &quot;err&quot; set to the positive errno value to return to the client.</p> <h2>ERROR HANDLING</h2>
<p>If there is an error in the filter itself, the filter should call <b>nbdkit_error</b>(3) to report an error message. If the callback is involved in serving data, the explicit &quot;err&quot; parameter determines the error code that will be sent to the client; other callbacks should return the appropriate error indication, eg. &quot;NULL&quot; or -1.</p> <h2>DEBUGGING</h2>
<p>Run the server with <i>-f</i> and <i>-v</i> options so it doesn't fork and you can see debugging information:</p>

<pre> nbdkit -fv --filter=./myfilter.so plugin [key=value [key=value [...]]]
</pre>
<p>To print debugging information from within the filter, call <b>nbdkit_debug</b>(3). Note that &quot;nbdkit_debug&quot; only prints things when the server is in verbose mode (<i>-v</i> option).</p> <h3>Debug Flags</h3>
<p>Debug Flags in filters work exactly the same way as plugins. See &quot;Debug Flags&quot; in <b>nbdkit-plugin</b>(3).</p> <h2>INSTALLING THE FILTER</h2>
<p>The filter is a &quot;*.so&quot; file and possibly a manual page. You can of course install the filter &quot;*.so&quot; file wherever you want, and users will be able to use it by running:</p>

<pre> nbdkit --filter=/path/to/filter.so plugin [args]
</pre>
<p>However <b>if</b> the shared library has a name of the form &quot;nbdkit-<i>name</i>-filter.so&quot; <b>and if</b> the library is installed in the $filterdir directory, then users can be run it by only typing:</p>

<pre> nbdkit --filter=name plugin [args]
</pre>
<p>The location of the $filterdir directory is set when nbdkit is compiled and can be found by doing:</p>

<pre> nbdkit --dump-config
</pre>
<p>If using the pkg-config/pkgconf system then you can also find the filter directory at compile time by doing:</p>

<pre> pkg-config nbdkit --variable=filterdir
</pre> <h2>PKG-CONFIG/PKGCONF</h2>
<p>nbdkit provides a pkg-config/pkgconf file called &quot;nbdkit.pc&quot; which should be installed on the correct path when the nbdkit development environment is installed. You can use this in autoconf <i>configure.ac</i> scripts to test for the development environment:</p>

<pre> PKG_CHECK_MODULES([NBDKIT], [nbdkit &gt;= 1.2.3])
</pre>
<p>The above will fail unless nbdkit ≥ 1.2.3 and the header file is installed, and will set &quot;NBDKIT_CFLAGS&quot; and &quot;NBDKIT_LIBS&quot; appropriately for compiling filters.</p>
<p>You can also run pkg-config/pkgconf directly, for example:</p>

<pre> if ! pkg-config nbdkit --exists; then
   echo &quot;you must install the nbdkit development environment&quot;
   exit 1
 fi
</pre>
<p>You can also substitute the filterdir variable by doing:</p>

<pre> PKG_CHECK_VAR([NBDKIT_FILTERDIR], [nbdkit], [filterdir])
</pre>
<p>which defines &quot;$(NBDKIT_FILTERDIR)&quot; in automake-generated Makefiles.</p> <h2>WRITING FILTERS IN C++</h2>
<p>Instead of using C, it is possible to write filters in C++. However for inclusion in upstream nbdkit we would generally prefer filters written in C.</p>
<p>Filters in C++ work almost exactly like those in C, but the way you define the &quot;nbdkit_filter&quot; struct is slightly different:</p>

<pre> namespace {
   nbdkit_filter create_filter() {
     nbdkit_filter filter = nbdkit_filter ();
     filter.name   = &quot;myfilter&quot;;
     filter.config = myfilter_config;
     return filter;
   }
 }
 static struct nbdkit_filter filter = create_filter ();
 NBDKIT_REGISTER_FILTER(filter)
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3).</p>
<p>Standard filters provided by nbdkit:</p>
<p><b><a href="/docs/linux/man/1-nbdkit-blocksize-filter/">nbdkit-blocksize-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-blocksize-policy-filter/">nbdkit-blocksize-policy-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-bzip2-filter/">nbdkit-bzip2-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-cache-filter/">nbdkit-cache-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-checkwrite-filter/">nbdkit-checkwrite-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-count-filter/">nbdkit-count-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-cow-filter/">nbdkit-cow-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-ddrescue-filter/">nbdkit-ddrescue-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-delay-filter/">nbdkit-delay-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-error-filter/">nbdkit-error-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-evil-filter/">nbdkit-evil-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-exitlast-filter/">nbdkit-exitlast-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-exitwhen-filter/">nbdkit-exitwhen-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-exportname-filter/">nbdkit-exportname-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-ext2-filter/">nbdkit-ext2-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-extentlist-filter/">nbdkit-extentlist-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-fua-filter/">nbdkit-fua-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-gzip-filter/">nbdkit-gzip-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-indexed-gzip-filter/">nbdkit-indexed-gzip-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-ip-filter/">nbdkit-ip-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-limit-filter/">nbdkit-limit-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-log-filter/">nbdkit-log-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-luks-filter/">nbdkit-luks-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-lzip-filter/">nbdkit-lzip-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-map-filter/">nbdkit-map-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-multi-conn-filter/">nbdkit-multi-conn-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-nocache-filter/">nbdkit-nocache-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-noextents-filter/">nbdkit-noextents-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-nofilter-filter/">nbdkit-nofilter-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-noparallel-filter/">nbdkit-noparallel-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-nozero-filter/">nbdkit-nozero-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-offset-filter/">nbdkit-offset-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-openonce-filter/">nbdkit-openonce-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-partition-filter/">nbdkit-partition-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-pause-filter/">nbdkit-pause-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-protect-filter/">nbdkit-protect-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-qcow2dec-filter/">nbdkit-qcow2dec-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-rate-filter/">nbdkit-rate-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-readahead-filter/">nbdkit-readahead-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-readonly-filter/">nbdkit-readonly-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-retry-filter/">nbdkit-retry-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-retry-request-filter/">nbdkit-retry-request-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-rotational-filter/">nbdkit-rotational-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-scan-filter/">nbdkit-scan-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-spinning-filter/">nbdkit-spinning-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-stats-filter/">nbdkit-stats-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-swab-filter/">nbdkit-swab-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-tar-filter/">nbdkit-tar-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-time-limit-filter/">nbdkit-time-limit-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-tls-fallback-filter/">nbdkit-tls-fallback-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-truncate-filter/">nbdkit-truncate-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-xor-filter/">nbdkit-xor-filter</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-xz-filter/">nbdkit-xz-filter</a></b>(1) .</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
