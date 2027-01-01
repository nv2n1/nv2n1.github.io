---
title: "gfdf(1)"
name: "gfdf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfdf/"
description: "gfdf – display disk free space of Gfarm file system"
---

<p>gfdf – display disk free space of Gfarm file system</p> <h2>SYNOPSIS</h2>
<pre><code>gfdf [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>gfdf</b> displays disk usage and free space of Gfarm file system.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Displays only summary information of the Gfarm file system.</p>
<p><b>-h</b></p>
<p>Displays numbers in human readable format by adding a prefix multiplier symbol like &quot;M&quot; (mega). Since this option uses powers of 1024, &quot;M&quot; means 1,048,576.</p>
<p><b>-H</b></p>
<p>Displays numbers in human readable format by adding a prefix multiplier symbol like &quot;M&quot; (mega). Since this option uses powers of 1000, &quot;M&quot; means 1,000,000.</p>
<p><b>-n</b></p>
<p>Displays hostnames of available Gfarm file system nodes.</p>
<p><b>-r</b></p>
<p>Sort output in the reverse order.</p>
<p><b>-S</b></p>
<p>Sort output in the increasing order of the available disk capacity.</p>
<p><b>-P</b> <i>path</i></p>
<p>Specifies a path name to specify a metadata server instead of the root metadata server. Note that this option is not effective with the -a option.</p>
<p><b>-D</b> <i>domainname</i></p>
<p>Specifies a domain name of filesystem nodes to list the status of disk free space.</p>
<p><b>-R</b></p>
<p>Displays real disk spaces even if some Gfarm file system nodes are readonly. Please see also the following NOTES.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>NOTES</h2>
<p>Filesystem nodes may be changed to a read-only mode by the <b>gfhost</b> command. The read-only filesystem nodes are internally treated as disk full not to create a new file. That is why <b>gfdf</b> shows these read-only filesystem nodes have no available capacity. With the -R option, <b>gfdf</b> shows the real disk usage. The -a option is not affected by this behavior, which shows the real disk usage always.</p> <h2>SEE ALSO</h2>
<p><b>gfhost</b>(1), <b>gfarm2.conf</b>(5)</p>
