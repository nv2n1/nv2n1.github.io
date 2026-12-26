---

title: "docker-search(1)"
name: "docker-search"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-search/"
description: "docker-search – Search Docker Hub for images"
---

<p>docker-search – Search Docker Hub for images</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker search [OPTIONS] TERM</code></pre><h2>DESCRIPTION</h2>
<p>Search Docker Hub for images that match the specified <b>TERM</b>. The table of images returned displays the name, description (truncated by default), number of stars awarded, whether the image is official, and whether it is automated.</p>
 <h2>Filter</h2>
<p>Filter output based on these conditions: <br/> - stars= <br/> - is-automated=(true|false) (deprecated) <br/> - is-official=(true|false)</p>

  <h2>Search Docker Hub for ranked images</h2>
<p>Search a registry for the term 'fedora' and only display those images ranked 3 or higher:</p>

<pre>$ docker search --filter=stars=3 fedora
NAME      DESCRIPTION                        STARS     OFFICIAL
fedora    Official Docker builds of Fedora   1150      [OK]
</pre>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--filter</b>= 	Filter output based on conditions provided</p>

<p><b>--format</b>=&quot;&quot; 	Pretty-print search using a Go template</p>

<p><b>--limit</b>=0 	Max number of search results</p>

<p><b>--no-trunc</b>[=false] 	Don't truncate output</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
