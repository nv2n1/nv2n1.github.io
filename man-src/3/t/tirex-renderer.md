---
title: "Tirex::Renderer(3)"
name: "tirex-renderer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-renderer/"
description: "Tirex::Renderer – A Tirex renderer config"
---

<p>Tirex::Renderer – A Tirex renderer config</p> <h2>SYNOPSIS</h2>
<pre><code>my $r = Tirex::Renderer-&gt;new( ... );</code></pre><h2>DESCRIPTION</h2>
<p>Tirex can work with several rendering backends such as Mapnik or WMS. A backend can be started with different configurations, for the Mapnik backend you need to configure the font directory for instance. This class defines methods for reading the config files (/etc/tirex/renderer/*.conf) describing the backend configurations and managing those renderers.</p>
<p>See the class Tirex::Backend and its subclasses for the actual code of some backends.</p> <h2>METHODS</h2> <h3>Tirex::Renderer-&gt;read_config_dir($dir)</h3>
<p>Read all renderer configs in given config directory.</p> <h3>Tirex::Renderer-&gt;get('foo')</h3>
<p>Get renderer by name.</p> <h3>Tirex::Renderer-&gt;<b>all()</b>;</h3>
<p>Return sorted (by name) list of all configured renderers.</p> <h3>Tirex::Renderer-&gt;<b>clear()</b>;</h3>
<p>Clear list of renderers.</p> <h3>Tirex::Renderer-&gt;<b>enabled()</b>;</h3>
<p>Return sorted (by name) list of all enabled renderers.</p> <h3>Tirex::Renderer-&gt;new( name =&gt; 'foo', path =&gt; '/path/to/exec', port =&gt; 1234, procs =&gt; 3, ... )</h3>
<p>Create new renderer config.</p>
<p>Every renderer has at least these general options: name, path, port, and procs. Will croak if they are not all present.</p>
<p>In addition it can have zero or more options specific to this renderer.</p>
<p>Will croak if a renderer configuration already exists under the same name.</p> <h3>Tirex::Renderer-&gt;new_from_configfile($filename)</h3>
<p>Create new renderer config from a file.</p>
<p>Croaks if the file does not exist.</p> <h3>$rend-&gt;<b>read_map_config()</b></h3>
<p>Read all map configs for this renderer.</p> <h3>$rend-&gt;<b>get_maps()</b></h3>
<p>Get array of map configs for this renderer.</p> <h3>$rend-&gt;<b>get_config()</b></h3>
<p>Return hash with renderer-specific configuration.</p> <h3>$rend-&gt;<b>get_name()</b>;</h3>
<p>Get name of this renderer.</p> <h3>$rend-&gt;<b>get_debug()</b>;</h3>
<p>Get debug flag of this renderer.</p> <h3>$rend-&gt;<b>get_path()</b>;</h3>
<p>Get path of this renderer.</p> <h3>$rend-&gt;<b>get_port()</b>;</h3>
<p>Get port of this renderer.</p> <h3>$rend-&gt;<b>get_procs()</b>;</h3>
<p>Get procs of this renderer.</p> <h3>$rend-&gt;<b>get_syslog_facility()</b>;</h3>
<p>Get syslog facility of this renderer.</p> <h3>$rend-&gt;<b>is_enabled()</b></h3>
<p>Is this renderer enabled?</p> <h3>$rend-&gt;<b>disable()</b>;</h3>
<p>Disable this renderer.</p> <h3>$rend-&gt;<b>enable()</b>;</h3>
<p>Enable this renderer.</p> <h3>$rend-&gt;<b>to_s()</b>;</h3>
<p>Return human readable description of this renderer.</p> <h3>$rend-&gt;<b>to_hash()</b>;</h3>
<p>Return parameters of this renderer as hash.</p> <h3>Tirex::Renderer-&gt;<b>status()</b>;</h3>
<p>Return status of all configured renderers.</p> <h3>$rend-&gt;add_worker($pid);</h3>
<p>Add process id to list of currently running workers.</p> <h3>$rend-&gt;remove_worker($pid);</h3>
<p>Remove process id from list of currently running workers.</p> <h3>$rend-&gt;<b>num_workers()</b>;</h3>
<p>Return number of currently running workers.</p>
