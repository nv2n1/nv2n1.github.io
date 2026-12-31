---

title: "gfstat(1)"
name: "gfstat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfstat/"
description: "gfstat – display file or directory status"
---

<p>gfstat – display file or directory status</p> <h2>SYNOPSIS</h2>
<pre><code>gfstat [options] path...</code></pre><h2>DESCRIPTION</h2>
<p><b>gfstat</b> displays information about the specified files or directories in the Gfarm filesystem.</p> <h2>OPTIONS</h2>
<p><b>-M</b></p>
<p>displays metadata server information as well.</p>
<p><b>-c</b></p>
<p>displays only the number of file replicas.</p>
<p><b>-l</b></p>
<p>does not follow symbolic links, but show the link information itself.</p>
<p><b>-r</b></p>
<p>shows file size and time of the file data instead of the metadata. This option is useful to know the file size during the file creation.</p>
<p><b>-h</b> <i>host</i></p>
<p>specifies the location of the file replica. This option is only effective with the -r option.</p>
<p><b>-?</b></p>
<p>displays a list of command options.</p>
