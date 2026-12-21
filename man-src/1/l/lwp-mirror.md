---

title: "lwp-mirror(1)"
name: "lwp-mirror"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lwp-mirror/"
description: "lwp-mirror – Simple mirror utility"
---

<p>lwp-mirror – Simple mirror utility</p> <h2>SYNOPSIS</h2>
<pre><code> lwp-mirror [-v] [-t timeout] &lt;url&gt; &lt;local file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used to mirror a document from a WWW server. The document is only transferred if the remote copy is newer than the local copy. If the local copy is newer nothing happens.</p>
<p>Use the &quot;-v&quot; option to print the version number of this program.</p>
<p>The timeout value specified with the &quot;-t&quot; option. The timeout value is the time that the program will wait for response from the remote server before it fails. The default unit for the timeout value is seconds. You might append &quot;m&quot; or &quot;h&quot; to the timeout value to make it minutes or hours, respectively.</p>
<p>Because this program is implemented using the LWP library, it only supports the protocols that LWP supports.</p> <h2>SEE ALSO</h2>
<p>lwp-request, LWP</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@aas.no&gt;</p>
