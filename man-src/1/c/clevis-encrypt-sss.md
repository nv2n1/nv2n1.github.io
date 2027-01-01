---
title: "clevis-encrypt-sss(1)"
name: "clevis-encrypt-sss"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-encrypt-sss/"
description: "clevis-encrypt-sss – Encrypts using a Shamir's Secret Sharing policy"
---

<p>clevis-encrypt-sss – Encrypts using a Shamir's Secret Sharing policy</p> <h2>SYNOPSIS</h2>
<pre><code>clevis encrypt sss CONFIG [-y] &lt; PT &gt; JWE</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis encrypt sss</b> command encrypts using a Shamir’s Secret Sharing policy. Its only argument is the JSON configuration object.</p>
<p>Shamir’s Secret Sharing (SSS) provides a way to mix pins together to create sophisticated unlocking and high availability policies. SSS is a thresholding scheme. It creates a key and divides it into a number of pieces. Each piece is encrypted using another pin (possibly even SSS recursively). Additionally, you define the threshold <b>t</b>. If at least <b>t</b> pieces can be decrypted, then the encryption key can be recovered and decryption can succeed.</p>
<p>For example, let’s create a high-availability setup using Tang:</p>
 <pre>$ cfg='{&quot;t&quot;:1,&quot;pins&quot;:{&quot;tang&quot;:[{&quot;url&quot;:...},{&quot;url&quot;:...}]}}'
$ clevis encrypt sss &quot;$cfg&quot; &lt; PT &gt; JWE</pre> <p>In this policy, we are declaring that we have a threshold of 1, but that there are multiple key fragments encrypted using different Tang servers. Since our threshold is 1, so long as any of the Tang servers are available, decryption will succeed. As always, decryption is simply:</p>
 <pre>$ clevis decrypt &lt; JWE &gt; PT</pre> <h2>CONFIG</h2>
<p>This command uses the following configuration properties:</p>

<p>•<b>t</b> (integer) : Number of pins required for decryption (REQUIRED)</p>

<p>•<b>pins</b> (object) : Pins used for encrypting fragments (REQUIRED)</p>
<p>The format of the <b>pins</b> property is as follows:</p>
 <pre>{PIN:CFG,...} OR {PIN:[CFG,CFG,...],...}</pre> <p>When the list version of the format is used, multiple pins of that type will receive key fragments.</p> <h2>OPTIONS</h2>
<p>•<b>-y</b> : Automatically answer yes for all questions. For the <i>tang</i> pin, it will skip the advertisement trust check, which can be useful in automated deployments:</p> <pre>$ cfg='{&quot;t&quot;:1,&quot;pins&quot;:{&quot;tang&quot;:[{&quot;url&quot;:...},{&quot;url&quot;:...}]}}'
$ clevis encrypt sss &quot;$cfg&quot; -y &lt; PT &gt; JWE</pre> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-encrypt-tang</b><i>(1)</i><b> &lt;clevis-encrypt-tang.1.adoc&gt;,</b> <b></b><i></i><b>clevis-decrypt</b><i>(1)</i><b> &lt;clevis-decrypt.1.adoc&gt;</b></p>
