---

title: "lirc-lsplugins(1)"
name: "lirc-lsplugins"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lirc-lsplugins/"
description: "lirc-lsplugins – Print dynamic modules info"
---

<p><b>lirc-lsplugins</b> - Print dynamic modules info</p> <h2>SYNOPSIS</h2>
<p>lirc-lsplugins [-l] [-q] [-U plugindir] [drivers]</p><p>lirc-lsplugins -e [-q] [-U plugindir]</p><p>lirc-lsplugins -y [-U plugindir]</p><h2>DESCRIPTION</h2>
<p>Tool which writes a simple list with info for each driver found. In particular, it writes info if a plugin can't be loaded e. g., due to unresolved references.</p>
<p>The <i>drivers</i> argument is an optional selector which limits the output to matching drivers. The match is a glob-type match as done by fnmatch()</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-U</b> <b>--plugindir</b> &lt;<i>path</i>&gt;</dt> 
<dd>Use &lt;path&gt; to search for plugins. The path is a':'-separated search path similar to e. g., $PATH.</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>Don't write headers and trailing legend.</dd> 
<dt><b>-s</b> <b>--summary</b></dt> 
<dd>Just write a summary over number of plugins, drivers and errors.</dd> 
<dt><b>-e</b> <b>--errors</b></dt> 
<dd>Only list plugins which can't be loaded, or does not contain any drivers.</dd> 
<dt><b>-y</b> <b>--yaml</b></dt> 
<dd>Make a YAML listing reflecting the drivers' configuration hints such as the device_hint. The format is unstable and primarely used by lirc-setup(1).</dd> 
<dt><b>-l</b> <b>--long</b></dt> 
<dd>Add info on driver features.</dd> 
<dt><b>-p</b> <b>--default-path</b></dt> 
<dd>Print default search path and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display usage summary.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version info.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>$ lirc-lsplugins -U ../lib/.libs:/usr/local/lib/lirc/plugins tira*</dd>
</dl>
<p>Lists all drivers with name matching 'tira*' found in plugins living in ../lib/.libs or /usr/local/lib/lirc/plugins.</p>
 <h2>RETURN VALUE</h2>
<p>lirc-lsplugins returns a non-zero error code if there is at least one plugin from which no driver can be loaded or options and parameters can't be parsed. Otherwise it returns zero.</p>
 <h2>BUGS</h2>
<p>Some drivers change their capabilities in runtime after inspecting the underlying hardware. These runtime capabilities can not be listed by lirc-lsplugins.</p>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) <br/> <a href="/docs/linux/man/8-lircd/">lircd</a>(8)</p>
