---
title: "jigdo-mirror(1)"
name: "jigdo-mirror"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jigdo-mirror/"
description: "jigdo-mirror – Maintain a mirror of images offered with jigdo"
---

<p>jigdo-mirror – Maintain a mirror of images offered with jigdo</p> <h2>SYNOPSIS</h2>
<pre><code>jigdo-mirror [ config-file ]</code></pre><h2>DESCRIPTION</h2>
<p>See <b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1) for an introduction to Jigsaw Download.</p>
<p><b>jigdo-mirror</b> is a script intended for people who want to offer direct HTTP or FTP downloads of files for which only the jigdo and template files are available.</p>
<p>As the first step of using <b>jigdo-mirror</b>, you need to set up normal HTTP/FTP/rsync mirroring both of the `<i>.jigdo</i>'/`<i>.template</i>' files and of the parts that are needed for the reconstruction of the images. For example, in the case that you want to mirror Debian CD images with <b>jigdo-mirror</b>, you need a mirror of the `<i>.jigdo</i>'/`<i>.template</i>' files and a Debian mirror on the local machine.</p>
<p>At regular intervals (preferably immediately after the normal mirroring has finished), schedule a run of <b>jigdo-mirror</b>. It will search through a given directory for any `<i>.jigdo</i>' files and attempt to create all images offered by each file.</p>
<p>The script requires you to set a number of variables - please refer to the start of <i>/usr/bin/jigdo-mirror</i> for a description of each of them. Since <i>/usr/bin/jigdo-mirror</i> will be overwritten whenever you upgrade <b>jigdo-mirror</b>, it is highly recommended <b>not</b> to change the settings directly in this script. Instead, personal settings should be saved in a file called <i>.jigdo-mirror</i> in your home directory, or in a different file whose name is then passed to the script as its first (and only) command line argument.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1), <b><a href="/docs/linux/man/1-jigdo-lite/">jigdo-lite</a></b>(1)</p>
<p>CD images for Debian Linux can be downloaded with jigdo &lt;URL:http://www.debian.org/CD/jigdo-cd/&gt;.</p> <h2>AUTHOR</h2>
<p>Jigsaw Download &lt;URL:http://atterer.org/jigdo/&gt; was written by Richard Atterer &lt;jigdo atterer.org&gt;, to make downloading of CD ROM images for the Debian Linux distribution more convenient.</p>
