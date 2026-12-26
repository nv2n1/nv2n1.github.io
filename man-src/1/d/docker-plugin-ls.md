---

title: "docker-plugin-ls(1)"
name: "docker-plugin-ls"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-plugin-ls/"
description: "docker-plugin-ls – List plugins"
---

<p>docker-plugin-ls – List plugins</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker plugin ls [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Lists all the plugins that are currently installed. You can install plugins using the <b>docker plugin install</b> command. You can also filter using the <b>-f</b> or <b>--filter</b> flag.</p>
 <h2>Filters</h2>
<p>Filter output based on these conditions: <br/> - enabled=(true|false) - plugins that are enabled or not <br/> - capability= - filters plugins based on capabilities (currently <b>volumedriver</b>, <b>networkdriver</b>, <b>ipamdriver</b>, or <b>authz</b>)</p>
 <h2>Format</h2>
<p>Format the output using the given Go template. <br/> Valid placeholders: <br/> .ID - Plugin ID. <br/> .Name - Plugin Name. <br/> .Description - Plugin description. <br/> .Enabled - Whether plugin is enabled or not.</p>

  <h2>Display all plugins</h2>
<pre>$ docker plugin ls
ID                  NAME                                    DESCRIPTION                         ENABLED
869080b57404        tiborvass/sample-volume-plugin:latest   A sample volume plugin for Docker   true
141bf6c02ddd        vieux/sshfs:latest                      sshFS plugin for Docker             false
</pre>
 <h2>Display plugins with their ID and names</h2>
<pre>$ docker plugin ls --format &quot;{{.ID}}: {{.Name}}&quot;
869080b57404: tiborvass/sample-volume-plugin:latest
</pre>
 <h2>Display plugins in JSON format</h2>
<pre>$ docker plugin ls --format json
{&quot;Description&quot;:&quot;A sample volume plugin for Docker&quot;,&quot;Enabled&quot;:true,&quot;ID&quot;:&quot;2788a2da7e12&quot;,&quot;Name&quot;:&quot;tiborvass/sample-volume-plugin:latest&quot;,&quot;PluginReference&quot;:&quot;docker.io/tiborvass/sample-volume-plugin:latest&quot;}
</pre>
 <h2>Display enabled plugins</h2>
<pre>$ docker plugin ls --filter enabled=true
ID                  NAME                                    DESCRIPTION                         ENABLED
869080b57404        tiborvass/sample-volume-plugin:latest   A sample volume plugin for Docker   true
</pre>
 <h2>Display plugins with <b>volumedriver</b> capability</h2>
<pre>$ docker plugin ls --filter capability=volumedriver --format &quot;table {{.ID}}\t{{.Name}}&quot;
ID                  Name
869080b57404        tiborvass/sample-volume-plugin:latest
</pre>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--filter</b>= 	Provide filter values (e.g. &quot;enabled=true&quot;)</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--no-trunc</b>[=false] 	Don't truncate output</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only display plugin IDs</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-plugin/">docker-plugin</a>(1)</b></p>
