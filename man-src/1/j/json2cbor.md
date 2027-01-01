---
title: "json2cbor(1)"
name: "json2cbor"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json2cbor/"
description: "json2cbor – convert JSON formatted text to CBOR"
---

<p><b>json2cbor</b> - convert JSON formatted text to CBOR</p> <h2>SYNOPSIS</h2>
<pre><code>json2cbor test.json &gt; test.cbor</code></pre><h2>DESCRIPTION</h2>
<p><b>json2cbor</b> output a CBOR data stream for an input set of files. The files <br/> can either consist of a single JSON item, or an <br/> <a href="https://tools.ietf.org/html/rfc7464"><i>RFC 7464</i></a> encoded JSON text series. <br/> In the latter case, each JSON item starts with the byte &quot;1e&quot; (hex), &quot;30&quot; (dec), <br/> otherwise known as &quot;Record Separator&quot; (RS), and finishes with a newline.</p>
<p>An example sequence:</p> <pre>␞{&quot;d&quot;:&quot;2014-09-22T21:58:35.270Z&quot;,&quot;value&quot;:6}␤
␞{&quot;d&quot;:&quot;2014-09-22T21:59:15.117Z&quot;,&quot;value&quot;:12}␤</pre> <p>You can generate a sequence like this from a newline-separated JSON file like <br/> this:</p> <pre>sed -e s/^/\x1e/g [FILE]</pre> <p>(note: your shell might need $'' around the sed pattern to work. I'll look <br/> for a more shell-inspecific way of encdoding this later.)</p>
<p>The reason I'm making you go through this pain is that more of your JSON items <br/> have newlines embedded in them than you think. Ideally, you would write <br/> your files out using RFC 7464, and you'd also get some of the benefits of <br/> that format, including:</p>
 <ul> <li>Detect a truncated file due to a process dying in the middle of writing <br/> your data.</li> <li>Recovery while parsing from such a truncated file that was later appended to.</li> <li>Detect when multiple processes are writing to the same file in an <br/> uncoordinated way.</li> <li>Maintain newlines in your JSON. They'll sneak in there anyway.  </li>
</ul> <h2>OPTIONS</h2>
<p><b>-</b>: read from stdin instead of a file. This is the default.</p>
<p><b>-c, --canonical</b>: Canonical output</p>
<p><b>-x, --hex</b>: output a hex-encoded version of the CBOR data, instead of the native <br/> CBOR data</p>
<p><b>-V, --version</b>: print the node-cbor version and exit</p>
<p><b>-h, --help</b>: print some help text and exit</p> <h2>SEE ALSO</h2> <ul> <li><a href="https://github.com/hildjj/node-cbor"><i>node-cbor</i></a></li> <li><a href="https://www.rfc-editor.org/rfc/rfc8949.html"><i>RFC 8949</i></a>  </li>
</ul>
