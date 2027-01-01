---
title: "App::ClusterSSH::Config(3)"
name: "app-clusterssh-config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh-config/"
description: "Object representing application configuration"
---

<p>Object representing application configuration</p> <h2>METHODS</h2>
<dl> 
<dt>$host=ClusterSSH::Config-&gt;new ({ })</dt> 
<dd>Create a new configuration object.</dd> 
<dt>$config-&gt;parse_config_file('&lt;filename&gt;');</dt> 
<dd>Read in configuration from given filename</dd> 
<dt>$config-&gt;<b>validate_args()</b>;</dt> 
<dd>Validate and apply all configuration loaded at this point</dd> 
<dt>$path = $config-&gt;search_dirs('&lt;name&gt;', @seaarch_directories);</dt> 
<dd>Search the given directories for the name given. Return undef if not found.</dd> 
<dt>$path = $config-&gt;find_binary('&lt;name&gt;');</dt> 
<dd>Locate the binary &lt;name&gt; and return the full path. Doesn't just search $PATH in case the environment isn't set up correctly</dd> 
<dt>$config-&gt;load_configs(@extra);</dt> 
<dd>Load up configuration from known locations (warn if .csshrc file found) and load in option files as necessary.</dd> 
<dt>$config-&gt;<b>write_user_config_file()</b>;</dt> 
<dd>Write out default $HOME/.clusterssh/config file (before option config files are loaded).</dd> 
<dt>$config-&gt;<b>dump()</b></dt> 
<dd>Write currently defined configuration to STDOUT</dd>
</dl>
