---

title: "jigdo-lite(1)"
name: "jigdo-lite"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jigdo-lite/"
description: "jigdo-lite – Download jigdo files using wget"
---

<p>jigdo-lite – Download jigdo files using wget</p> <h2>SYNOPSIS</h2>
<pre><code>jigdo-lite [ URL ]</code></pre><h2>DESCRIPTION</h2>
<p>See <b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1) for an introduction to Jigsaw Download.</p>
<p>Given the URL of a `<i>.jigdo</i>' file, <b>jigdo-lite</b> downloads the large file (e.g. a CD image) that has been made available through that URL. <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) is used to download the necessary pieces of administrative data (contained in the `<i>.jigdo</i>' file and a corresponding `<i>.template</i>' file) as well as the many pieces that the large file is made from. The <b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1) utility is used to reconstruct the large file from the pieces.</p>
<p>`<i>.jigdo</i>' files that contain references to Debian mirrors are treated specially: When such a file is recognized, you are asked to select one mirror out of a list of all Debian mirrors.</p>
<p>If <b>URL</b> is not given on the command line, the script prompts for a location to download the `<i>.jigdo</i>' file from. The following command line options are recognized:</p>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Output short summary of command syntax.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Output version number.</dd> 
<dt><b>--scan </b><i>FILES</i><b></b></dt> 
<dd>Do not ask for &quot;Files to scan&quot;, use this path.</dd> 
<dt><b>--noask</b></dt> 
<dd>Do not ask any questions, instead behave as if the user had pressed Return at all prompts. This can be useful when running <b>jigdo-lite</b> from cron jobs or in other non-interactive environments.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1), <b>jigdo-mirror</b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) (or `<b>info wget</b>')</p>
<p>CD images for Debian Linux can be downloaded with jigdo &lt;URL:http://www.debian.org/CD/jigdo-cd/&gt;.</p> <h2>AUTHOR</h2>
<p>Jigsaw Download &lt;URL:http://atterer.org/jigdo/&gt; was written by Richard Atterer &lt;jigdo atterer.org&gt;, to make downloading of CD ROM images for the Debian Linux distribution more convenient.</p>
