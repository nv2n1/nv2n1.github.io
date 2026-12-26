---

title: "docker-container-stats(1)"
name: "docker-container-stats"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-stats/"
description: "docker-container-stats – Display a live stream of container(s) resource usage statistics"
---

<p>docker-container-stats – Display a live stream of container(s) resource usage statistics</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container stats [OPTIONS] [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>Display a live stream of one or more containers' resource usage statistics</p>

 <h2>Format</h2>
<p>Format the output using the given Go template. <br/> Valid placeholders: <br/> .Container - Container name or ID. <br/> .Name - Container name. <br/> .ID - Container ID. <br/> .CPUPerc - CPU percentage. <br/> .MemUsage - Memory usage. <br/> .NetIO - Network IO. <br/> .BlockIO - Block IO. <br/> .MemPerc - Memory percentage (Not available on Windows). <br/> .PIDs - Number of PIDs (Not available on Windows).</p>

 <h2>EXAMPLES</h2>
<p>Running <b>docker container stats</b> on all running containers.</p>

<pre>$ docker container stats
CONTAINER           CPU %               MEM USAGE / LIMIT     MEM %               NET I/O             BLOCK I/O
1285939c1fd3        0.07%               796 KiB / 64 MiB        1.21%               788 B / 648 B       3.568 MB / 512 KB
9c76f7834ae2        0.07%               2.746 MiB / 64 MiB      4.29%               1.266 KB / 648 B    12.4 MB / 0 B
d1ea048f04e4        0.03%               4.583 MiB / 64 MiB      6.30%               2.854 KB / 648 B    27.7 MB / 0 B
</pre>

<p>Running <b>docker container stats</b> on multiple containers by name and id.</p>

<pre>$ docker container stats fervent_panini 5acfcb1b4fd1
CONTAINER           CPU %               MEM USAGE/LIMIT     MEM %               NET I/O
5acfcb1b4fd1        0.00%               115.2 MiB/1.045 GiB   11.03%              1.422 kB/648 B
fervent_panini      0.02%               11.08 MiB/1.045 GiB   1.06%               648 B/648 B
</pre>

<p>Running <b>docker container stats</b> with customized format on all (Running and Stopped) containers.</p>

<pre>$ docker container stats --all --format &quot;table {{.ID}}\t{{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}&quot;
CONTAINER ID                                                       NAME                     CPU %               MEM USAGE / LIMIT
c9dfa83f0317f87637d5b7e67aa4223337d947215c5a9947e697e4f7d3e0f834   ecstatic_noether         0.00%               56KiB / 15.57GiB
8f92d01cf3b29b4f5fca4cd33d907e05def7af5a3684711b20a2369d211ec67f   stoic_goodall            0.07%               32.86MiB / 15.57GiB
38dd23dba00f307d53d040c1d18a91361bbdcccbf592315927d56cf13d8b7343   drunk_visvesvaraya       0.00%               0B / 0B
5a8b07ec4cc52823f3cbfdb964018623c1ba307bce2c057ccdbde5f4f6990833   big_heisenberg           0.00%               0B / 0B
</pre>

<p><b>drunk_visvesvaraya</b> and <b>big_heisenberg</b> are stopped containers in the above example.</p>

<p>Running <b>docker container stats</b> in JSON format.</p>

<pre>$ docker container stats --format json
{&quot;BlockIO&quot;:&quot;43.9MB / 0B&quot;,&quot;CPUPerc&quot;:&quot;0.00%&quot;,&quot;Container&quot;:&quot;14c505d03da8&quot;,&quot;ID&quot;:&quot;14c505d03da8&quot;,&quot;MemPerc&quot;:&quot;0.21%&quot;,&quot;MemUsage&quot;:&quot;4.242MiB / 1.944GiB&quot;,&quot;Name&quot;:&quot;registry&quot;,&quot;NetIO&quot;:&quot;4.17kB / 0B&quot;,&quot;PIDs&quot;:&quot;13&quot;}
</pre>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	Show all containers (default shows just running)</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--no-stream</b>[=false] 	Disable streaming stats and only pull the first result</p>

<p><b>--no-trunc</b>[=false] 	Do not truncate output</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
