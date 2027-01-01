---
title: "clevis(1)"
name: "clevis"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis/"
description: "clevis – Automated decryption policy framework"
---

<p>clevis – Automated decryption policy framework</p> <h2>SYNOPSIS</h2>
<pre><code>clevis COMMAND [OPTIONS]</code></pre><h2>OVERVIEW</h2>
<p>Clevis is a framework for automated decryption policy. It allows you to define a policy at encryption time that must be satisfied for the data to decrypt. Once this policy is met, the data is decrypted.</p>
<p>Clevis is pluggable. Our plugins are called pins. The job of a pin is to take a policy as its first argument and plaintext on standard input and to encrypt the data so that it can be automatically decrypted if the policy is met. Lets walk through an example.</p> <h2>TANG BINDING</h2>
<p>Clevis provides support for the Tang network binding server. Tang provides a stateless, lightweight alternative to escrows. Encrypting data using the Tang pin works much like our HTTP pin above:</p>
 <pre>$ clevis encrypt tang '{&quot;url&quot;:&quot;http://tang.srv&quot;}' &lt; PT &gt; JWE
The advertisement contains the following signing keys:</pre>  <pre>_OsIk0T-E2l6qjfdDiwVmidoZjA</pre>  <pre>Do you wish to trust these keys? [ynYN] y</pre> <p>As you can see above, Tang utilizes a trust-on-first-use workflow. Alternatively, Tang can perform entirely offline encryption if you pre-share the server advertisement. Decryption, too works like our first example:</p>
 <pre>$ clevis decrypt &lt; JWE &gt; PT</pre> <p>For more information, see <i></i><b>clevis-encrypt-tang</b><i>(1)</i><b> &lt;clevis-encrypt-tang.1.adoc&gt;.</b></p> <h2>TPM2 BINDING</h2>
<p>Clevis provides support to encrypt a key in a Trusted Platform Module 2.0 (TPM2) chip. The cryptographically-strong, random key used for encryption is encrypted using the TPM2 chip, and then at decryption time is decrypted using the TPM2 to allow clevis to decrypt the secret stored in the JWE.</p>
<p>Encrypting data using the tpm2 pin works the same than the pins mentioned above:</p>
 <pre>$ clevis encrypt tpm2 '{}' &lt; PT &gt; JWE</pre> <p>The pin has reasonable defaults for its configuration, but a different hierarchy, hash, and key algorithms can be chosen if the defaults used are not suitable.</p>
<p>Decryption also works similar to other pins, only the JWE needs to be provided:</p>
 <pre>$ clevis decrypt &lt; JWE &gt; PT</pre> <p>Note that like other pins no configuration is used for decryption, this is due clevis storing the public and private keys to unseal the TPM2 encrypted object in the JWE so clevis can fetch that information from there.</p>
<p>For more information see <i></i><b>clevis-encrypt-tpm2</b><i>(1)</i><b> &lt;clevis-encrypt-tpm2.1.adoc&gt;.</b></p> <h2>SHAMIR’S SECRET SHARING</h2>
<p>Clevis provides a way to mix pins together to create sophisticated unlocking and high availability policies. This is accomplished by using an algorithm called Shamir’s Secret Sharing (SSS).</p>
<p>SSS is a thresholding scheme. It creates a key and divides it into a number of pieces. Each piece is encrypted using another pin (possibly even SSS recursively). Additionally, you define the threshold <b>t</b>. If at least <b>t</b> pieces can be decrypted, then the encryption key can be recovered and decryption can succeed.</p>
<p>For example, let’s create a high-availability setup using Tang:</p>
 <pre>$ cfg='{&quot;t&quot;:1,&quot;pins&quot;:{&quot;tang&quot;:[{&quot;url&quot;:...},{&quot;url&quot;:...}]}}'
$ clevis encrypt sss &quot;$cfg&quot; &lt; PT &gt; JWE</pre> <p>In this policy, we are declaring that we have a threshold of 1, but that there are multiple key fragments encrypted using different Tang servers. Since our threshold is 1, so long as any of the Tang servers are available, decryption will succeed. As always, decryption is simply:</p>
 <pre>$ clevis decrypt &lt; JWE &gt; PT</pre> <p>For more information, see <i></i><b>clevis-encrypt-tang</b><i>(1)</i><b> &lt;clevis-encrypt-tang.1.adoc&gt;.</b></p> <h2>LUKS BINDING</h2>
<p>Clevis can be used to bind an existing LUKS volume to its automation policy. This is accomplished with a simple command:</p>
 <pre>$ clevis luks bind -d /dev/sda tang '{&quot;url&quot;:...}'</pre> <p>This command performs four steps:</p>

<p>1.Creates a new key with the same entropy as the LUKS master key — maximum entropy bits is 256.</p>

<p>2.Encrypts the new key with Clevis.</p>

<p>3.Stores the Clevis JWE in the LUKS header.</p>

<p>4.Enables the new key for use with LUKS.</p>
<p>This disk can now be unlocked with your existing password as well as with the Clevis policy. Clevis provides two unlockers for LUKS volumes. First, we provide integration with Dracut to automatically unlock your root volume during early boot. Second, we provide integration with UDisks2 to automatically unlock your removable media in your desktop session.</p>
<p>For more information, see <i></i><b>clevis-luks-bind</b><i>(1)</i><b> &lt;clevis-luks-bind.1.adoc&gt;.</b></p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-encrypt-tang</b><i>(1)</i><b> &lt;clevis-encrypt-tang.1.adoc&gt;,</b> <b></b><i></i><b>clevis-encrypt-tpm2</b><i>(1)</i><b> &lt;clevis-encrypt-tpm2.1.adoc&gt;,</b> <b></b><i></i><b>clevis-encrypt-sss</b><i>(1)</i><b> &lt;clevis-encrypt-sss.1.adoc&gt;,</b> <b></b><i></i><b>clevis-luks-bind</b><i>(1)</i><b> &lt;clevis-luks-bind.1.adoc&gt;,</b> <b></b><i></i><b>clevis-decrypt</b><i>(1)</i><b> &lt;clevis-decrypt.1.adoc&gt;</b></p>
