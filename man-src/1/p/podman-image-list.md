---
title: "podman-image-list(1)"
name: "podman-image-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-list/"
description: "podman-images – List images in local storage"
---

<p>podman-images – List images in local storage</p>
 <h2>SYNOPSIS</h2>
<p>podman images [options] [image]</p><p>podman image list [options] [image]</p><p>podman image ls [options] [image]</p><h2>DESCRIPTION</h2>
<p>Displays locally stored images, their names, and their IDs.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Show all images (by default filter out the intermediate image layers). The default is false.</p>
 <h3><b>--digests</b></h3>
<p>Show image digests</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Provide filter values.</p>

<p>The <i>filters</i> argument format is of <b>key=value</b> or <b>key!=value</b>. If there is more than one <i>filter</i>, then pass multiple OPTIONS: <b>--filter</b> <i>foo=bar</i> <b>--filter</b> <i>bif=baz</i>.</p>

<p>Supported filters:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Filter</b></td> <td><b>Description</b></td> </tr> <tr> <td>id</td> <td>Filter by image ID.</td> </tr> <tr> <td>before</td> <td>Filter by images created before the given IMAGE (name or tag).</td> </tr> <tr> <td>containers</td> <td>Filter by images with a running container.</td> </tr> <tr> <td>dangling</td> <td>Filter by dangling (unused) images.</td> </tr> <tr> <td>digest</td> <td>Filter by digest.</td> </tr> <tr> <td>intermediate</td> <td>Filter by images that are dangling and have no children</td> </tr> <tr> <td>label</td> <td>Filter by images with (or without, in the case of label!=[...] is used) the specified labels.</td> </tr> <tr> <td>manifest</td> <td>Filter by images that are manifest lists.</td> </tr> <tr> <td>readonly</td> <td>Filter by read-only or read/write images.</td> </tr> <tr> <td>reference</td> <td>Filter by image name.</td> </tr> <tr> <td>after/since</td> <td>Filter by images created after the given IMAGE (name or tag).</td> </tr> <tr> <td>until</td> <td>Filter by images created until the given duration or time.</td> </tr>
</table>

<p>The <b>id</b> <i>filter</i> accepts the image ID string.</p>

<p>The <b>before</b> <i>filter</i> accepts formats: <b>&lt;image-name&gt;[:&lt;tag&gt;]</b>, <b>&lt;image id&gt;</b> or <b>&lt;image@digest&gt;</b>.</p>

<p>The <b>containers</b> <i>filter</i> shows images that have a running container based on that image.</p>

<p>The <b>dangling</b> <i>filter</i> shows images that are taking up disk space and serve no purpose. Dangling image is a file system layer that was used in a previous build of an image and is no longer referenced by any image. They are denoted with the <b>&lt;none&gt;</b> tag, consume disk space and serve no active purpose.</p>

<p>The <b>digest</b> <i>filter</i> accepts the image digest string.</p>

<p>The <b>intermediate</b> <i>filter</i> shows images that are dangling and have no children.</p>

<p>The <b>label</b> <i>filter</i> accepts two formats. One is the <b>label</b>=<i>key</i> or <b>label</b>=<i>key</i>=<i>value</i>, which shows images with the specified labels. The other format is the <b>label!</b>=<i>key</i> or <b>label!</b>=<i>key</i>=<i>value</i>, which shows images without the specified labels.</p>

<p>The <b>readonly</b> <i>filter</i> accepts <b>true</b> or <b>false</b>.</p>

<p>The <b>reference</b> <i>filter</i> accepts regex expressions like <b>image:.*-alpine</b>.</p>

<p>The <b>after/since</b> <i>filter</i> accepts formats: <b>&lt;image-name&gt;[:&lt;tag&gt;]</b>, <b>&lt;image id&gt;</b> or <b>&lt;image@digest&gt;</b>.</p>

<p>The <b>until</b> <i>filter</i> shows images created before the given date/time. The <b>&lt;timestamp&gt;</b> can be Unix timestamps, date formatted timestamps (e.g. <b>2020-12-31</b>, <b>2021-01-01T10:00:00</b>), or Go duration strings (e.g. <b>10m</b>, <b>1h30m</b>).</p>

<p>The <b>label</b> <i>filter</i> accepts two formats. One is the <b>label</b>=<i>key</i> or <b>label</b>=<i>key</i>=<i>value</i>, which shows images with the specified labels. The other format is the <b>label!</b>=<i>key</i> or <b>label!</b>=<i>key</i>=<i>value</i>, which shows images without the specified labels.</p>

<p>The <b>manifest</b> <i>filter</i> shows images that are manifest lists.</p>

<p>The <b>readonly</b> <i>filter</i> shows, as a default, both read-only and read/write images. Read-only images can be configured by modifying the <b>additionalimagestores</b> in the <b>/etc/containers/storage.conf</b> file.</p>

<p>The <b>reference</b> <i>filter</i> accepts the pattern of an image reference <b>&lt;image-name&gt;[:&lt;tag&gt;]</b>.</p>

<p>The <b>after</b> or <b>since</b> <i>filter</i> accepts formats: <b>&lt;image-name&gt;[:&lt;tag&gt;]</b>, <b>&lt;image id&gt;</b> or <b>&lt;image@digest&gt;</b>.</p>

<p>The <b>until</b> <i>filter</i> accepts formats: golang duration, RFC3339 time, or a Unix timestamp and shows all images that are created until that time.</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Change the default output format. This can be of a supported type like 'json' or a Go template. Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Containers</td> <td>Number of containers using this image</td> </tr> <tr> <td>.Created</td> <td>Elapsed time since the image was created</td> </tr> <tr> <td>.CreatedAt</td> <td>Time when the image was created, YYYY-MM-DD HH:MM:SS +nnnn</td> </tr> <tr> <td>.CreatedSince</td> <td>Same as .Created</td> </tr> <tr> <td>.CreatedTime</td> <td>Same as .CreatedAt</td> </tr> <tr> <td>.Dangling</td> <td>Same as .IsDangling</td> </tr> <tr> <td>.Digest</td> <td>Image digest</td> </tr> <tr> <td>.History</td> <td>History of the image layer</td> </tr> <tr> <td>.ID</td> <td>Image ID (truncated)</td> </tr> <tr> <td>.Id</td> <td>Image ID (full SHA)</td> </tr> <tr> <td>.IsDangling</td> <td>Is image dangling? (true/false)</td> </tr> <tr> <td>.IsReadOnly</td> <td>Is unage read-only? (true/false)</td> </tr> <tr> <td>.Labels ...</td> <td>map[] of labels</td> </tr> <tr> <td>.Names</td> <td>Image FQIN</td> </tr> <tr> <td>.ParentId</td> <td>Full SHA of parent image ID, or null (string)</td> </tr> <tr> <td>.ReadOnly</td> <td>Same as .IsReadOnly</td> </tr> <tr> <td>.RepoDigests</td> <td>map[] of zero or more repo/name@sha256:SHA strings</td> </tr> <tr> <td>.Repository</td> <td>Image repository</td> </tr> <tr> <td>.RepoTags</td> <td>map[] of zero or more FQIN strings for this image</td> </tr> <tr> <td>.SharedSize</td> <td>Always seems to be 0</td> </tr> <tr> <td>.Size</td> <td>Size of layer on disk (human-friendly string)</td> </tr> <tr> <td>.Tag</td> <td>Image tag</td> </tr> <tr> <td>.VirtualSize</td> <td>Size of layer on disk (bytes)</td> </tr>
</table>
 <h3><b>--history</b></h3>
<p>Display the history of image names. If an image gets re-tagged or untagged, then the image name history gets prepended (latest image first). This is especially useful when undoing a tag operation or an image does not contain any name because it has been untagged.</p>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the output (default <i>false</i>).</p>
 <h3><b>--noheading</b>, <b>-n</b></h3>
<p>Omit the table headings from the listing.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Lists only the image IDs.</p>
 <h3><b>--sort</b>=<i>sort</i></h3>
<p>Sort by <i>created</i>, <i>id</i>, <i>repository</i>, <i>size</i> or <i>tag</i> (default: <b>created</b>) When sorting by <i>repository</i> it also sorts by the <i>tag</i> as second criteria to provide a stable output.</p>
 <h2>EXAMPLES</h2>
<p>List all non-dangling images in local storage:</p>

<pre>$ podman images
REPOSITORY                         TAG         IMAGE ID      CREATED       SIZE
quay.io/podman/stable              latest      e0b7dabc3352  22 hours ago  331 MB
docker.io/library/alpine           latest      9c6f07244728  5 days ago    5.83 MB
registry.fedoraproject.org/fedora  latest      2ecb6df95994  3 weeks ago   169 MB
quay.io/libpod/testimage           20220615    f26aa69bb3f3  2 months ago  8.4 MB
</pre>

<p>List all images matching the specified name:</p>

<pre>$ podman images stable
REPOSITORY             TAG         IMAGE ID      CREATED       SIZE
quay.io/podman/stable  latest      e0b7dabc3352  22 hours ago  331 MB
</pre>

<p>List image ids of all images in containers storage:</p>

<pre># podman image ls --quiet
e3d42bcaf643
ebb91b73692b
4526339ae51c
</pre>

<p>List all images without showing the headers:</p>

<pre># podman images --noheading
docker.io/kubernetes/pause                   latest   e3d42bcaf643   3 years ago   251 kB
&lt;none&gt;                                       &lt;none&gt;   ebb91b73692b   4 weeks ago   27.2 MB
docker.io/library/ubuntu                     latest   4526339ae51c   6 weeks ago   126 MB
</pre>

<p>List all images without truncating output:</p>

<pre># podman image list --no-trunc
REPOSITORY                                   TAG      IMAGE ID                                                                  CREATED       SIZE
docker.io/kubernetes/pause                   latest   sha256:e3d42bcaf643097dd1bb0385658ae8cbe100a80f773555c44690d22c25d16b27   3 years ago   251 kB
&lt;none&gt;                                       &lt;none&gt;   sha256:ebb91b73692bd27890685846412ae338d13552165eacf7fcd5f139bfa9c2d6d9   4 weeks ago   27.2 MB
docker.io/library/ubuntu                     latest   sha256:4526339ae51c3cdc97956a7a961c193c39dfc6bd9733b0d762a36c6881b5583a   6 weeks ago   126 MB
</pre>

<p>List all image content with the formatted content:</p>

<pre># podman images --format &quot;table {{.ID}} {{.Repository}} {{.Tag}}&quot;
IMAGE ID       REPOSITORY                                   TAG
e3d42bcaf643   docker.io/kubernetes/pause                   latest
ebb91b73692b   &lt;none&gt;                                       &lt;none&gt;
4526339ae51c   docker.io/library/ubuntu                     latest
</pre>

<p>List any image that is not tagged with a name (dangling):</p>

<pre># podman images --filter dangling=true
REPOSITORY   TAG      IMAGE ID       CREATED       SIZE
&lt;none&gt;       &lt;none&gt;   ebb91b73692b   4 weeks ago   27.2 MB
</pre>

<p>List all images in JSON format:</p>

<pre># podman images --format json
[
    {
	&quot;id&quot;: &quot;e3d42bcaf643097dd1bb0385658ae8cbe100a80f773555c44690d22c25d16b27&quot;,
	&quot;names&quot;: [
	    &quot;docker.io/kubernetes/pause:latest&quot;
	],
	&quot;digest&quot;: &quot;sha256:0aecf73ff86844324847883f2e916d3f6984c5fae3c2f23e91d66f549fe7d423&quot;,
	&quot;created&quot;: &quot;2014-07-19T07:02:32.267701596Z&quot;,
	&quot;size&quot;: 250665
    },
    {
	&quot;id&quot;: &quot;ebb91b73692bd27890685846412ae338d13552165eacf7fcd5f139bfa9c2d6d9&quot;,
	&quot;names&quot;: [
	    &quot;\u003cnone\u003e&quot;
	],
	&quot;digest&quot;: &quot;sha256:ba7e4091d27e8114a205003ca6a768905c3395d961624a2c78873d9526461032&quot;,
	&quot;created&quot;: &quot;2017-10-26T03:07:22.796184288Z&quot;,
	&quot;size&quot;: 27170520
    },
    {
	&quot;id&quot;: &quot;4526339ae51c3cdc97956a7a961c193c39dfc6bd9733b0d762a36c6881b5583a&quot;,
	&quot;names&quot;: [
	    &quot;docker.io/library/ubuntu:latest&quot;
	],
	&quot;digest&quot;: &quot;sha256:193f7734ddd68e0fb24ba9af8c2b673aecb0227b026871f8e932dab45add7753&quot;,
	&quot;created&quot;: &quot;2017-10-10T20:59:05.10196344Z&quot;,
	&quot;size&quot;: 126085200
    }
]
</pre>

<p>List all images sorted by the specified column:</p>

<pre># podman images --sort repository
REPOSITORY                                   TAG      IMAGE ID       CREATED       SIZE
&lt;none&gt;                                      &lt;none&gt;   2460217d76fc   About a minute ago   4.41 MB
docker.io/library/alpine                    latest   3fd9065eaf02   5 months ago         4.41 MB
localhost/myapp                             latest   b2e0ad03474a   About a minute ago   4.41 MB
registry.access.redhat.com/rhel7            latest   7a840db7f020   2 weeks ago          211 MB
registry.fedoraproject.org/fedora           27       801894bc0e43   6 weeks ago          246 MB
</pre>

<p>Show the difference between listed images in use versus all images, including dangling images:</p>

<pre># podman images
REPOSITORY                 TAG      IMAGE ID       CREATED         SIZE
localhost/test             latest   18f0c080cd72   4 seconds ago   4.42 MB
docker.io/library/alpine   latest   3fd9065eaf02   5 months ago    4.41 MB
# podman images -a
REPOSITORY                 TAG      IMAGE ID       CREATED         SIZE
localhost/test             latest   18f0c080cd72   6 seconds ago   4.42 MB
&lt;none&gt;                     &lt;none&gt;   270e70dc54c0   7 seconds ago   4.42 MB
&lt;none&gt;                     &lt;none&gt;   4ed6fbe43414   8 seconds ago   4.41 MB
&lt;none&gt;                     &lt;none&gt;   6b0df8e71508   8 seconds ago   4.41 MB
docker.io/library/alpine   latest   3fd9065eaf02   5 months ago    4.41 MB
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>containers-storage.conf(5)</b></p>
 <h3>Troubleshooting</h3>
<p>See podman-troubleshooting(7) for solutions to common issues.</p>
 <h2>HISTORY</h2>
<p>March 2017, Originally compiled by Dan Walsh <b>&lt;dwalsh@redhat.com&gt;</b></p>
