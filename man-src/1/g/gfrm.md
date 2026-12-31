---

title: "gfrm(1)"
name: "gfrm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfrm/"
description: "gfrm – remove Gfarm files, directories, or file replicas"
---

<p>gfrm – remove Gfarm files, directories, or file replicas</p> <h2>SYNOPSIS</h2>
<pre><code>gfrm [-frn] [-h filesystem-node] [-D domain-name] gfarm-URL...</code></pre><h2>DESCRIPTION</h2>
<p><b>gfrm</b> removes each specified file. It does not remove directories unless the <b>-r</b> option is specified.</p>
<p>With the <b>-h</b> or <b>-D</b> option, <b>gfrm</b> removes file replicas on the specified filesystem node(s). A file replica cannot be removed when the number of replicas is less than gfarm.ncopy or gfarm.replicainfo extended attribute.</p> <h2>OPTIONS</h2>
<p><b>-f</b></p>
<p>Ignores no such file or directory error.</p>
<p><b>-n</b></p>
<p>Prints file names to be deleted, but does not delete them.</p>
<p><b>-r</b></p>
<p>Removes all entries under the directories specified by the command-line argument recursively.</p>
<p><b>-h</b> <i>filesystem-node</i></p>
<p>Specifies a filesystem node from which file replicas will be removed.</p>
<p><b>-D</b> <i>domain-name</i></p>
<p>Specifies a domain name of filesystem nodes on which file replicas will be removed.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfncopy</b>(1), <b>gfarm_attr</b>(5)</p>
