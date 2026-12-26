---

title: "git-http-fetch(1)"
name: "git-http-fetch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-http-fetch/"
description: "git-http-fetch – Download from a remote Git repository via HTTP"
---

<p>git-http-fetch – Download from a remote Git repository via HTTP</p> <h2>SYNOPSIS</h2>
<pre><code>git http-fetch [-c] [-t] [-a] [-d] [-v] [-w &lt;filename&gt;] [--recover] [--stdin | --packfile=&lt;hash&gt; | &lt;commit&gt;] &lt;URL&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Downloads a remote Git repository via HTTP.</p>
<p>This command always gets all objects. Historically, there were three options <b>-a</b>, <b>-c</b> and <b>-t</b> for choosing which objects to download. They are now silently ignored.</p> <h2>OPTIONS</h2>
<p>commit-id</p>
<p>Either the hash or the filename under [URL]/refs/ to pull.</p>
<p>-a, -c, -t</p>
<p>These options are ignored for historical reasons.</p>
<p>-v</p>
<p>Report what is downloaded.</p>
<p>-w &lt;filename&gt;</p>
<p>Writes the commit-id into the specified filename under $GIT_DIR/refs/&lt;filename&gt; on the local end after the transfer is complete.</p>
<p>--stdin</p>
<p>Instead of a commit id on the command line (which is not expected in this case), <i>git http-fetch</i> expects lines on stdin in the format</p> <pre>&lt;commit-id&gt;['\t'&lt;filename-as-in--w&gt;]</pre> <p>--packfile=&lt;hash&gt;</p>
<p>For internal use only. Instead of a commit id on the command line (which is not expected in this case), <i>git http-fetch</i> fetches the packfile directly at the given URL and uses index-pack to generate corresponding .idx and .keep files. The hash is used to determine the name of the temporary file and is arbitrary. The output of index-pack is printed to stdout. Requires --index-pack-args.</p>
<p>--index-pack-args=&lt;args&gt;</p>
<p>For internal use only. The command to run on the contents of the downloaded pack. Arguments are URL-encoded separated by spaces.</p>
<p>--recover</p>
<p>Verify that everything reachable from target is fetched. Used after an earlier fetch is interrupted.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
