---
title: "jose-jwe-enc(1)"
name: "jose-jwe-enc"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-jwe-enc/"
description: "jose-jwe-enc – Encrypts plaintext using one or more JWK/password"
---

<p>jose-jwe-enc – Encrypts plaintext using one or more JWK/password</p> <h2>SYNOPSIS</h2>
<pre><code>jose jwe enc [-i JWE] -I PT -k JWK [-p] [-r RCP] [-o JWE] [-O CT] [-c]</code></pre><h2>OVERVIEW</h2>
<p>The <b>jose jwe enc</b> command encrypts data using one or more JWK (<b>-k</b>) or password (<b>-p</b>). When specifying more than one JWK or password, decryption will succeed with any one of the provided keys.</p>
<p>A detached JWE can be created by specifying the <b>-O</b> option. In this case, the decoded ciphertext will be written to the output specified and will not be included in the JWE.</p>
<p>If only one key is used (<b>-k</b> or <b>-p</b>), the resulting JWE may be output in JWE Compact Serialization by using the <b>-c</b> option.</p>
<p>This command uses a template based approach for constructing a JWE. You can specify templates of the JWE itself (<b>-i</b>) or for the JWE Recipient Object (<b>-r</b>). Attributes specified in either of these templates will appear unmodified in the output. One exception to this rule is that the JWE Protected Header should be specified in its decoded form in the template. This command will automatically encode it as part of the encryption process.</p>
<p>If you specify a JOSE Header Parameter (via either the <b>-i</b> or <b>-r</b> options) that affects the construction of the JWE, this command will attempt to behave according to this parameter as if it were configuration. For example, specifying the &quot;zip&quot; parameter in the JWE Protected Header will cause the plaintext to be compressed before encryption. Currently, <b>jose</b> will modify its behavior for the &quot;alg&quot;, &quot;enc&quot; and &quot;zip&quot; JOSE Header Parameters (see RFC 7516 Section 4.1.3), as well as the algorithm-specific parameters for the algorithms we support (see RFC 7518 Section 4).</p>
<p>However, it is not necessary to provide any templates: <b>jose jwe enc</b> will automatically fill in the &quot;alg&quot; and &quot;enc&quot; parameters by inferring the correct algorithms from the provided input keys (JWK or password). Therefore, the <b>-i</b> and <b>-r</b> options should generally be used for providing extended JWE metadata.</p> <h2>OPTIONS</h2>
<p>•<b>-i</b> <i>JSON</i>, <b>--input</b>=<i>JSON</i> : Parse JWE from JSON</p>

<p>•<b>-i</b> <i>FILE</i>, <b>--input</b>=<i>FILE</i> : Read JWE from FILE</p>

<p>•<b>-i</b> -, <b>--input</b>=-: Read JWE from standard input</p>

<p>•<b>-I</b> <i>FILE</i>, <b>--detached</b>=<i>FILE</i> : Read decoded ciphertext from FILE</p>

<p>•<b>-I</b> -, <b>--detached</b>=- : Read decoded ciphertext from standard input</p>

<p>•<b>-r</b> <i>FILE</i>, <b>--recipient</b>=<i>FILE</i> : Read JWE recipient template from FILE</p>

<p>•<b>-r</b> -, <b>--recipient</b>=- : Read JWE recipient template from standard input</p>

<p>•<b>-k</b> <i>FILE</i>, <b>--key</b>=<i>FILE</i> : Read JWK(Set) from FILE</p>

<p>•<b>-k</b> -, <b>--key</b>=- : Read JWK(Set) from standard input</p>

<p>•<b>-p</b>, <b>--password</b> : Prompt for an encryption password</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write JWE to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write JWE to stdout (default)</p>

<p>•<b>-O</b> <i>FILE</i>, <b>--detach</b>=<i>FILE</i> : Detach ciphertext and decode to FILE</p>

<p>•<b>-O</b> -, <b>--detach</b>=- : Detach ciphertext and decode to standard output</p>

<p>•<b>-c</b>, <b>--compact</b> : Output JWE using compact serialization</p> <h2>EXAMPLES</h2>
<p>Encrypt data with a symmetric key using JWE JSON Serialization:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;A128GCM&quot;}' -o key.jwk
$ jose jwe enc -I msg.txt -k key.jwk -o msg.jwe</pre> <p>Encrypt data with a password using JWE Compact Serialization:</p>
 <pre>$ jose jwe enc -I msg.txt -p -c -o msg.jwe
Please enter an encryption password:
Please re-enter the previous password:</pre> <p>Compress plaintext before encryption:</p>
 <pre>$ jose jwe enc -i '{&quot;protected&quot;:{&quot;zip&quot;:&quot;DEF&quot;}}' ...</pre> <p>Encrypt with two keys and two passwords:</p>
 <pre>$ jose jwk gen -i '{&quot;alg&quot;:&quot;ECDH-ES+A128KW&quot;}' -o ec.jwk
$ jose jwk gen -i '{&quot;alg&quot;:&quot;RSA1_5&quot;}' -o rsa.jwk
$ jose jwe enc -I msg.txt -p -k ec.jwk -p -k rsa.jwk -o msg.jwe
Please enter a password:
Please re-enter the previous password:
Please enter a password:
Please re-enter the previous password:</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-jwe-dec</b><i>(1)</i><b> &lt;jose-jwe-dec.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-fmt</b><i>(1)</i><b> &lt;jose-jwe-fmt.1.adoc&gt;</b></p>
