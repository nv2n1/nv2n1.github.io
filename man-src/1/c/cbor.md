---
title: "cbor(1)"
name: "cbor"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbor/"
description: "cbor – Batteries-included CBOR Read, Edit, Print Loop"
---

<p><b>cbor</b> - Batteries-included CBOR Read, Edit, Print Loop</p> <h2>SYNOPSIS</h2>
<pre><code># cbor
cbor [VERSION] (javascript output from typing 0x00)
cbor&gt; ...
^D</code></pre><h2>DESCRIPTION</h2>
<p><b>cbor</b> is a version of the Node Read, Edit, Print Loop <br/> ( <a href="https://nodejs.org/api/repl.html"><i>REPL</i></a> ). In this REPL:</p>
 <ul> <li>most interactive results output are followed by their CBOR representation</li> <li>input that starts with <b>0x</b>, <b>'</b>, <b>&quot;</b>, or<b>`</b>and is followed only by <br/> hex digits is taken as a hex-encoded binary string, decoded, and displayed <br/> in a format based on the <b>--type</b> option</li> <li>the following are already imported and in-scope of the REPL:</li>
</ul> <ul> <li>the <b>cbor</b> package</li> <li>the <b>nofilter</b> package (as <b>NoFilter</b>)</li> <li>all of the properties and functions of the cbor package (e.g. <b>encode</b>, <b>decode</b>)</li> <li>Promises are automatically awaited, their results printed, and their results <br/> going into the <b>_</b> variable rather than the promise itself  </li>
</ul>  <p>Note that by default this command shares its history with the main Node REPL, <br/> in the file <b>~/.node_repl_history</b>. If you want to modify that, set the <br/> <b>NODE_REPL_HISTORY</b> environment variable to the name of a file, or <b>''</b> to <br/> disable history.</p> <h2>OPTIONS</h2>
<p><b>-V, --version</b>: output the version number</p>
<p><b>-c, --color</b>: Force color output even if stdout is not a TTY</p>
<p><b>-t, --type &lt;type&gt;</b>: Output type (one of: javascript, diagnose, comment) (default: &quot;javascript&quot;)</p>
<p><b>-h, --help</b>: display help for</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>All of the normal environment variables from Node apply. In particular:</p>
<p><b>NODE_REPL_HISTORY</b>: When a valid path is given, persistent REPL history will <br/> be saved to the specified file rather than <b>.node_repl_history</b> in the user's <br/> home directory. Setting this value to <b>''</b> (an empty string) will disable <br/> persistent REPL history. Whitespace will be trimmed from the value. On Windows <br/> platforms environment variables with empty values are invalid so set this <br/> variable to one or more spaces to disable persistent REPL history.</p>
<p><b>NODE_REPL_HISTORY_SIZE</b>: Controls how many lines of history will be <br/> persisted if history is available. Must be a positive number. Default: 1000.</p>
<p><b>NODE_REPL_MODE</b>: May be either 'sloppy' or 'strict'. Default: 'sloppy', which <br/> will allow non-strict mode code to be run.</p> <h2>SEE ALSO</h2> <ul> <li><a href="https://github.com/hildjj/node-cbor/"><i>node-cbor</i></a></li> <li><a href="https://www.rfc-editor.org/rfc/rfc8949.html"><i>RFC 8949</i></a>  </li>
</ul>
