---
title: "cbor2diag(1)"
name: "cbor2diag"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbor2diag/"
description: "cbor2diag – convert CBOR wire protocol to diagnostic text"
---

<p><b>cbor2diag</b> - convert CBOR wire protocol to diagnostic text</p> <h2>SYNOPSIS</h2>
<pre><code>cbor2diag test.cbor &gt; test.txt</code></pre><h2>DESCRIPTION</h2>
<p><b>cbor2diag</b> outputs the diagnostic format from RFC 8949 that corresponds to the <br/> CBOR files that were input. For example, the following input:</p> <pre>0xc100
  c1                -- Tag 1 (Date)
    00              -- 0</pre> <p>produces:</p> <pre>1(0)</pre> <h2>OPTIONS</h2>
<p><b>-</b>: read from stdin instead of a file. This is the default.</p>
<p><b>-x [string]</b>: read the input from the hex-encoded string on the command line</p>
<p><b>-V, --version</b>: print the node-cbor version and exit</p>
<p><b>-h, --help</b>: print some help text and exit</p> <h2>SEE ALSO</h2> <ul> <li><a href="https://github.com/hildjj/node-cbor"><i>node-cbor</i></a></li> <li><a href="https://www.rfc-editor.org/rfc/rfc8949.html"><i>RFC 8949</i></a>  </li>
</ul>
