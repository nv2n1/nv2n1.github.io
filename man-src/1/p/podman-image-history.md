---
title: "podman-image-history(1)"
name: "podman-image-history"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-history/"
description: "podman-history – Show the history of an image"
---

<p>podman-history – Show the history of an image</p>
 <h2>SYNOPSIS</h2>
<p>podman history [options] image[:tag|@digest]</p><p>podman image history [options] image[:tag|@digest]</p><h2>DESCRIPTION</h2>
<p><b>podman history</b> displays the history of an image by printing out information about each layer used in the image. The information printed out for each layer include Created (time and date), Created By, Size, and Comment. The output can be truncated or not using the <b>--no-trunc</b> flag. If the <b>--human</b> flag is set, the time of creation and size are printed out in a human readable format. The <b>--quiet</b> flag displays the ID of the image only when set and the <b>--format</b> flag is used to print the information using the Go template provided by the user.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>=<i>format</i></h3>
<p>Alter the output for a format like 'json' or a Go template.</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Comment</td> <td>Comment for the layer</td> </tr> <tr> <td>.Created</td> <td>if --human, time elapsed since creation, otherwise time stamp of creation</td> </tr> <tr> <td>.CreatedAt</td> <td>Time when the image layer was created</td> </tr> <tr> <td>.CreatedBy</td> <td>Command used to create the layer</td> </tr> <tr> <td>.CreatedSince</td> <td>Elapsed time since the image layer was created</td> </tr> <tr> <td>.ID</td> <td>Image ID</td> </tr> <tr> <td>.Size</td> <td>Size of layer on disk</td> </tr> <tr> <td>.Tags</td> <td>Image tags</td> </tr>
</table>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--human</b>, <b>-H</b></h3>
<p>Display sizes and dates in human readable format (default <i>true</i>).</p>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the output (default <i>false</i>).</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Print the numeric IDs only (default <i>false</i>).</p>
 <h2>EXAMPLES</h2>
<p>Show the history of the specified image:</p>

<pre>$ podman history debian
ID              CREATED       CREATED BY                                      SIZE       COMMENT
b676ca55e4f2c   9 weeks ago   /bin/sh -c #(nop) CMD [&quot;bash&quot;]                  0 B
&lt;missing&gt;       9 weeks ago   /bin/sh -c #(nop) ADD file:ebba725fb97cea4...   45.14 MB
</pre>

<p>Show the history of the specified image without truncating content and using raw data:</p>

<pre>$ podman history --no-trunc=true --human=false debian
ID              CREATED                CREATED BY                                      SIZE       COMMENT
b676ca55e4f2c   2017-07-24T16:52:55Z   /bin/sh -c #(nop) CMD [&quot;bash&quot;]                  0
&lt;missing&gt;       2017-07-24T16:52:54Z   /bin/sh -c #(nop) ADD file:ebba725fb97cea4...   45142935
</pre>

<p>Show the formatted history of the specified image:</p>

<pre>$ podman history --format &quot;{{.ID}} {{.Created}}&quot; debian
b676ca55e4f2c   9 weeks ago
&lt;missing&gt;       9 weeks ago
</pre>

<p>Show the history in JSON format for the specified image:</p>

<pre>$ podman history --format json debian
[
    {
	&quot;id&quot;: &quot;b676ca55e4f2c0ce53d0636438c5372d3efeb5ae99b676fa5a5d1581bad46060&quot;,
	&quot;created&quot;: &quot;2017-07-24T16:52:55.195062314Z&quot;,
	&quot;createdBy&quot;: &quot;/bin/sh -c #(nop)  CMD [\&quot;bash\&quot;]&quot;,
	&quot;size&quot;: 0,
	&quot;comment&quot;: &quot;&quot;
    },
    {
	&quot;id&quot;: &quot;b676ca55e4f2c0ce53d0636438c5372d3efeb5ae99b676fa5a5d1581bad46060&quot;,
	&quot;created&quot;: &quot;2017-07-24T16:52:54.898893387Z&quot;,
	&quot;createdBy&quot;: &quot;/bin/sh -c #(nop) ADD file:ebba725fb97cea45d0b1b35ccc8144e766fcfc9a78530465c23b0c4674b14042 in / &quot;,
	&quot;size&quot;: 45142935,
	&quot;comment&quot;: &quot;&quot;
    }
]
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2017, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
