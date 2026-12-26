---

title: "docker-volume-ls(1)"
name: "docker-volume-ls"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-volume-ls/"
description: "docker-volume-ls – List volumes"
---

<p>docker-volume-ls – List volumes</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker volume ls [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Lists all the volumes Docker manages. You can filter using the <b>-f</b> or <b>--filter</b> flag. The filtering format is a <b>key=value</b> pair. To specify more than one filter, pass multiple flags (for example, <b>--filter &quot;foo=bar&quot; --filter &quot;bif=baz&quot;</b>)</p>

<p>The currently supported filters are:</p>
<ul> <li><b>dangling</b> (boolean - <b>true</b> or <b>false</b>, <b>1</b> or <b>0</b>)</li> <li><b>driver</b> (a volume driver's name)</li> <li><b>label</b> (<b>label=&lt;key&gt;</b> or <b>label=&lt;key&gt;=&lt;value&gt;</b>)</li> <li><b>name</b> (a volume's name)   </li>
</ul> <h2>OPTIONS</h2>
<p><b>--cluster</b>[=false] 	Display only cluster volumes, and use cluster volume list formatting</p>

<p><b>-f</b>, <b>--filter</b>= 	Provide filter values (e.g. &quot;dangling=true&quot;)</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only display volume names</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-volume/">docker-volume</a>(1)</b></p>
