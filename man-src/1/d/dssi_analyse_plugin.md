---

title: "dssi_analyse_plugin(1)"
name: "dssi_analyse_plugin"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dssi_analyse_plugin/"
description: "dssi_analyse_plugin – describe a DSSI plugin"
---

<p>dssi_analyse_plugin – describe a DSSI plugin</p> <h2>SYNOPSIS</h2>
<pre><code>dssi_analyse_plugin [-v|--verbose] [path]&lt;libname&gt;[:&lt;label&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>dssi_analyse_plugin</b> lists information about DSSI plugins within a specified DSSI shared library <i>libname</i>. If <i>label</i> is given, only information for the plugin labeled <i>label</i> will be listed, otherwise, all plugins in the shared library will be listed. If <i>path</i> is not given, the shared library is searched for in the colon-separated list of directories specified in the environment variable <b>DSSI_PATH</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Causes <b>dssi_analyse_plugin</b> to be more verbose in its reporting. In particular, it will list the default program names for each plugin, if any.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command will show information about all of the plugins in the shared library /usr/local/lib/dssi/calf.so, including default program names:</p>
<p>$ dssi_analyse_plugin -v /usr/local/lib/dssi/calf.so</p>
<p>The following command will look for the shared library trivial_sampler.so using <b>DSSI_PATH</b>, and display information about the mono_sampler plugin:</p>
<p>$ dssi_analyse_plugin trivial_sampler.so:mono_sampler</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DSSI_PATH</b></dt> 
<dd>A colon-separated list of directories to scan for DSSI plugins.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>DSSI RFC version 1.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dssi_list_plugins/">dssi_list_plugins</a></b>(1), http://dssi.sourceforge.net/</p>
