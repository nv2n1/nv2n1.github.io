---

title: "modhex(1)"
name: "modhex"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modhex/"
description: "modhex – convert data to/from modhex encoding"
---

<p>modhex – convert data to/from modhex encoding</p> <h2>SYNOPSIS</h2>
<pre><code>modhex [-d] [-h] DATA</code></pre><h2>DESCRIPTION</h2>
<p>Encode/decode modhex data <i>DATA</i> to binary and hex.</p> <h2>OPTIONS</h2>
<p>The string DATA is the data to convert.</p>
<p><b>-d</b></p>
<p>Decode data (the default is to encode data).</p>
<p><b>-h</b></p>
<p>Use hex encoding for all non-modhex data.</p> <h2>EXAMPLES</h2>
<p>ModHex encode ASCII-string &quot;test&quot;:</p>
 <pre>modhex test</pre> <p>Decode ModHex data &quot;ifhgieif&quot; into ASCII string:</p>
 <pre>modhex -d ifhgieif</pre> <p>ModHex encode hex-encoded data &quot;b565716f&quot;:</p>
 <pre>modhex -h b565716f</pre> <p>Decode ModHex data &quot;nghgibhv&quot; and print hex-encode data:</p>
 <pre>modhex -d -h nghgibhv</pre> <h2>SEE ALSO</h2>
<p>YubiKeys can be obtained from Yubico: http://www.yubico.com/</p>
