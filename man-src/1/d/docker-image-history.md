---

title: "docker-image-history(1)"
name: "docker-image-history"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-image-history/"
description: "docker-image-history – Show the history of an image"
---

<p>docker-image-history – Show the history of an image</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker image history [OPTIONS] IMAGE</code></pre><h2>DESCRIPTION</h2>
<p>Show the history of when and how an image was created.</p>

 <h2>EXAMPLES</h2>
<pre>$ docker history fedora
IMAGE          CREATED          CREATED BY                                      SIZE                COMMENT
105182bb5e8b   5 days ago       /bin/sh -c #(nop) ADD file:71356d2ad59aa3119d   372.7 MB
73bd853d2ea5   13 days ago      /bin/sh -c #(nop) MAINTAINER Lokesh Mandvekar   0 B
511136ea3c5a   10 months ago                                                    0 B                 Imported from -
</pre>
 <h2>Display comments in the image history</h2>
<p>The <b>docker commit</b> command has a <b>-m</b> flag for adding comments to the image. These comments will be displayed in the image history.</p>

<pre>$ sudo docker history docker:scm
IMAGE               CREATED             CREATED BY                                      SIZE                COMMENT
2ac9d1098bf1        3 months ago        /bin/bash                                       241.4 MB            Added Apache to Fedora base image
88b42ffd1f7c        5 months ago        /bin/sh -c #(nop) ADD file:1fd8d7f9f6557cafc7   373.7 MB            
c69cab00d6ef        5 months ago        /bin/sh -c #(nop) MAINTAINER Lokesh Mandvekar   0 B                 
511136ea3c5a        19 months ago                                                       0 B                 Imported from -
</pre>
 <h3>Format the output</h3>
<p>The formatting option (<b>--format</b>) will pretty-prints history output using a Go template.</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Placeholder</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>.ID</b></td> <td>Image ID</td> </tr> <tr> <td><b>.CreatedSince</b></td> <td>Elapsed time since the image was created if <b>--human=true</b>, otherwise timestamp of when image was created</td> </tr> <tr> <td><b>.CreatedAt</b></td> <td>Timestamp of when image was created</td> </tr> <tr> <td><b>.CreatedBy</b></td> <td>Command that was used to create the image</td> </tr> <tr> <td><b>.Size</b></td> <td>Image disk size</td> </tr> <tr> <td><b>.Comment</b></td> <td>Comment for image</td> </tr>
</table>

<p>When using the <b>--format</b> option, the <b>history</b> command will either output the data exactly as the template declares or, when using the <b>table</b> directive, will include column headers as well.</p>

<p>The following example uses a template without headers and outputs the <b>ID</b> and <b>CreatedSince</b> entries separated by a colon for all images:</p>

<pre>$ docker images --format &quot;{{.ID}}: {{.CreatedSince}} ago&quot;
cc1b61406712: 2 weeks ago
&lt;missing&gt;: 2 weeks ago
&lt;missing&gt;: 2 weeks ago
&lt;missing&gt;: 2 weeks ago
&lt;missing&gt;: 2 weeks ago
&lt;missing&gt;: 3 weeks ago
&lt;missing&gt;: 3 weeks ago
&lt;missing&gt;: 3 weeks ago
</pre>

 <h2>OPTIONS</h2>
<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>-H</b>, <b>--human</b>[=true] 	Print sizes and dates in human readable format</p>

<p><b>--no-trunc</b>[=false] 	Don't truncate output</p>

<p><b>--platform</b>=&quot;&quot; 	Show history for the given platform. Formatted as &quot;os[/arch[/variant]]&quot; (e.g., &quot;linux/amd64&quot;)</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only show image IDs</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-image/">docker-image</a>(1)</b></p>
