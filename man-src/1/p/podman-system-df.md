---
title: "podman-system-df(1)"
name: "podman-system-df"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-df/"
description: "podman-system-df – Show podman disk usage"
---

<p>podman-system-df – Show podman disk usage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system df [options]</code></pre><h2>DESCRIPTION</h2>
<p>Show podman disk usage for images, containers and volumes.</p>

<p>Note: The RECLAIMABLE size that is reported for images can be incorrect. It might report that it can reclaim more than a prune would actually free. This will happen if you are using different images that share some layers.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>=<i>format</i></h3>
<p>Pretty-print images using a Go template or JSON. This flag is not allowed in combination with <b>--verbose</b></p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Active</td> <td>Indicates whether volume is in use</td> </tr> <tr> <td>.RawReclaimable</td> <td>Raw reclaimable size of each Type</td> </tr> <tr> <td>.RawSize</td> <td>Raw size of each type</td> </tr> <tr> <td>.Reclaimable</td> <td>Reclaimable size or each type (human-readable)</td> </tr> <tr> <td>.Size</td> <td>Size of each type (human-readable)</td> </tr> <tr> <td>.Total</td> <td>Total items for each type</td> </tr> <tr> <td>.Type</td> <td>Type of data</td> </tr>
</table>
 <h3><b>--verbose</b>, <b>-v</b></h3>
<p>Show detailed information on space usage</p>
 <h2>EXAMPLE</h2>
<p>Show disk usage:</p>

<pre>$ podman system df
TYPE            TOTAL   ACTIVE   SIZE    RECLAIMABLE
Images          6       2        281MB   168MB (59%)
Containers      3       1        0B      0B (0%)
Local Volumes   1       1        22B     0B (0%)
</pre>

<p>Show disk usage in verbose mode:</p>

<pre>$ podman system df -v
Images space usage:
REPOSITORY                 TAG      IMAGE ID       CREATED       SIZE     SHARED SIZE   UNIQUE SIZE   CONTAINERS
docker.io/library/alpine   latest   5cb3aa00f899   2 weeks ago   5.79MB   0B            5.79MB       5
Containers space usage:
CONTAINER ID    IMAGE   COMMAND       LOCAL VOLUMES   SIZE     CREATED        STATUS       NAMES
073f7e62812d    5cb3    sleep 100     1               0B       20 hours ago   exited       zen_joliot
3f19f5bba242    5cb3    sleep 100     0               5.52kB   22 hours ago   exited       pedantic_archimedes
8cd89bf645cc    5cb3    ls foodir     0               58B      21 hours ago   configured   agitated_hamilton
a1d948a4b61d    5cb3    ls foodir     0               12B      21 hours ago   exited       laughing_wing
eafe3e3c5bb3    5cb3    sleep 10000   0               72B      21 hours ago   exited       priceless_liskov
Local Volumes space usage:
VOLUME NAME   LINKS   SIZE
data          1       0B
</pre>

<p>Show only the total count for each type:</p>

<pre>$ podman system df --format &quot;{{.Type}}\t{{.Total}}&quot;
Images          1
Containers      5
Local Volumes   1
</pre>

<p>Show disk usage in JSON format:</p>

<pre>$ podman system df --format json
[
    {&quot;Type&quot;:&quot;Images&quot;,&quot;Total&quot;:12,&quot;Active&quot;:3,&quot;RawSize&quot;:13491151377,&quot;RawReclaimable&quot;:922956674,&quot;TotalCount&quot;:12,&quot;Size&quot;:&quot;13.49GB&quot;,&quot;Reclaimable&quot;:&quot;923MB (7%)&quot;},
    {&quot;Type&quot;:&quot;Containers&quot;,&quot;Total&quot;:4,&quot;Active&quot;:0,&quot;RawSize&quot;:209266,&quot;RawReclaimable&quot;:209266,&quot;TotalCount&quot;:4,&quot;Size&quot;:&quot;209.3kB&quot;,&quot;Reclaimable&quot;:&quot;209.3kB (100%)&quot;},
    {&quot;Type&quot;:&quot;Local Volumes&quot;,&quot;Total&quot;:6,&quot;Active&quot;:1,&quot;RawSize&quot;:796638905,&quot;RawReclaimable&quot;:47800633,&quot;TotalCount&quot;:6,&quot;Size&quot;:&quot;796.6MB&quot;,&quot;Reclaimable&quot;:&quot;47.8MB (6%)&quot;}
]
</pre>

<p>Show type and size in a custom format:</p>

<pre>$ podman system df --format &quot;{{.Type}}: {{.Size}} ({{.Reclaimable}} reclaimable)&quot;
Images: 13.49GB (923MB (7%) reclaimable)
Containers: 209.3kB (209.3kB (100%) reclaimable)
Local Volumes: 796.6MB (47.8MB (6%) reclaimable)
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b></p>
 <h2>HISTORY</h2>
<p>March 2019, Originally compiled by Qi Wang (qiwan at redhat dot com)</p>
