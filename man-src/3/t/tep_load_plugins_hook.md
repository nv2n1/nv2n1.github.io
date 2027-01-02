---
title: "tep_load_plugins_hook(3)"
name: "tep_load_plugins_hook"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_load_plugins_hook/"
description: "tep_load_plugins, tep_unload_plugins, tep_load_plugins_hook, tep_add_plugin_path, tep_plugin_add_option – Load / unload traceevent plugins."
---

<p>tep_load_plugins, tep_unload_plugins, tep_load_plugins_hook, tep_add_plugin_path, tep_plugin_add_option – Load / unload traceevent plugins.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
struct tep_plugin_list *tep_load_plugins(struct tep_handle *tep);
void tep_unload_plugins(struct tep_plugin_list *plugin_list, struct tep_handle *tep);
void tep_load_plugins_hook(struct tep_handle *tep, const char *suffix,
                           void (*load_plugin)(struct tep_handle *tep,
                                               const char *path,
                                               const char *name,
                                               void *data),
                           void *data);
int tep_add_plugin_path(struct tep_handle *tep, char *path,
                          enum tep_plugin_load_priority prio);
int tep_plugin_add_option(const char *name, const char *val);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_load_plugins()</b> function loads all plugins, located in the plugin directories. The <i>tep</i> argument is trace event parser context. The plugin directories are :</p>
 <pre>        - Directories, specified in <i>tep</i>→plugins_dir with priority TEP_PLUGIN_FIRST
        - System’s plugin directory, defined at the library compile time. It
          depends on the library installation prefix and usually is
          <i>(install_preffix)/lib/traceevent/plugins</i>
        - Directory, defined by the environment variable <i>TRACEEVENT_PLUGIN_DIR</i>
        - User’s plugin directory, located at <i>~/.local/lib/traceevent/plugins</i>
        - Directories, specified in <i>tep</i>→plugins_dir with priority TEP_PLUGIN_LAST</pre> <p>Loading of plugins can be controlled by the <i>tep_flags</i>, using the <b>tep_set_flag()</b> API:</p>
 <pre>        <i>TEP_DISABLE_SYS_PLUGINS</i>       - do not load plugins, located in
                                        the system’s plugin directory.
        <i>TEP_DISABLE_PLUGINS</i>           - do not load any plugins.</pre> <p>The <b>tep_set_flag()</b> API needs to be called before <b>tep_load_plugins()</b>, if loading of all plugins is not the desired case.</p>
<p>The <b>tep_unload_plugins()</b> function unloads the plugins, previously loaded by <b>tep_load_plugins()</b>. The <i>tep</i> argument is trace event parser context. The <i>plugin_list</i> is the list of loaded plugins, returned by the <b>tep_load_plugins()</b> function.</p>
<p>The <b>tep_load_plugins_hook()</b> function walks through all directories with plugins and calls user specified <b>load_plugin()</b> hook for each plugin file. Only files with given <i>suffix</i> are considered to be plugins. The <i>data</i> is a user specified context, passed to <b>load_plugin()</b>. Directories and the walk order are the same as in <b>tep_load_plugins()</b> API.</p>
<p>The <b>tep_add_plugin_path()</b> functions adds additional directories with plugins in the <i>tep</i>→plugins_dir list. It must be called before <b>tep_load_plugins()</b> in order for the plugins from the new directories to be loaded. The <i>tep</i> argument is the trace event parser context. The <i>path</i> is the full path to the new plugin directory. The <i>prio</i> argument specifies the loading priority order for the new directory of plugins. The loading priority is important in case of different versions of the same plugin located in multiple plugin directories.The last loaded plugin wins. The priority can be:</p>
 <pre>        <i>TEP_PLUGIN_FIRST</i>      - Load plugins from this directory first
        <i>TEP_PLUGIN_LAST</i>       - Load plugins from this directory last</pre> <p>Where the plugins in TEP_PLUGIN_LAST&quot; will take precedence over the plugins in the other directories.</p>
<p>The <b>tep_plugin_add_option()</b> sets options defined by a plugin. The <i>name</i> is the name of the option to set to <i>val</i>. Plugins can add options to change its behavior and <b>tep_plugin_add_option()</b> is used by the application to make those modifications.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_load_plugins()</b> function returns a list of successfully loaded plugins, or NULL in case no plugins are loaded. The <b>tep_add_plugin_path()</b> function returns -1 in case of an error, 0 otherwise.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
tep_add_plugin_path(tep, &quot;~/dev_plugins&quot;, TEP_PLUGIN_LAST);
...
struct tep_plugin_list *plugins = tep_load_plugins(tep);
if (plugins == NULL) {
        /* no plugins are loaded */
}
...
tep_unload_plugins(plugins, tep);
...
void print_plugin(struct tep_handle *tep, const char *path,
                  const char *name, void *data)
{
        pritnf(&quot;Found libtraceevent plugin %s/%s\n&quot;, path, name);
}
...
tep_load_plugins_hook(tep, &quot;.so&quot;, print_plugin, NULL);
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tep_set_flag</b>(3)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, author of this man page.</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtraceevent is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git/</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
<dl> 
<dt> 3.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
