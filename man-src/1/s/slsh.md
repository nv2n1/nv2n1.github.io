---

title: "slsh(1)"
name: "slsh"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slsh/"
description: "slsh – interperter for S-Lang scripts"
---

<p>slsh – interperter for S-Lang scripts</p> <h2>SYNOPSIS</h2>
<pre><code>slsh [-i init-file] [-g] [-n] [-v] [--help] [--version] [-|file args]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>slsh</b> command. This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
<p><b>slsh</b> is an interpreter for scripts written in the S-Lang language.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options</dd> 
<dt><b>--version</b></dt> 
<dd>Show slsh version information</dd> 
<dt><b>-g</b></dt> 
<dd>Compile with debugging code, tracebacks, etc</dd> 
<dt><b>-n</b></dt> 
<dd>Don't load personal init file</dd> 
<dt><b>-i </b><i>init-file</i><i></i></dt> 
<dd>Use this file instead of default</dd> 
<dt><b>-v</b></dt> 
<dd>Show verbose loading messages</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Upon startup, the program will try to load <b>slsh.rc</b> as follows:</p>
<p>If either <b>SLSH_CONF_DIR</b> or <b>SLSH_LIB_DIR</b> environment variables exist, then look in the corresponding directories for <b>slsh.rc</b>. Otherwise look in:</p>
<dl> 
 
<dd><b>$(prefix)/etc</b> (specified in <b>Makefile</b>)</dd> 
 
<dd><b>/usr/local/etc/</b></dd> 
 
<dd><b>/usr/local/etc/slsh/</b></dd> 
 
<dd><b>/etc/</b></dd> 
 
<dd><b>/etc/slsh/</b>  </dd>
</dl>
<p>The <b>slsh.rc</b> file may load other files from slsh's library directory in the manner described below.</p>
<p>Once <b>slsh.rc</b> is loaded, slsh will load <b>$HOME/.slshrc</b> if present. Finally, it will load the script specified on the command line. If the name of the script is ``<i>-</i>'', then it will be read from stdin.</p>
<p>When a script loads a file via the built-in ``<i></i><b>evalfile</b><i></i><b>'' function or the ``</b><i></i><b>require</b><i></i><b>'' function (autoloaded by </b><b>slsh.rc</b><b>), the file is searched for along the </b><b>SLSH_PATH</b><b> as specified in the Makefile. An alternate path may be specified by the </b><b>SLSH_PATH</b><b> environment variable.</b></p>
<p>The search path may be queried and set during run time via set the <b>get_lib_path</b> and <b>set_lib_path</b> functions, e.g.,</p>

<pre>set_lib_path (&quot;/home/bill/lib/slsh:/usr/share/slsh&quot;); 
 </pre> <h2>SEE ALSO</h2>
<p>Examples of S-Lang scripts can be found in <b>/usr/share/doc/slsh/examples/.</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Rafael Laboissiere &lt;rafael@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in <b>/usr/share/common-licenses/GPL</b>.</p>
