---

title: "softhsm2-util(1)"
name: "softhsm2-util"
section: "1"
letter: "s"
url: "/docs/linux/man/1-softhsm2-util/"
description: "softhsm2-util – support tool for libsofthsm2"
---

<p> softhsm2-util &#8211; support tool for libsofthsm2</p>
<h2>SYNOPSIS</h2>
<p> <code>softhsm2-util --show-slots</code> </p>
<p> <code>softhsm2-util --init-token</code> <code>--slot</code> <i>number</i> <code>--label</code> <i>text</i> \<br/>
 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; [<code>--so-pin</code> <i>PIN</i> <code>--pin</code> <i>PIN</i>] </p>
<p> <code>softhsm2-util --import</code> <i>path</i> [<code>--file-pin</code> <i>PIN</i>] <code>--slot</code> <i>number</i> \<br/>
 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; [<code>--pin</code> <i>PIN</i> <code>--no-public-key]</code> <code>--label</code> <i>text</i> <code>--id</code> <i>hex</i></p>
<h2>DESCRIPTION</h2>
<p> <code>softhsm2-util</code> is a support tool mainly for libsofthsm2. It can also be used with other PKCS#11 libraries by using the option <code>--module</code> </p>
<p> Read the sections below to get more information on the libsofthsm2 and PKCS#11. Most applications assumes that the token they want to use is already initialized. It is then up to the user to initialize the PKCS#11 token. This is done by using the PKCS#11 interface, but instead of writing your own tool you can use the <code>softhsm2-util</code> tool. </p>
<p> Keys are usually created directly in the token, but the user may want to use an existing key pair. Keys can be imported to a token by using the PKCS#11 interface, but this tool can also be used if the user has the key pair in a PKCS#8 file. If you need to convert keys from BIND .private-key format over to PKCS#8, one can use <code>softhsm2-keyconv</code>. </p>
<p> The libary <code>libsofthsm2</code>, known as SoftHSM, provides cryptographic functionality by using the PKCS#11 API. It was developed as a part of the OpenDNSSEC project, thus designed to meet the requirements of OpenDNSSEC, but can also work together with other software that want to use the functionality of the PKCS#11 API. </p>
<p> SoftHSM is a software implementation of a generic cryptographic device with a PKCS#11 interface. These devices are often called tokens. Read in the manual <a href="/docs/linux/man/5-softhsm2-conf/">softhsm2.conf</a>(5) on how to create these tokens and how they are added to a slot in SoftHSM. </p>
<p> The <code>PKCS#11</code> API can be used to handle and store cryptographic keys. This interface specifies how to communicate with cryptographic devices such as HSMs (Hardware Security Modules) and smart cards. The purpose of these devices is, among others, to generate cryptographic keys and sign information without revealing private-key material to the outside world. They are often designed to perform well on these specific tasks compared to ordinary processes in a normal computer. </p>
<h2>ACTIONS</h2>
<dl>
<dt><code>--help</code>, <code>-h</code></dt>
<dd> Show the help information.</dd>
<dt><code>--import </code><i>path</i></dt>
<dd> Import a key pair from the given <i>path</i>. The file must be in PKCS#8-format.<br/>
 Use with <code>--file-pin</code>, <code>--slot</code>, <code>--pin</code>, <code>--no-public-key</code>, <code>--label</code>, and <code>--id</code>.</dd>
<dt><code>--init-token</code></dt>
<dd> Initialize the token at a given slot. If the token is already initialized then this command will reinitialize it, thus erasing all the objects in the token. The matching Security Officer (SO) PIN must also be provided when doing reinitialization.<br/>
 Use with <code>--slot</code> or <code>--free</code>, <code>--label</code>, <code>--so-pin</code>, and <code>--pin</code>.</dd></dl>
<dl>
<dt><code>--show-slots</code></dt>
<dd> Display all the available slots and their current status.</dd>
<dt><code>--version</code>, <code>-v</code></dt>
<dd> Show the version info.</dd></dl>
<h2>OPTIONS</h2>
<dl>
<dt><code>--file-pin </code><i>PIN</i></dt>
<dd> The <i>PIN</i> will be used to decrypt the PKCS#8 file. If not given then the PKCS#8 file is assumed to be unencrypted.</dd>
<dt><code>--force </code></dt>
<dd> Use this option to override the warnings and force the given action.</dd>
<dt><code>--free</code></dt>
<dd> Initialize the first free token.</dd>
<dt><code>--id </code><i>hex</i></dt>
<dd> Choose an ID of the key pair. The ID is in hexadecimal with a variable length. Use with <code>--force </code> when importing a key pair if the ID already exists.</dd>
<dt><code>--label </code><i>text</i></dt>
<dd> Defines the <i>label</i> of the object or the token.</dd>
<dt><code>--module </code><i>path</i></dt>
<dd> Use another PKCS#11 library than SoftHSM.</dd>
<dt><code>--no-public-key</code></dt>
<dd> Do not import the public key.</dd>
<dt><code>--pin </code><i>PIN</i></dt>
<dd> The <i>PIN</i> for the normal user.</dd>
<dt><code>--slot </code><i>number</i></dt>
<dd> The slot where the token is located.</dd>
<dt><code>--so-pin </code><i>PIN</i></dt>
<dd> The <i>PIN</i> for the Security Officer (SO).</dd></dl>
<h2>EXAMPLES</h2>
<p> The token can be initialized using this command: </p>
<dl>
<dd>
<pre>
softhsm2-util --init-token --slot 1 --label &quot;A token&quot;
</pre>
</dd></dl>
<p> A key pair can be imported using the softhsm tool where you specify the path to the key file, slot number, label and ID of the new objects, and the user PIN. The file must be in PKCS#8 format. </p>
<dl>
<dd>
<pre><code>
softhsm2 - util-- import key1.pem-- slot 1 --label "My key"
    &amp; nbsp;
&amp;nbsp;
&amp;nbsp;
&amp;nbsp;
&amp;nbsp;
&amp;nbsp;
&amp;nbsp;
--id A1B2-- pin 123456
</code></pre>
<p> (Add, &#8211;file-pin <i>PIN</i>, if the key file is encrypted.)</dd></dl>
<h2>AUTHORS</h2>
<p> Written by Rickard Bellgrim, Francis Dupont, René Post, and Roland van Rijswijk. </p>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-softhsm2-keyconv/">softhsm2-keyconv</a></i>(1), <i><a href="/docs/linux/man/1-softhsm2-migrate/">softhsm2-migrate</a></i>(1), <i><a href="/docs/linux/man/5-softhsm2-conf/">softhsm2.conf</a></i>(5) </p>
