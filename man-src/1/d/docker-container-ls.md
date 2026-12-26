---

title: "docker-container-ls(1)"
name: "docker-container-ls"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-ls/"
description: "docker-container-ls – List containers"
---

<p>docker-container-ls – List containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container ls [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>List the containers in the local repository. By default this shows only the running containers.</p>
 <h2>Filters</h2>
<p>Filter output based on these conditions: <br/> - ancestor=([:tag]||image@digest ⟨mailto:image@digest⟩) <br/> containers created from an image or a descendant. <br/> - before=(|) <br/> - expose=([/]|/[]) <br/> - exited= an exit code of <br/> - health=(starting|healthy|unhealthy|none) <br/> - id= a container's ID <br/> - isolation=(<b>default</b>|<b>process</b>|<b>hyperv</b>) (Windows daemon only) <br/> - is-task=(true|false) <br/> - label= or label== <br/> - name= a container's name <br/> - network=(|) <br/> - publish=([/]|/[]) <br/> - since=(|) <br/> - status=(created|restarting|removing|running|paused|exited) <br/> - volume=(|)</p>
 <h2>Format</h2>
<p>The formatting option (<b>--format</b>) pretty-prints container output using a Go template.</p>

<p>Valid placeholders for the Go template are listed below: <br/> - .ID - Container ID. <br/> - .Image - Image ID. <br/> - .Command - Quoted command. <br/> - .CreatedAt - Time when the container was created. <br/> - .RunningFor - Elapsed time since the container was started. <br/> - .Ports - Exposed ports. <br/> - .Status - Container status. <br/> - .Size - Container disk size. <br/> - .Names - Container names. <br/> - .Labels - All labels assigned to the container. <br/> - .Label - Value of a specific label for this container. <br/> For example <b>'{{.Label &quot;com.docker.swarm.cpu&quot;}}'</b>. <br/> - .Mounts - Names of the volumes mounted in this container. <br/> - .Networks - Names of the networks attached to this container.</p>

  <h2>Display all containers, including non-running</h2>
<pre>$ docker container ls -a
CONTAINER ID        IMAGE                 COMMAND                CREATED             STATUS      PORTS    NAMES
a87ecb4f327c        ubuntu:24.04          /bin/sh -c #(nop) MA   20 minutes ago      Exit 0               desperate_brattain
01946d9d34d8        busybox               /bin/sh -c #(nop) MA   33 minutes ago      Exit 0               thirsty_bell
c1d3b0166030        acffc0358b9e          /bin/sh -c yum -y up   2 weeks ago         Exit 1               determined_torvalds
41d50ecd2f57        ubuntu:24.04          /bin/sh -c #(nop) MA   2 weeks ago         Exit 0               drunk_pike
</pre>
 <h2>Display only IDs of all containers, including non-running</h2>
<pre>$ docker container ls -a -q
a87ecb4f327c
01946d9d34d8
c1d3b0166030
41d50ecd2f57
</pre>
 <h2>Display only IDs of all containers that have the name <b>determined_torvalds</b></h2>
<pre>$ docker container ls -a -q --filter=name=determined_torvalds
c1d3b0166030
</pre>
 <h2>Display containers with their commands</h2>
<pre>$ docker container ls --format &quot;{{.ID}}: {{.Command}}&quot;
a87ecb4f327c: /bin/sh -c #(nop) MA
01946d9d34d8: /bin/sh -c #(nop) MA
c1d3b0166030: /bin/sh -c yum -y up
41d50ecd2f57: /bin/sh -c #(nop) MA
</pre>
 <h2>Display containers with their labels in a table</h2>
<pre>$ docker container ls --format &quot;table {{.ID}}\t{{.Labels}}&quot;
CONTAINER ID        LABELS
a87ecb4f327c        com.docker.swarm.node=ubuntu,com.docker.swarm.storage=ssd
01946d9d34d8
c1d3b0166030        com.docker.swarm.node=debian,com.docker.swarm.cpu=6
41d50ecd2f57        com.docker.swarm.node=fedora,com.docker.swarm.cpu=3,com.docker.swarm.storage=ssd
</pre>
 <h2>Display containers with their node label in a table</h2>
<pre>$ docker container ls --format 'table {{.ID}}\t{{(.Label &quot;com.docker.swarm.node&quot;)}}'
CONTAINER ID        NODE
a87ecb4f327c        worker-1
01946d9d34d8
c1d3b0166030        worker-1
41d50ecd2f57        worker-2
</pre>
 <h2>Display containers with <b>remote-volume</b> mounted</h2>
<pre>$ docker container ls --filter volume=remote-volume --format &quot;table {{.ID}}\t{{.Mounts}}&quot;
CONTAINER ID        MOUNTS
9c3527ed70ce        remote-volume
</pre>
 <h2>Display containers with a volume mounted in <b>/data</b></h2>
<pre>$ docker container ls --filter volume=/data --format &quot;table {{.ID}}\t{{.Mounts}}&quot;
CONTAINER ID        MOUNTS
9c3527ed70ce        remote-volume
</pre>
 <h2>Display containers that have published port of 80:</h2>
<pre>$ docker ps --filter publish=80
CONTAINER ID        IMAGE               COMMAND             CREATED              STATUS              PORTS                   NAMES
fc7e477723b7        busybox             &quot;top&quot;               About a minute ago   Up About a minute   0.0.0.0:32768-&gt;80/tcp   admiring_roentgen
</pre>
 <h2>Display containers that have exposed TCP port in the range of <b>8000-8080</b>:</h2>
<pre>$ docker ps --filter expose=8000-8080/tcp
CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
9833437217a5        busybox             &quot;top&quot;               21 seconds ago      Up 19 seconds       8080/tcp            dreamy_mccarthy
</pre>
 <h2>Display containers in JSON format:</h2>
<pre>$ docker ps --format json
{&quot;Command&quot;:&quot;\&quot;/docker-entrypoint.…\&quot;&quot;,&quot;CreatedAt&quot;:&quot;2021-03-10 00:15:05 +0100 CET&quot;,&quot;ID&quot;:&quot;a762a2b37a1d&quot;,&quot;Image&quot;:&quot;nginx&quot;,&quot;Labels&quot;:&quot;maintainer=NGINX Docker Maintainers \u003cdocker-maint@nginx.com\u003e&quot;,&quot;LocalVolumes&quot;:&quot;0&quot;,&quot;Mounts&quot;:&quot;&quot;,&quot;Names&quot;:&quot;boring_keldysh&quot;,&quot;Networks&quot;:&quot;bridge&quot;,&quot;Ports&quot;:&quot;80/tcp&quot;,&quot;RunningFor&quot;:&quot;4 seconds ago&quot;,&quot;Size&quot;:&quot;0B&quot;,&quot;State&quot;:&quot;running&quot;,&quot;Status&quot;:&quot;Up 3 seconds&quot;}
</pre>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	Show all containers (default shows just running)</p>

<p><b>-f</b>, <b>--filter</b>= 	Filter output based on conditions provided</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>-n</b>, <b>--last</b>=-1 	Show n last created containers (includes all states)</p>

<p><b>-l</b>, <b>--latest</b>[=false] 	Show the latest created container (includes all states)</p>

<p><b>--no-trunc</b>[=false] 	Don't truncate output</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only display container IDs</p>

<p><b>-s</b>, <b>--size</b>[=false] 	Display total file sizes</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
