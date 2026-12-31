---

title: "softhsm2-util(1)"
name: "softhsm2-util"
section: "1"
letter: "s"
url: "/docs/linux/man/1-softhsm2-util/"
description: "softhsm2-util – support tool for libsofthsm2"
---

<p>softhsm2-util – support tool for libsofthsm2</p> <h2>SYNOPSIS</h2>
<p>softhsm2-util --show-slots</p><p>softhsm2-util --init-token --free --label text \ [--so-pin PIN --pin PIN]</p><p>softhsm2-util --import path [--file-pin PIN] --token label \ [--pin PIN --no-public-key] --label text --id hex</p><p>softhsm2-util --import path --aes --token label \ [--pin PIN] --label text --id hex</p><p>softhsm2-util --delete-token --token text</p><h2>DESCRIPTION</h2>
<p><b>softhsm2-util</b> is a support tool mainly for libsofthsm2. It can also be used with other PKCS#11 libraries by using the option <b>--module</b></p>
<p>Read the sections below to get more information on the libsofthsm2 and PKCS#11. Most applications assumes that the token they want to use is already initialized. It is then up to the user to initialize the PKCS#11 token. This is done by using the PKCS#11 interface, but instead of writing your own tool you can use the <b>softhsm2-util</b> tool.</p>
<p>Keys are usually created directly in the token, but the user may want to use an existing key pair. Keys can be imported to a token by using the PKCS#11 interface, but this tool can also be used if the user has the key pair in a PKCS#8 file. If you need to convert keys from BIND .private-key format over to PKCS#8, one can use <b>softhsm2-keyconv</b>.</p>
<p>The libary <b>libsofthsm2</b>, known as SoftHSM, provides cryptographic functionality by using the PKCS#11 API. It was developed as a part of the OpenDNSSEC project, thus designed to meet the requirements of OpenDNSSEC, but can also work together with other software that want to use the functionality of the PKCS#11 API.</p>
<p>SoftHSM is a software implementation of a generic cryptographic device with a PKCS#11 interface. These devices are often called tokens. Read in the manual <a href="/docs/linux/man/5-softhsm2-conf/">softhsm2.conf</a>(5) on how to create these tokens and how they are added to a slot in SoftHSM.</p>
<p>The <b>PKCS#11</b> API can be used to handle and store cryptographic keys. This interface specifies how to communicate with cryptographic devices such as HSMs (Hardware Security Modules) and smart cards. The purpose of these devices is, among others, to generate cryptographic keys and sign information without revealing private-key material to the outside world. They are often designed to perform well on these specific tasks compared to ordinary processes in a normal computer.</p> <h2>ACTIONS</h2>
<dl> 
<dt><b>--delete-token</b></dt> 
<dd>Delete the token at a given slot. Use with <b>--token</b> or <b>--serial</b>. Any content in token will be erased.</dd> 
<dt><b>--help, <b>-h</b></b></dt> 
<dd>Show the help information.</dd> 
<dt><b>--import <i>path</i></b></dt> 
<dd>Import a key pair from the given <i>path</i>. The file must be in PKCS#8-format. <br/> Use with <b>--slot</b> or <b>--token</b> or <b>--serial</b>, <b>--file-pin</b>, <b>--pin</b>, <b>--no-public-key</b>, <b>--label</b>, and <b>--id</b>. <br/> Can also be used with <b>--aes</b> to use file as is and import it as AES.</dd> 
<dt><b>--init-token</b></dt> 
<dd>Initialize the token at a given slot, token label or token serial. If the token is already initialized then this command will reinitialize it, thus erasing all the objects in the token. The matching Security Officer (SO) PIN must also be provided when doing reinitialization. Initialized tokens will be reassigned to another slot (based on the token serial number). <br/> Use with <b>--slot</b> or <b>--token</b> or <b>--serial</b> or <b>--free</b>, <b>--label</b>, <b>--so-pin</b>, and <b>--pin</b>.</dd> 
<dt><b>--show-slots</b></dt> 
<dd>Display all the available slots and their current status.</dd> 
<dt><b>--version, <b>-v</b></b></dt> 
<dd>Show the version info.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--aes</b></dt> 
<dd>Used to tell import to use file as is and import it as AES.</dd> 
<dt><b>--file-pin <i>PIN</i></b></dt> 
<dd>The <i>PIN</i> will be used to decrypt the PKCS#8 file. If not given then the PKCS#8 file is assumed to be unencrypted.</dd> 
<dt><b>--force</b></dt> 
<dd>Use this option to override the warnings and force the given action.</dd> 
<dt><b>--free</b></dt> 
<dd>Use the first free/uninitialized token.</dd> 
<dt><b>--id <i>hex</i></b></dt> 
<dd>Choose an ID of the key pair. The ID is in hexadecimal with a variable length. Use with <b>--force</b> when importing a key pair if the ID already exists.</dd> 
<dt><b>--label <i>text</i></b></dt> 
<dd>Defines the <i>label</i> of the object or the token that will be set.</dd> 
<dt><b>--module <i>path</i></b></dt> 
<dd>Use another PKCS#11 library than SoftHSM.</dd> 
<dt><b>--no-public-key</b></dt> 
<dd>Do not import the public key.</dd> 
<dt><b>--pin <i>PIN</i></b></dt> 
<dd>The <i>PIN</i> for the normal user.</dd> 
<dt><b>--serial <i>number</i></b></dt> 
<dd>Will use the token with a matching serial number.</dd> 
<dt><b>--slot <i>number</i></b></dt> 
<dd>The slot where the token is located.</dd> 
<dt><b>--so-pin <i>PIN</i></b></dt> 
<dd>The <i>PIN</i> for the Security Officer (SO).</dd> 
<dt><b>--token <i>label</i></b></dt> 
<dd>Will use the token with a matching token label.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The token can be initialized using this command:</p>
 <pre>softhsm2-util --init-token --slot 1 --label &quot;mytoken&quot;</pre> <p>A key pair can be imported using the softhsm tool where you specify the path to the key file, slot number, label and ID of the new objects, and the user PIN. The file must be in PKCS#8 format.</p>
 <pre>softhsm2-util --import key1.pem --token &quot;mytoken&quot; --label &quot;My key&quot; \
--id A1B2 --pin 123456</pre><p>(Add, --file-pin <i>PIN</i>, if the key file is encrypted.)</p> <h2>AUTHORS</h2>
<p>Written by Rickard Bellgrim, Francis Dupont, René Post, and Roland van Rijswijk.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-softhsm2-keyconv/">softhsm2-keyconv</a></i>(1), <i><a href="/docs/linux/man/1-softhsm2-migrate/">softhsm2-migrate</a></i>(1), <i><a href="/docs/linux/man/5-softhsm2-conf/">softhsm2.conf</a></i>(5)</p>
