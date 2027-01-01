---
title: "cbor2json(1)"
name: "cbor2json"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbor2json/"
description: "cbor2json – convert CBOR wire protocol to JSON"
---

<p><b>cbor2json</b> - convert CBOR wire protocol to JSON</p> <h2>SYNOPSIS</h2>
<pre><code>cbor2json test.cbor &gt; test.json</code></pre><h2>DESCRIPTION</h2>
<p><b>cbor2json</b> creates a JSON file that mirrors (somewhat) the intent of the input <br/> set of CBOR files. For the subset of CBOR that directly maps to JSON, the <br/> output will seem reasonable. For CBOR inputs that do not map nicely to JSON, <br/> substitutions are made that may or may not match your expectations. For <br/> example, the input:</p> <pre>0xc100
  c1                -- Tag 1 (Date)
    00              -- 0</pre> <p>produces the following output that does not round-trip back to the same CBOR <br/> input:</p> <pre>&quot;1970-01-01T00:00:00.000Z&quot;</pre> <h2>OPTIONS</h2>
<p><b>-</b>: read from stdin instead of a file. This is the default.</p>
<p><b>-x [string]</b>: read the input from the hex-encoded string on the command line</p>
<p><b>-V, --version</b>: print the node-cbor version and exit</p>
<p><b>-h, --help</b>: print some help text and exit</p> <h2>SEE ALSO</h2> <ul> <li><a href="https://github.com/hildjj/node-cbor"><i>node-cbor</i></a></li> <li><a href="https://www.rfc-editor.org/rfc/rfc8949.html"><i>RFC 8949</i></a>  </li>
</ul>
