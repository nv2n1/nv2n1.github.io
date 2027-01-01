---
title: "clevis-encrypt-tang(1)"
name: "clevis-encrypt-tang"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-encrypt-tang/"
description: "clevis-encrypt-tang – Encrypts using a Tang binding server policy"
---

<p>clevis-encrypt-tang – Encrypts using a Tang binding server policy</p> <h2>SYNOPSIS</h2>
<pre><code>clevis encrypt tang CONFIG [-y] &lt; PT &gt; JWE</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis encrypt tang</b> command encrypts using a Tang binding server policy. Its only argument is the JSON configuration object.</p>
<p>Clevis provides support for the Tang network binding server. Tang provides a stateless, lightweight alternative to escrows. Encrypting data using the Tang pin works like this:</p>
 <pre>$ clevis encrypt tang '{&quot;url&quot;:&quot;http://tang.srv&quot;}' &lt; PT &gt; JWE
The advertisement contains the following signing keys:</pre>  <pre>_OsIk0T-E2l6qjfdDiwVmidoZjA</pre>  <pre>Do you wish to trust these keys? [ynYN] y</pre> <p>To decrypt the data, just pass it to the <b>clevis decrypt</b> command:</p>
 <pre>$ clevis decrypt &lt; JWE &gt; PT</pre> <p>As you can see above, Tang utilizes a trust-on-first-use workflow. If you already know the thumbprint of a trusted key, you can specify it in the configuration at encryption time:</p>
 <pre>$ cfg='{&quot;url&quot;:&quot;http://tang.srv&quot;,&quot;thp&quot;:&quot;_OsIk0T-E2l6qjfdDiwVmidoZjA&quot;}'
$ clevis encrypt tang &quot;$cfg&quot; &lt; PT &gt; JWE</pre> <p>Obtaining the thumbprint of a trusted signing key is easy. If you have access to the Tang server, simply execute:</p>
 <pre>$ tang-show-keys &lt;PORT&gt;</pre> <p>where &lt;PORT&gt; is the port that the Tang server is listening on.</p>
<p>If <b>tang-show-keys</b> is not available, but you have access to the Tang server’s database directory, you can execute this instead:</p>
 <pre>$ jose jwk thp -i $DBDIR/$SIG.jwk</pre> <p>Tang can also perform entirely offline encryption if you pre-share the server advertisement. You can fetch the advertisement with a simple command (just be careful your network isn’t compromised!):</p>
 <pre>$ curl -f $URL/adv &gt; adv.jws</pre> <p>Once you have the advertisement file, just provide it:</p>
 <pre>$ clevis encrypt tang '{&quot;url&quot;:...,&quot;adv&quot;:&quot;adv.jws&quot;}' &lt; PT &gt; JWE</pre> <h2>CONFIG</h2>
<p>This command uses the following configuration properties:</p>

<p>•<b>url</b> (string) : The base URL of the Tang server (REQUIRED)</p>

<p>•<b>thp</b> (string) : The thumbprint of a trusted signing key</p>

<p>•<b>adv</b> (string) : A filename containing a trusted advertisement</p>

<p>•<b>adv</b> (object) : A trusted advertisement (raw JSON)</p> <h2>OPTIONS</h2>
<p>•<b>-y</b> : Automatically answer yes for all questions. Use this option for skipping the advertisement trust check. This can be useful in automated deployments:</p> <pre>$ clevis encrypt tang '{&quot;url&quot;:...}' -y &lt; PT &gt; JWE</pre> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-decrypt</b><i>(1)</i><b> &lt;clevis-decrypt.1.adoc&gt;</b></p>
