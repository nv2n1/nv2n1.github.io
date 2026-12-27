---
title: "Dpkg::Conf(3)"
name: "dpkg-conf"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-conf/"
description: "Dpkg::Conf – parse dpkg configuration files"
---

<p>Dpkg::Conf – parse dpkg configuration files</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::Conf object can be used to read options from a configuration file. It can export an array that can then be parsed exactly like @ARGV.</p> <h2>METHODS</h2>
<dl> 
<dt>$conf = Dpkg::Conf-&gt;new(%opts)</dt> 
<dd>Create a new Dpkg::Conf object. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>allow_short</b></dt> 
<dd>If set to true (it defaults to false), then short options are allowed in the configuration file, they should be prepended with a single hyphen.</dd>
</dl> 
<dl> 
<dt>@$conf</dt> 
 
<dt>@options = $conf-&gt;<b>get_options()</b></dt> 
<dd>Returns the list of options that can be parsed like @ARGV.</dd> 
<dt>$conf-&gt;load($file)</dt> 
<dd>Read options from a file. Return the number of options parsed.</dd> 
<dt>$conf-&gt;load_system_config($file)</dt> 
<dd>Read options from a system configuration file. <p>Return the number of options parsed.</p> </dd> 
<dt>$conf-&gt;load_user_config($file)</dt> 
<dd>Read options from a user configuration file. It will try to use the XDG directory, either $XDG_CONFIG_HOME/dpkg/ or $HOME/.config/dpkg/. <p>Return the number of options parsed.</p> </dd> 
<dt>$conf-&gt;load_config($file)</dt> 
<dd>Read options from system and user configuration files. <p>Return the number of options parsed.</p> </dd> 
<dt>$conf-&gt;parse($fh)</dt> 
<dd>Parse options from a file handle. When called multiple times, the parsed options are accumulated. <p>Return the number of options parsed.</p> </dd> 
<dt>$conf-&gt;filter(%opts)</dt> 
<dd>Filter the list of configuration options. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>remove</b></dt> 
<dd>A function returning a boolean, used to decide whether to remove the configuration option, executed as $opts{remove}-&gt;($option).</dd> 
<dt><b>keep</b></dt> 
<dd>A function returning a boolean, used to decide whether to keep the configuration option, executed as $opts{keep}-&gt;($option).</dd>
</dl> 
<dl> 
<dt>$string = $conf-&gt;output([$fh])</dt> 
<dd>Write the options in the given filehandle (if defined) and return a string representation of the content (that would be) written.</dd> 
<dt>&quot;$conf&quot;</dt> 
<dd>Return a string representation of the content.</dd> 
<dt>$conf-&gt;save($file)</dt> 
<dd>Save the options in a file.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.04 (dpkg 1.20.0)</h3>
<p>Remove croak: For 'format_argv' in $conf-&gt;<b>filter()</b>.</p>
<p>Remove methods: $conf-&gt;<b>get()</b>, $conf-&gt;<b>set()</b>.</p> <h3>Version 1.03 (dpkg 1.18.8)</h3>
<p>Obsolete option: 'format_argv' in $conf-&gt;<b>filter()</b>.</p>
<p>Obsolete methods: $conf-&gt;<b>get()</b>, $conf-&gt;<b>set()</b>.</p>
<p>New methods: $conf-&gt;<b>load_system_config()</b>, $conf-&gt;<b>load_system_user()</b>, $conf-&gt;<b>load_config()</b>.</p> <h3>Version 1.02 (dpkg 1.18.5)</h3>
<p>New option: Accept new option 'format_argv' in $conf-&gt;<b>filter()</b>.</p>
<p>New methods: $conf-&gt;<b>get()</b>, $conf-&gt;<b>set()</b>.</p> <h3>Version 1.01 (dpkg 1.15.8)</h3>
<p>New method: $conf-&gt;<b>filter()</b></p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
