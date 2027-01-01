---
title: "clevis-luks-bind(1)"
name: "clevis-luks-bind"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-luks-bind/"
description: "clevis-luks-bind – Bind a LUKS device using the specified policy"
---

<p>clevis-luks-bind – Bind a LUKS device using the specified policy</p> <h2>SYNOPSIS</h2>
<pre><code>clevis luks bind [-f] [-y] -d DEV [-t TKN_ID] [-s SLT] [-k KEY] [-e EXISTING_TOKEN_ID] PIN CFG</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis luks bind</b> command binds a LUKS device using the specified policy. This is accomplished with a simple command:</p>
 <pre>$ clevis luks bind -d /dev/sda tang '{&quot;url&quot;:...}'</pre> <p>This command performs four steps:</p>

<p>1.Creates a new key with the same entropy as the LUKS master key — maximum entropy bits is 256.</p>

<p>2.Encrypts the new key with Clevis.</p>

<p>3.Stores the Clevis JWE in the LUKS header.</p>

<p>4.Enables the new key for use with LUKS.</p>
<p>This disk can now be unlocked with your existing password as well as with the Clevis policy. You will additionally need to enable one or more of the Clevis LUKS unlockers. See <i></i><b>clevis-luks-unlockers</b><i>(7)</i><b> &lt;clevis-luks-unlockers.7.adoc&gt;.</b></p> <h2>OPTIONS</h2>
<p>•<b>-f</b> : Do not prompt for LUKSMeta initialization</p>

<p>•<b>-y</b> : Automatically answer yes for all questions. When using <i>tang</i>, it causes the advertisement trust check to be skipped, which can be useful in automated deployments</p>

<p>•<b>-d</b> <i>DEV</i> : The LUKS device on which to perform binding</p>

<p>•<b>-s</b> <i>SLT</i> : The LUKSMeta slot to use for metadata storage</p>

<p>•<b>-t</b> <i>TKN_ID</i> : The LUKS token ID to use; only available for LUKS2</p>

<p>•<b>-k</b> <i>KEY</i> : Non-interactively read LUKS password from KEY file</p>

<p>•<b>-k</b> - : Non-interactively read LUKS password from standard input</p>

<p>•<b>-e</b> <i>E_TKN_ID</i> : LUKS token ID for existing passphrase; only available for LUKS2. This parameter allows providing a configured token ID in LUKS2 containing the existing passphrase for this device, so that existing passphrase is not prompted by clevis</p> <h2>CAVEATS</h2>
<p>This command does not change the LUKS master key. This implies that if you create a LUKS-encrypted image for use in a Virtual Machine or Cloud environment, all the instances that run this image will share a master key. This is extremely dangerous and should be avoided at all cost.</p>
<p>This is not a limitation of Clevis but a design principle of LUKS. If you wish to have encrypted root volumes in the cloud, you will need to make sure that you perform the OS install method for each instance in the cloud as well. The images cannot be shared without also sharing a master key.</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-unlockers</b><i>(7)</i><b> &lt;clevis-luks-unlockers.7.adoc&gt;,</b> <b></b><i></i><b>clevis-encrypt-tang</b><i>(1)</i><b> &lt;clevis-encrypt-tang.1.adoc&gt;,</b> <b></b><i></i><b>clevis-encrypt-sss</b><i>(1)</i><b> &lt;clevis-encrypt-sss.1.adoc&gt;,</b> <b></b><i></i><b>clevis-decrypt</b><i>(1)</i><b> &lt;clevis-decrypt.1.adoc&gt;</b></p>
