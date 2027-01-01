---
title: "jose-jws-sig(1)"
name: "jose-jws-sig"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jws-sig/"
description: "jose-jws-sig – Signs a payload using one or more JWKs"
---

<p>jose-jws-sig – Signs a payload using one or more JWKs</p> <h2>SYNOPSIS</h2>
<pre><code>jose jws sig [-i JWS] [-I PAY] [-s SIG] -k JWK [-o JWS] [-O PAY] [-c]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jws sig</b> command signs a payload using one or more JWKs. The payload can be provided either in its decoded form (<b>-I</b>) or embedded in an existing JWS (<b>-i</b>).</p>
<p>A detached JWS can be created by specifying the <b>-O</b> option. In this case, the decoded payload will be written to the output specified and will not be included in the JWS.</p>
<p>If only one key is used (<b>-k</b>), the resulting JWS may be output in JWS Compact Serialization by using the <b>-c</b> option.</p>
<p>This command uses a template based approach for constructing a JWS. You can specify templates of the JWS itself (<b>-i</b>) or for the JWS Signature Object (<b>-r</b>). Attributes specified in either of these templates will appear unmodified in the output. One exception to this rule is that the JWS Protected Header should be specified in its decoded form in the JWS Signature Object template. This command will automatically encode it as part of the encryption process.</p>
<p>If you specify a JOSE Header Parameter (via either the <b>-i</b> or <b>-r</b> options) that affects the construction of the JWE, this command will attempt to behave according to this parameter as if it were configuration. Currently, <b>jose</b> will modify its behavior for the &quot;alg&quot; JOSE Header Parameter (see RFC 7515 Section 4.1.1).</p>
<p>However, it is not necessary to provide any templates: <b>jose jwe enc</b> will automatically fill in the &quot;alg&quot; parameter by inferring the correct algorithm from the provided input JWKs. Therefore, the <b>-i</b> and <b>-r</b> options should generally be used for providing extended JWE metadata.</p>
<p>It is possible to specify an existing JWS as the JWS template input (<b>-i</b>). This allows the addition of new signatures to an existing JWS.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWS template from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWS template from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=- : Read JWS template from standard input</p>

<p>•<b>-I</b> <i>FILE</i>, <b>--detached</b>=<i>FILE</i> : Read decoded payload from FILE</p>

<p>•<b>-I</b> -, <b>--detached</b>=- : Read decoded payload from standard input</p>

<p>•<b>-s</b> <i>JSON</i>, <b>--signature</b>=<i>JSON</i> : Parse JWS signature template from JSON</p>

<p>•<b>-s</b> <i>FILE</i>, <b>--signature</b>=<i>FILE</i> : Read JWS signature template from FILE</p>

<p>•<b>-s</b> -, <b>--signature</b>=- : Read JWS signature template standard input</p>

<p>•<b>-k</b> <i>FILE</i>, <b>--key</b>=<i>FILE</i> : Read JWK(Set) from FILE</p>

<p>•<b>-k</b> -, <b>--key</b>=- : Read JWK(Set) from standard input</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write JWS to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write JWS to stdout (default)</p>

<p>•<b>-O</b> <i>FILE</i>, <b>--detach</b>=<i>FILE</i> : Detach payload and decode to FILE</p>

<p>•<b>-O</b> -, <b>--detach</b>=- : Detach payload and decode to standard output</p>

<p>•<b>-c</b>, <b>--compact</b> : Output JWS using compact serialization</p> <h2>EXAMPLES</h2>
<p>Sign data with a symmetric key using JWE JSON Serialization:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;HS256&quot;}' -o key.jwk
$ jose jws sig -I msg.txt -k key.jwk -o msg.jws</pre> <p>Sign data using detached JWE Compact Serialization:</p>
 <pre>$ jose jws sig -I msg.txt -k key.jwk -O /dev/null -c -o msg.jws</pre> <p>Sign with two keys:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;ES256&quot;}' -o ec.jwk
$ jose jwk gen -i '{&quot;alg&quot;:&quot;RS256&quot;}' -o rsa.jwk
$ jose jws sig -I msg.txt -k ec.jwk -k rsa.jwk -o msg.jws</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-jws-sig</b><i>(1)</i><b> &lt;jose-jws-sig.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-ver</b><i>(1)</i><b> &lt;jose-jws-ver.1.adoc&gt;</b></p>
