---
title: "klutshnik(1)"
name: "klutshnik"
section: "1"
letter: "k"
url: "/docs/linux/man/1-klutshnik/"
description: "klutshnik – command-line client for an updatable threshold KMS system"
---

<p>klutshnik – command-line client for an updatable threshold KMS system</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre> klutshnik init &lt;configfile&gt;
 klutshnik create  &lt;keyname&gt; [&lt;ltsigkey] &gt;pk
 klutshnik encrypt &lt;pk&gt; &lt;plaintext &gt;ciphertext
 klutshnik decrypt [&lt;ltsigkey] &lt;ciphertext &gt;plaintext
 klutshnik rotate  &lt;keyname&gt; [&lt;ltsigkey] &gt;pk-and-delta
 klutshnik refresh &lt;keyname&gt; [&lt;ltsigkey] &gt;pk
 klutshnik delete  &lt;keyname&gt; [&lt;ltsigkey]
 klutshnik update  &lt;delta  &lt;files2update
 klutshnik adduser &lt;keyname&gt; &lt;b64 pubkey&gt; &lt;owner,decrypt,update,delete&gt; [&lt;ltsigkey]
 klutshnik deluser &lt;keyname&gt; &lt;b64 pubkey&gt; [&lt;ltsigkey]
 klutshnik listusers &lt;keyname&gt; [&lt;ltsigkey]
 klutshnik import &lt;keyid&gt; &lt;KLTCFG-...&gt; [&lt;ltsigkey]
 klutshnik provision &lt;serial port&gt; &lt;klutshnik.cfg&gt; &lt;authorized_keys&gt; &lt;uart|esp&gt; [&lt;ltsigkey]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>klutshnik is a CLI client for an updatable threshold Key Management Server (KMS) protocol. In this system the client interacts with a KMS - which stores securely and efficiently secret key material -, in order to decrypt and rotate keys for data that is stored in encrypted form on untrusted storage services.</p>
<p>The most important aspects are:</p>
<dl> 
<dt>•</dt> 
<dd>encryption only requires a public key,</dd> 
<dt>•</dt> 
<dd>operates in a threshold setup, splitting up the key-encryption-key (KEK) in a way that never manifests as such anywhere,</dd> 
<dt>•</dt> 
<dd>hides keys and object identifiers from the KMS,</dd> 
<dt>•</dt> 
<dd>offers unconditional security for key transport to/from KMS,</dd> 
<dt>•</dt> 
<dd>provides key-verifiability, identifying KMS' which respond with corrupt values,</dd> 
<dt>•</dt> 
<dd>provides very efficient key-rotation of the KEKs, which does not require re-encryption of the encrypted data itself.</dd> 
<dt>•</dt> 
<dd>updating the KEKs can be done even by the untrusted storage, it will not learn anything.</dd>
</dl>
<p>Klutshnik is based on https://eprint.iacr.org/2019/1275 &quot;Updatable Oblivious Key Management for Storage Systems&quot; by Stanislaw Jarecki, Hugo Krawczyk, and Jason Resch</p> <h3>Configuration</h3>
<p>For information on configuring klutshnik, see the man-page klutshnik.cfg(5).</p> <h3>Command-line usage and examples</h3> <h3>Long-term signing key</h3>
<p>klutshnik uses EdDSA long-term signing keys for authentication towards the KMS servers. This key can be stored on disk and referenced in the klutshnik.cfg(5) config file. Alternatively klutshnik can take the client long-term signing key on the standard input. Note: If you are decrypting a file, the file itself is also expected on the standard input. In this case the ltsigkey and the file - if required - should be simply (in this order) concatenated.</p>
<p>It is warmly recommended to use pwdsphinx https://github.com/stef/pwdsphinx as a &quot;storage&quot; for the client long-term signing keys, since it handles keys also in a threshold setup in a most secure manner.</p> <h3>Key Names</h3>
<p>KeyIds are the identifiers that you use to address your records, they can be any kind of string. Internally this name is hashed using the id_salt from the configurations [client] section into a unique key identifier. As this salt is necessary to access your records, it is strongly recommended to set the id_salt to some random value and to back up this value. If you use a commonly used salt (i.e. the default salt) chances are high that there are collisions for record ids, and that people can guess your record ids.</p> <h3>Command-line Operations</h3> <h3>Initialize a new config</h3>
<dl> 
 
<dd> <pre>% klutshnik init &lt;configfile&gt;
    </pre> </dd>
</dl>
<p>This checks if the clientkey_path variable is pointing at a non-existing file. If this is the case, then the client generates a new client master key, saves it at the pointed location and prints your long and short public key on standard output. This long public key value must be manually added to any klutshnik server authorized_keys files that you want to use.</p>
<p>Furthermore the init op also checks if the directory pointed at by the keystore value in the [client] section exists and if not creates this.</p>
<p>Note it is recommended to store your client master key in a more secure location than your disk, if possible store it in a password manager, like pwdsphinx(1), see klutshnik.cfg(5) for more details.</p> <h3>Create a new key</h3>
<p>Creating a new key is as simple as providing a key name and if ltsigkey_path is not configured the long-term signing private key on the standard input.</p>
<dl> 
 
<dd> <pre>% klutshnik create &lt;keyname&gt; [&lt;ltsigkey]
    </pre> </dd>
</dl>
<p>If everything went fine, the client outputs the public key, which can be used to encrypt files. These can be decrypted by the key referenced by the key name you provided.</p>
<p>This operation sets the long-term signing public key of the creator as the owner of the key, giving all permissions to them.</p> <h3>Encrypt a file</h3>
<p>Encrypting a file requires the latest public key as provided by the create, rotate and refresh operations. Users who have no authorization to interact with the keyid on the KMS' must rely on any of the authorized users to provide the public key of the current epoch. This operation does not require a long-term signing key.</p>
<dl> 
 
<dd> <pre>% klutshnik encrypt &lt;public key&gt; &lt;plaintext &gt;ciphertext
    </pre> </dd>
</dl> <h3>Decrypt a file</h3>
<p>Decrypting a file just pipe the ciphertext into the process and get the plaintext on standard output. If you don't have your long-term signing key in your configuration, this is expected as a prefix to the encrypted file. Of course this works on the condition that enough KMS' are responding correctly and that the file has been updated with the delta of the current epoch.</p>
<dl> 
 
<dd> <pre>% klutshnik decrypt [&lt;ltsigkey] &lt;ciphertext &gt;plaintext
    </pre> </dd>
</dl> <h3>Rotate a key</h3>
<p>Rotating a key can be done by specifying the name of the key that you want to rotate. Depending on your configuration, you must supply your long-term signing key on standard input. The output of this operation is:</p>
<dl> 
<dt>•</dt> 
<dd>the new public key, which you should distribute to anyone who is expected to encrypt to this key, and</dd> 
<dt>•</dt> 
<dd>your update delta token which is required to update the encryption of the files encrypted with this key.</dd>
</dl>
<p>It is essential to run the update procedure from the next section on all files encrypted with the rotated key by applying this update delta token to them.</p>
<p>Make sure that you keep this update token delta secret, if it leaks, it will neutralize the forward secrecy and post-compromise security properties of this protocol for the current and the previous key.</p>
<dl> 
 
<dd> <pre>% klutshnik rotate &lt;keyname&gt; [&lt;ltsigkey] &gt;pubkey-and-delta
    </pre> </dd>
</dl> <h3>Update a file with a rotated key</h3>
<p>Files encrypted with the key referenced by the key name can be bulk-updated by piping:</p>
<dl> 
<dt>•</dt> 
<dd>the update delta token from the rotate operation described in the previous section, and</dd> 
<dt>•</dt> 
<dd>the list of paths pointing at these files into the CLI client.</dd>
</dl>
<p>This operation does not require a long-term signing key. Furthermore this is an offline operation, there is no need for connectivity to the KMS', In fact this operation can run on the storage server itself.</p>
<dl> 
 
<dd> <pre>% klutshnik update &lt;delta  &lt;files2update
    </pre> </dd>
</dl>
<p>Warning: Make sure that you keep the update token delta secret, if it leaks, it will neutralize the forward secrecy and post-compromise security properties of this protocol for the current and the previous key.</p> <h3>Refresh local key metadata</h3>
<p>The client keeps a local cache of some key related metadata:</p>
<dl> 
<dt>•</dt> 
<dd>as the public key,</dd> 
<dt>•</dt> 
<dd>the current epoch,</dd> 
<dt>•</dt> 
<dd>the threshold,</dd> 
<dt>•</dt> 
<dd>the owner public key, and</dd> 
<dt>•</dt> 
<dd>the shares that can be combined into the public key.</dd>
</dl>
<p>When a client rotates a key, some of these values change. Other clients should refresh their own local copy of these by running a refresh operation.</p>
<dl> 
 
<dd> <pre>% klutshnik refresh &lt;keyname&gt; [&lt;ltsigkey] &gt;pk
    </pre> </dd>
</dl>
<p>This operation will output the current public key associated with the keyname on standard output.</p> <h3>Delete a key</h3>
<p>This operation deletes the shares of the key referenced by the keyname if the provided (either in the configuration file or on standard input) long-term signing key is authorized to do so.</p>
<dl> 
 
<dd> <pre>% klutshnik delete &lt;keyname&gt; [&lt;ltsigkey]
    </pre> </dd>
</dl> <h3>Authorize a user</h3>
<p>Adding additional users and authorization permissions can be done by using the adduser operation. The parameters to this operation are</p>
<dl> 
<dt>•</dt> 
<dd>the keyname to which a new user is added,</dd> 
<dt>•</dt> 
<dd>the base64 encoded long-term public signing-key,</dd> 
<dt>•</dt> 
<dd>and a list of permissions, separated by commas: owner,decrypt,update,delete</dd>
</dl>
<p>The user executing this operation must be in possession of a long-term signing-key, which has the owner permission.</p>
<dl> 
 
<dd> <pre>% klutshnik adduser &lt;keyname&gt; &lt;b64 pubkey&gt; &lt;owner,decrypt,update,delete&gt; [&lt;ltsigkey]
    </pre> </dd>
</dl>
<p>The output of this operation is the base64 encoded serialized setup related to this key. This data is they keyid, and the [server] section with ltsigkey and ssl_cert files inlined. This &quot;token&quot; must be passed to the user who has been authorized, so they can import this into their own configuration.</p> <h3>Delete a user</h3>
<p>A user which has the owner permission associated with their long-term signing key associated with a key referenced by the keyname can delete an user specified by their public key.</p>
<dl> 
 
<dd> <pre>% klutshnik deluser &lt;keyname&gt; &lt;b64 pubkey&gt; [&lt;ltsigkey]
    </pre> </dd>
</dl> <h3>List authorizations of users</h3>
<p>A user which has the owner permission associated with their long-term signing key associated with a key referenced by the keyname can list all authorized users and their permissions.</p>
<dl> 
 
<dd> <pre>% klutshnik listusers &lt;keyname&gt; [&lt;ltsigkey]
    </pre> </dd>
</dl> <h3>Import Foreign Key Setup</h3>
<p>Non-owner users who have been authorized - unless they have the same id_salt value and the same [server] section in their config as the owner -, must import the setup of the owner into their local keystore. The setup is exported by the owner automatically when running an adduser operation, this output must be passed to the user being authorized as follows:</p>
<dl> 
 
<dd> <pre>% klutshnik import &lt;keyid&gt; &lt;KLTCFG-...b64...&gt; [&lt;ltsigkey]
    </pre> </dd>
</dl>
<p>This command automatically runs internally a refresh operation to query the current epoch and public key related to this key. All this is stored in the local keystore of the user.</p> <h3>Provisioning Klutshnik Microcontroller Devices</h3>
<p>It is possible to run klutshnik servers on microcontrollers like ESP32, or Cortex-M series ARM devices (see https://github.com/stef/klutshnik-zephyr). After installing the firmware on these, they need to be configured like regular servers.</p>
<dl> 
 
<dd> <pre>% klutshnik provision &lt;serial port&gt; &lt;klutshnik.cfg&gt; &lt;authorized_keys&gt; &lt;uart|esp&gt; [&lt;ltsigkey]
    </pre> </dd>
</dl>
<p>Warning: if you add a new USB serial-based klutshnik device, make sure that the existing config has no servers subsection with the name usb-cdc0 as that will be overwritten during the provisioning. If this happens anyway, a backup of the original config file is made.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>serial port: is the first (some devices have two) serial port when connected via USB associated with the device. A very common value is /dev/ttyACM0</dd> 
<dt>•</dt> 
<dd>klutshnik.cfg: the client config file which will be consulted and updated during the provisioning.</dd> 
<dt>•</dt> 
<dd>authorized_keys: a file containing the authorized keys of all the other klutshnik servers in the client setup. If they are not all available they can be added later using the USB serial shell of the device (see the firmware documentation for more details)</dd> 
<dt>•</dt> 
<dd>uart|esp depending on whether the klutshnik device is communicating the klutshnik protocol over the 2nd USB serial port or is an ESP32 device, this must be set correctly.</dd>
</dl>
<p>If everything goes correctly, the device gets the authorized_keys and the owners client ltsig/noise public keys and a new servers sub-section is added to the client configuration file provides as parameter. This new servers sub-section has either with their Bluetooth MAC as a name, or usb-cdc0 in case of serial ports on USB.</p>
<p>At the end a base64 encoded authorized_keys entry is presented, which <b>MUST</b> be added to all authorized_keys<b> files of all the other klutshnik</b> <b>servers in the client config.</b></p> <h2>SECURITY CONSIDERATIONS</h2>
<p>You <b>MUST</b> keep your delta update tokens private! Leaking them will negate the forward secrecy and post-compromise security properties of the whole scheme.</p>
<p>It is <b>RECOMMENDED</b> to store your private long-term signing key in a dedicated secure storage instead of just having it in a file on your disk pointed at the ltsigkey_path<b> variable in your configuration</b> <b>file. pwdsphinx provides native support for this.</b></p>
<p>Do not let any 3rd-party hold enough shares to achieve the threshold.</p>
<p>You <b>SHOULD</b> back up your configuration, especially the id_salt<b></b> <b>and the names of the servers you are using, losing them means losing</b> <b>access to your data.</b></p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/klutshnik/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html (https://gnu.org/licenses/gpl.html). This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>https://klutshnik.info<b></b></p>
<p>klutshnik.cfg(5)<b></b></p>
<p>https://sphinx.pm<b></b></p>
