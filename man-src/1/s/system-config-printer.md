---

title: "system-config-printer(1)"
name: "system-config-printer"
section: "1"
letter: "s"
url: "/docs/linux/man/1-system-config-printer/"
description: "system-config-printer – configure a CUPS server"
---

<p>system-config-printer – configure a CUPS server</p> <h2>SYNOPSIS</h2>
<pre><code>system-config-printer [[--show-jobs printer] | [--debug] | [--help]]</code></pre><h2>DESCRIPTION</h2>
<p><b>system-config-printer</b> configures a CUPS server. It uses the CUPS API (bound to Python with pycups) to do this. The communication with the server is performed using IPP. As a result, it is equally able to configure a remote CUPS server as a local one.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--show-jobs </b><b></b><i>printer</i></p>
<p>Show the named print queue.</p>
<p><b>--debug</b></p>
<p>Enable debugging output.</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Author.</p>
