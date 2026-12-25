---
title: "gluster-setgfid2path(8)"
name: "gluster-setgfid2path"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gluster-setgfid2path/"
description: "gluster-setgfid2path – Gluster tool to set GFID to Path xattrs"
---

<p>gluster-setgfid2path – Gluster tool to set GFID to Path xattrs</p> <h2>SYNOPSIS</h2>
<pre><code>gluster-setgfid2path file</code></pre><h2>DESCRIPTION</h2>
<p>New feature introduced with Gluster release 3.12, to find full path from GFID. This feature can be enabled using Volume set command <b>gluster volume set</b> <b>&lt;VOLUME&gt; storage.gfid2path enable</b></p>
<p>Once <b>gfid2path</b> feature is enabled, it starts recording the necessary xattrs required for the feature. But it will not add xattrs for the already existing files. This tool provides facility to update the gfid2path xattrs for the given file path.</p>
 <h2>EXAMPLES</h2>
<p>To add xattrs of a single file,</p>
 <pre>gluster-setgfid2path /bricks/b1/hello.txt</pre> <pre></pre>
<p>To set xattr for all the existing files, run the below script on each bricks.</p>
 <pre>BRICK=/bricks/b1
find $BRICK -type d \( -path &quot;${BRICK}/.trashcan&quot; -o -path \
    &quot;${BRICK}/.glusterfs&quot; \) -prune -o -type f \
    -exec gluster-setgfid2path {} \;</pre> <pre></pre> <h2>SEE ALSO</h2>
<pre><b>gluster</b>(8)
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright(c) 2017   Red Hat, Inc.   &lt;http://www.redhat.com&gt;</pre>
