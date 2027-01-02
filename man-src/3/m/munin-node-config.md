---
title: "Munin::Node::Config(3)"
name: "munin-node-config"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-config/"
description: "Munin::Node::Config – Singleton node configuration container. Reads configuration files."
---

<p>Munin::Node::Config – Singleton node configuration container. Reads configuration files.</p> <h2>SYNOPSIS</h2>
<pre><code> $config = Munin::Node::Config-&gt;instance();
 $config-&gt;parse_config_from_file('/etc/munin/munin-node.conf');
 print $config-&gt;{fqdn}, "\n";</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>instance</b></dt> 
<dd> <pre> $config = Munin::Node::Config-&gt;instance();
    </pre> <p>Returns the singleton instance of this class.</p> </dd> 
<dt><b>reinitialize</b></dt> 
<dd> <pre> $config-&gt;reinitialize();
    </pre> <p>Deletes all configuration variables</p>  <pre> $config-&gt;reinitialize(\%variables);
    </pre> <p>Deletes all configuration variables and reinitializes the object with values from \%variables.</p> </dd> 
<dt><b>parse_config_from_file</b></dt> 
<dd> <pre>  $config-&gt;parse_config_from_file($filename);
    </pre> <p>Parses the munin node configuration from a file. Dies if the file fails the paranoia checks.</p> </dd> 
<dt><b>parse_config</b></dt> 
<dd> <pre> $config-&gt;parse_config($io_handle);
    </pre> <p>Parses the munin node configuration from a filehandle.</p> </dd> 
<dt><b>process_plugin_configuration_files</b></dt> 
<dd> <pre> $config-&gt;process_plugin_configuration_files();
    </pre> <p>Parses all unignored files in the plugin configuration folder.</p> </dd> 
<dt><b>parse_plugin_config_file</b></dt> 
<dd> <pre> $config-&gt;parse_plugin_config_file($file);
    </pre> <p>Parses the plugin configuration in $file.</p> </dd> 
<dt><b>parse_plugin_config</b></dt> 
<dd> <pre> $config-&gt;parse_plugin_config($io_handle);
    </pre> <p>Parses the plugin configuration from an IO::Handle.</p> </dd> 
<dt><b>apply_wildcards</b></dt> 
<dd> <pre> $config-&gt;apply_wildcards();
    </pre> <p>Applies the contents of any wildcard plugin configuration sections to matching plugins.</p> <p>See &lt;http://munin-monitoring.org/wiki/Priority_and_inheritance&gt;</p> </dd>
</dl>
