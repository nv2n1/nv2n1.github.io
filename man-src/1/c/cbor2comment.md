---
title: "cbor2comment(1)"
name: "cbor2comment"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbor2comment/"
description: "cbor2comment – convert CBOR wire protocol to commented version"
---

<p><b>cbor2comment</b> - convert CBOR wire protocol to commented version</p> <h2>SYNOPSIS</h2>
<pre><code>cbor2comment test.cbor &gt; test.txt</code></pre><h2>DESCRIPTION</h2>
<p><b>cbor2comment</b> creates a commented version of an input bytestream. For <br/> example, if the input contained the two bytes (in hex) <b>61 61</b>, the output <br/> would be:</p> <pre>  61                -- String, length: 1
    61              -- &quot;a&quot;
0x6161</pre> <h2>OPTIONS</h2>
<p><b>-</b>: read from stdin instead of a file. This is the default.</p>
<p><b>-t NUM, --tabsize NUM</b>: the number of 2-space tab indents to move the '--' to the right. <br/> Eventually, this will be replaced with an algorithm that takes two passes <br/> over the input.</p>
<p><b>-x [string]</b>: read the input from the hex-encoded string on the command line</p>
<p><b>-V, --version</b>: print the node-cbor version and exit</p>
<p><b>-h, --help</b>: print some help text and exit</p> <h2>TODO</h2> <ul> <li><b>cbor2comment</b> is not built for execution speed or reuse.</li> <li>Make 2 passes over the input.</li> <li>Move the summary hex output to the beginning.  </li>
</ul> <h2>SEE ALSO</h2> <ul> <li><a href="https://github.com/hildjj/node-cbor"><i>node-cbor</i></a></li> <li><a href="https://www.rfc-editor.org/rfc/rfc8949.html"><i>RFC 8949</i></a>  </li>
</ul>
