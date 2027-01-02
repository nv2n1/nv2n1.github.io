---
title: "sphinx(1)"
name: "sphinx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sphinx/"
description: "sphinx – command-line client for the SPHINX password manager"
---

<p>sphinx – command-line client for the SPHINX password manager</p> <h2>SYNOPSIS</h2>
<p>sphinx init</p><p>echo “password” | sphinx create &lt;user&gt; &lt;site&gt; [&lt;u&gt;&lt;l&gt;&lt;d&gt;&lt;s&gt;] [&lt;size&gt;] [&lt;symbols&gt;] [&lt;target password&gt;]</p><p>echo “password” | sphinx get &lt;user&gt; &lt;site&gt;</p><p>echo -e “oldpassword” | sphinx change &lt;user&gt; &lt;site&gt; [&lt;u&gt;&lt;l&gt;&lt;d&gt;&lt;s&gt;] [&lt;size&gt;] [&lt;symbols&gt;] [&lt;target password&gt;]</p><p>[ echo “password” | ] sphinx commit &lt;user&gt; &lt;site&gt;</p><p>[ echo “password” | ] sphinx undo &lt;user&gt; &lt;site&gt;</p><p>[ echo “password” | ] sphinx delete &lt;user&gt; &lt;site&gt;</p><p>sphinx list &lt;site&gt;</p><p>sphinx healthcheck</p><p>sphinx qr [&lt;svg&gt;] [&lt;key&gt;]</p><p>In general, if any operation requires a master (input) password, it is expected on standard input, and any resulting account (output) password is printed to standard output. In the examples we use echo but it is recommended to use getpwd(1) or similar tools to query and pass the input password.</p><h2>DESCRIPTION</h2>
<p>SPHINX – password Store that Perfectly Hides from Itself (No Xaggeration) – is an information-theoretically secure cryptographic password storage protocol with strong security guarantees. The protocol is described in the 2015 paper “Device-Enhanced Password Protocols with Optimal Online-Offline Protection” by Jarecki, Krawczyk, Shirvanian, and Saxena (https://ia.cr/2015/1099).</p> <h2>OPERATIONS</h2>
<p>sphinx is the command-line client for the SPHINX protocol. It provides access to all operations over the lifecycle of a password: init, create, get, change, undo, commit, delete, and list. All operations require a username and a site that the password belongs to, even if they’re just empty strings. Additionally, it provides operations that make these features more user-friendly: listing of users associated with a host and export of the configuration using a QR code.</p>
<p>sphinx not only handles passwords, but also handles Time-based One-Time Password (TOTP) Two-Factor Authentication (2FA) and <a href="https://age-encryption.org">age keys</a>. Additionally, if installed, sphinx also provides access to <a href="https://github.com/stef/opaque-store">OPAQUE-Store</a>, a simple tool that allows one to store secrets that need encrypted storage (like keys, phrases, or other data).</p> <h3>INITIALIZING A CLIENT</h3>
<dl> 
 
<dd> <pre>sphinx init
    </pre> </dd>
</dl>
<p>This creates a new masterkey for the client, which is used to address records on the SPHINX server and authorize management operations on those records.</p>
<p>You <b>SHOULD</b> back up and encrypt this masterkey.</p>
<p>If you want to use SPHINX on a different device, you want to copy this masterkey there as well. For copying this key (and other settings) to the Android client, <a href="https://github.com/dnet/androsphinx">androsphinx</a>, see the qr operation below.</p>
<p>This init operation also creates a fixed healthcheck record on the server(s), as described in the HEALTHCHECK section below.</p>
<p>Additionally, if ~/.mozilla or ~/.config/chromium directories are found, the init command will automatically set up the web extensions for Firefox and Chromium-based browsers respectively.</p> <h3>CREATE PASSWORD</h3>
<p>To create a new password for a site, provide your <b>master</b> <b>password</b> via standard input to the client, along with the required parameters. For example:</p>
<dl> 
 
<dd> <pre>echo -n 'my input password' | sphinx create username example.com ulsd 0 ' !&quot;#$%&amp;\'()*+,-./:;&lt;=&gt;?@[\\]^_`{|}~'
    </pre> </dd>
</dl>
<p>The parameters are:</p>
<ul> <li><b>Master password on standard input</b>: Unlike traditional password managers that use a single master password for the entire database, you can use different input passwords for different username/site combinations.</li> <li>create: Specifies the operation type.</li> <li>username: Your username for the site.</li> <li>example.com: The target site.</li> <li><b>Password constraints</b>: Rules for generating the password. See sections PASSWORD RULES and PREDETERMINED PASSWORDS for more info.</li>
</ul>
<p>If the command runs successfully, the resulting new high-entropy output password, generated according to the given rules, is printed to the console.</p> <h3>GET PASSWORD</h3>
<p>To retrieve a stored password from the SPHINX oracle, run:</p>
<dl> 
 
<dd> <pre>echo -n 'my master password' | sphinx get username example.com
    </pre> </dd>
</dl>
<p>You provide your <b>master password</b> via standard input, followed by:</p>
<ul> <li>get: Specifies the operation.</li> <li>username: Your username.</li> <li>example.com: The site.</li>
</ul>
<p>The corresponding password is printed to standard output.</p> <h3>CHANGE PASSWORD</h3>
<p>If you need to change a password (whether required by the site or voluntarily), you can do so without changing your master password — although you may change both if desired. For example:</p>
<dl> 
 
<dd> <pre>echo -en 'my master password\nnew masterpassword' | sphinx change username example.com 'ulsd' 0 ' !&quot;#$%&amp;\'()*+,-./:;&lt;=&gt;?@[\\]^_`{|}~'
    </pre> </dd>
</dl>
<p>The parameters are:</p>
<ul> <li>On standard input, provide your <b>current master password</b>, followed by a newline, then your <b>new master password</b>. The new master password can be identical to the old one if you only want to update the site password.</li> <li>change: Specifies the operation.</li> <li>username: Your username.</li> <li>example.com: The site.</li> <li><b>Password generation rules</b>: Same format as when creating the original password. Adjust these if the site now requires different constraints (see PASSWORD RULES and PREDETERMINED PASSWORDS).</li>
</ul>
<p>The newly generated password will be printed to standard output.</p>
<p><b>IMPORTANT:</b> This command <i>only generates</i> the new password, but it does not activate it. The get command will still return your old password until you run a commit operation to make the change effective. See the next section for details.</p> <h3>COMMITTING A CHANGED PASSWORD</h3>
<p>After changing a password, the get operation will still return the old password. To start using the new password, you must commit the change by running:</p>
<dl> 
 
<dd> <pre>echo -n 'my master password' | sphinx commit username example.com
    </pre> </dd>
</dl>
<p>Depending on your rwd_keys configuration (explained in the SECURITY CONSIDERATIONS section below), you may need to provide your input password on standard input for this operation.</p>
<p>If the operation is successful, there will be no output. If an error occurs, an error message will be displayed and the command will exit with a non-zero status code.</p> <h3>UNDOING A PASSWORD COMMIT</h3>
<p>If you need to revert to the old password after committing a new one, run:</p>
<dl> 
 
<dd> <pre>echo -n 'my master password' | sphinx undo username example.com
    </pre> </dd>
</dl>
<p>Depending on your rwd_keys configuration, you may need to provide your master password on standard input for this operation.</p>
<p>If successful, there will be no output. Otherwise, an error message and a non-zero exit code will indicate a problem.</p> <h3>DELETING PASSWORDS</h3>
<p>To delete a password, use the following command:</p>
<dl> 
 
<dd> <pre>echo -n &quot;my master password&quot; | sphinx delete username example.com
    </pre> </dd>
</dl>
<p>Here:</p>
<ul> <li>delete specifies the operation.</li> <li>username is your account name.</li> <li>example.com is the target site.</li>
</ul>
<p>If the operation succeeds, there will be no output. If it fails, you will see an error message and a non-zero exit code. Depending on your rwd_keys configuration, you may need to provide your master password via standard input.</p> <h3>QR CODE CONFIG</h3>
<p>If you want to use your phone with the same SPHINX server, you can export your configuration to the phone using a QR code.</p>
<dl> 
 
<dd> <pre>sphinx qr
    </pre> </dd>
</dl>
<p>This displays a QR code containing configuration information from your [servers] section and client settings such as userlist, validate_password, delete_upgraded, and threshold. This is useful for sharing your setup with trusted friends or family.</p>
<p>To connect your own phone to the setup used with pwdsphinx, include your client secret in the QR code:</p>
<dl> 
 
<dd> <pre>sphinx qr key
    </pre> </dd>
</dl>
<p>This QR code contains sensitive information, so keep it private and ensure no cameras can capture it while it’s displayed.</p>
<p>To display the QR code as an SVG instead of text, append the svg keyword to the sphinx qr command:</p>
<dl> 
 
<dd> <pre>sphinx qr svg
    </pre> </dd>
</dl> <h3>HEALTHCHECK</h3>
<p>If you have run the sphinx init command, it has created a fixed healthcheck record. You can verify your setup by running:</p>
<dl> 
 
<dd> <pre>sphinx healthcheck
    </pre> </dd>
</dl>
<p>This checks connectivity to the server without affecting rate limits. Alternatively, you can test with a get operation:</p>
<dl> 
 
<dd> <pre>echo -n 'all ok?' |  env/bin/sphinx get healthcheck &quot;sphinx servers&quot;
    </pre> </dd>
</dl>
<p>This should output <i>“everything works fine”</i>. The difference is that healthcheck only fetches rate-limiting challenges and then stops, while get will count against your rate limit if used too frequently.</p> <h3>PASSWORD RULES</h3>
<p>When creating or changing passwords, you can specify rules limiting the size and characters allowed in the output password.</p>
<p>The letters u, l, s, and d represent the following character classes:</p>
<ul> <li>u: Upper-case letters</li> <li>l: Lower-case letters</li> <li>s: Symbols</li> <li>d: Digits</li>
</ul>
<p>The s shortcut includes all supported symbols. If you are limited by the server to specific symbols, you can explicitly specify them. Supported symbols (note the leading space character) are:</p>
<dl> 
 
<dd> <pre> !&quot;#$%&amp;'()*+,-./:;&lt;=&gt;?@[\]^_`{|}~
    </pre> </dd>
</dl>
<p>When using these symbols on the command line, be sure to escape quotes and possibly the backslash character. In the create username example above, symbols are correctly escaped for copy/paste.</p>
<p>For examples, see the sections <b>CREATE PASSWORD</b> and <b>CHANGE</b> <b>PASSWORD</b>.</p> <h3>DEFAULT RULES</h3>
<p>If you do not specify password rules, they will default to ulsd with the maximum possible length of 77 characters. This means passwords will use all four character classes, providing 507 bits of entropy. This is far more than necessary for most use cases.</p> <h3>RECOMMENDED OUTPUT PASSWORD LENGTH</h3>
<p>When using the ulsd character classes, it is recommended to limit the output password length to a maximum of 12 characters. This is especially useful if you ever need to type the password on a TV remote or in other stressful situations. A 12-character password with full entropy using all printable ASCII characters offers almost 80 bits of entropy, making it computationally impossible to brute force with current password-cracking hardware. For comparison, a 15-character password offers nearly 99 bits of entropy.</p> <h3>PREDETERMINED OUTPUT PASSWORDS</h3>
<p>If you cannot use random passwords for your account, or if you need to store a fixed “password” such as a PIN code or a shared passphrase, you can set a predetermined password (up to 77 characters). The SPHINX client will generate it for you. For example, the command below (which also works for the change operation) sets a fixed password:</p>
<dl> 
 
<dd> <pre>echo -n 'my master password' | sphinx create username example.com &quot;correct_battery-horse#staple&quot;
    </pre> </dd>
</dl>
<p>In this case, you cannot specify character classes, size, or symbols. These values will be inferred from the predetermined password itself.</p> <h3>Backward compatibility with v1 SPHINX servers/records</h3>
<p>If you still have SPHINX records on the server created with v1 and want to use them, you must specify this server in the client section as you did in v1. If no v2 record is found during a get operation, SPHINX will automatically attempt to retrieve a v1-style record. If a v1 record is found, a new v2 record will be created automatically, so there’s no need to manually check for v1 records in this case.</p>
<p>If you are not using other v1-only clients (like androsphinx), upgraded v1 records can be automatically deleted after a successful migration to v2. To enable this, set delete_upgraded to true in the [client] section of your SPHINX configuration. This helps keep the server database clean and makes it easy to track how many v1 records still remain.</p> <h3>OUTPUT PLUGINS (TOTP &amp; AGE)</h3>
<p>SPHINX can also “store” TOTP secrets and age secret keys. When storing such a secret, SPHINX will automatically handle it appropriately (e.g., outputting the TOTP verification code instead of the secret). To do this, prefix your username with otp:// for TOTP support, or age:// for age key support. For age keys, the query will return a correctly formatted private key.</p>
<p>Currently, the following converters are supported:</p> <h3>TOTP</h3>
<p>Import a TOTP secret</p>
<dl> 
 
<dd> <pre>% getpwd <b>|</b> sphinx create otp://username example.com ABCDEF1234567890
    </pre> </dd>
</dl>
<p>Get a TOTP PIN:</p>
<dl> 
 
<dd> <pre>% getpwd | sphinx get otp://username example.com
    </pre> </dd>
</dl> <h3>minisign</h3>
<p>Create a new key and store the public key at /tmp/minisig.pub:</p>
<dl> 
 
<dd> <pre>% getpwd \
    <b>|</b> sphinx create minisig://user example.com &gt;/tmp/minisig.pub
    </pre> </dd>
</dl>
<p>Create and Change SPHINX operations automatically return a public key.</p>
<p>Sign a file filetosign:</p>
<dl> 
 
<dd> <pre>% getpwd \
    <b>|</b> sphinx get minisig://user example.com \
    <b>|</b> pipe2tmpfile minisign -S -s @@keyfile@@ -m filetosign
    </pre> </dd>
</dl>
<p>The Get SPHINX operation returns a private key.</p> <h3>Age</h3>
<p>Generate an age key and store the public key:</p>
<dl> 
 
<dd> <pre>% getpwd \
    <b>|</b> sphinx create age://user example.com &gt;/tmp/age.pub
    </pre> </dd>
</dl>
<p>Create and Change SPHINX operations automatically return a public key.</p>
<p>Decrypt a file using an age key from SPHINX:</p>
<dl> 
 
<dd> <pre>% getpwd \
    <b>|</b> sphinx get age://user localhost \
    <b>|</b> pipe2tmpfile age --decrypt -i @@keyfile@@ encryptedfile
    </pre> </dd>
</dl>
<p>The Get SPHINX operation returns a private key.</p> <h3>SSH-ED25519</h3>
<p>Create a key and save the public key:</p>
<dl> 
 
<dd> <pre>% getpwd \
   <b>|</b> sphinx create ssh-ed25519://test asdf &gt;pubkey
    </pre> </dd>
</dl>
<p>Create and Change SPHINX operations automatically return a public key.</p>
<p>Sign a file:</p>
<dl> 
 
<dd> <pre>% getpwd \
   <b>|</b> sphinx get ssh-ed25519://test asdf \
   <b>|</b> pipe2tmpfile ssh-keygen -Y sign -n file -f @@keyfile@@ content.txt &gt; content.txt.sig
    </pre> </dd>
</dl>
<p>The Get SPHINX operation returns a private key.</p>
<p>Verify a file with a public key:</p>
<dl> 
 
<dd> <pre>% ssh-keygen -Y check-novalidate -n file -f /tmp/ssh-ed.pubkey -s /tmp/content.txt.sig &lt;/tmp/content.txt
    </pre> </dd>
</dl> <h3>OPAQUE-Store INTEGRATION</h3>
<p>If you have OPAQUE-Store (<a href="https://github.com/stef/opaque-store/">see GitHub</a>) installed and configured correctly (see opaque-stored.cfg(5)), you gain access to additional commands that let you store encrypted blobs of data. These commands will be available only if OPAQUE-Store is properly set up:</p>
<dl> 
 
<dd> <pre>echo -n 'password' <b>|</b> sphinx store &lt;keyid&gt; file-to-store
echo -n 'password' <b>|</b> sphinx read &lt;keyid&gt;
echo -n 'password' <b>|</b> sphinx replace [force] &lt;keyid&gt; file-to-store
echo -n 'password' <b>|</b> sphinx edit [force] &lt;keyid&gt;
echo -n 'password' <b>|</b> sphinx changepwd [force] &lt;keyid&gt;
echo -n 'password' <b>|</b> sphinx erase [force] &lt;keyid&gt;
echo -n 'password' <b>|</b> sphinx recovery-tokens &lt;keyid&gt;
echo -n 'password' <b>|</b> sphinx unlock &lt;keyid&gt; &lt;recovery-token&gt;
    </pre> </dd>
</dl> <h3>How does OPAQUE-Store SPHINX integration work</h3>
<p>In all OPAQUE-Store commands, a SPHINX get operation runs first. This generates the password used with OPAQUE, ensuring that the OPAQUE password is extremely strong and nearly impossible to brute-force without going through SPHINX. However, online brute-force attempts via SPHINX are still possible. OPAQUE can detect invalid passwords and lock records after a configured number of failed attempts. This lock does not apply to the operator of an OPAQUE server, who could bypass it.</p> <h3>A WARNING: Don’t let one entity control enough of your SPHINX and OPAQUE-Store servers</h3>
<p>Every OPAQUE-Store operation requires a password via standard input. This password is run through SPHINX, and the output password is then used in the OPAQUE protocol as the input password. This means that if both SPHINX and OPAQUE-Store are hosted on the same server or controlled by the same third party, they could potentially perform an offline brute-force attack against your SPHINX master password. If you use a threshold setup where different entities control the servers, you remain secure as long as no single entity controls enough servers to meet the threshold.</p> <h3>OPAQUE-Store CLI Parameters</h3> <h3>KeyId</h3>
<p>Every OPAQUE-Store integration command needs a keyid parameter, which references your stored record. The client uses the id_salt configuration value together with the OPAQUE-Store server’s name to hash the keyid into a record ID. If you lose or change either id_salt or the server name, your record IDs will change, and your data will become inaccessible. Back up your configuration file to avoid this. While id_salt does not need to be secret, keeping it private adds an extra layer of security.</p> <h3>Forced operations</h3>
<p>In threshold setups, certain commands (replace, edit, changepwd, and erase) require that all servers participate successfully in the operation. This is to avoid situations where some servers become out of sync (corrupted) from the others. If you are certain it’s safe, you can add the force flag to allow the operation to succeed with only the minimum number of servers specified by your threshold setting.</p> <h3>Store an encrypted blob</h3>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx store &lt;keyid&gt; file-to-store
    </pre> </dd>
</dl>
<p>Stores the specified file-to-store in encrypted form on the OPAQUE-Store server, using a password derived from SPHINX. <b>Note</b>: This command also outputs a recovery token, which you should keep safe in case the record is ever locked.</p> <h3>Retrieve an encrypted OPAQUE-Store blob</h3>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx read &lt;keyid&gt;
    </pre> </dd>
</dl>
<p>Retrieves the record stored at keyid and outputs it to standard output.</p> <h3>Overwrite an encrypted OPAQUE-Store blob</h3>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx replace [force] &lt;keyid&gt; file-to-store
    </pre> </dd>
</dl>
<p>Replaces the record stored at keyid with an encrypted version of file-to-store. This command only works if a record already exists at keyid. By default, all servers must participate successfully. If some are unavailable, you can use force to proceed as long as the threshold is met — but unavailable servers will become out of sync (corrupted) from this point on.</p> <h3>Edit an OPAQUE-Store blob</h3>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx edit [force] &lt;keyid&gt;
    </pre> </dd>
</dl>
<p>This operation fetches the file stored at keyid, opens it in your default editor (specified by the EDITOR environment variable), and stores the saved changes back at the same keyid, overwriting the original.</p> <h3>Change your password on an OPAQUE-Store blob</h3>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx changepwd [force] &lt;keyid&gt;
    </pre> </dd>
</dl>
<p>This operation rotates all passwords and keys for the record at keyid. Even if your own password (supplied to getpwd) stays the same, SPHINX will generate a new key, which in turn produces a new OPAQUE password. This results in a completely new encryption key for your file, and the file is re-encrypted with it.</p> <h3>Delete a stored OPAQUE-Store blob</h3>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx erase [force] &lt;keyid&gt;
    </pre> </dd>
</dl>
<p>Deletes the record stored at keyid.</p> <h3>Get a recovery token</h3>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx recovery-tokens &lt;keyid&gt;
    </pre> </dd>
</dl>
<p>This operation generates and returns an additional recovery token, provided the record is not currently locked.</p> <h3>Unlock a locked OPAQUE-Store blob</h3>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx unlock &lt;keyid&gt; &lt;recovery-token&gt;
    </pre> </dd>
</dl>
<p>This operation unlocks a record that has been locked by the servers (for example, after repeated failed login attempts or if you forgot your master password). It requires a valid recovery token. Once unlocked, the record is automatically retrieved — unless the wrong password is provided again.</p> <h2>SPHINX CONFIGURATION</h2>
<p>The client can be configured by any of the following files (read in this order):</p>
<ul> <li>/etc/sphinx/config</li> <li>~/.sphinxrc</li> <li>~/.config/sphinx/config</li> <li>./sphinx.cfg</li>
</ul>
<p>Later files override earlier ones, allowing global settings to be overridden by per-user and per-directory settings.</p> <h3>Client Settings ([client] section)</h3>
<ul> <li><b></b><b>datadir</b><b></b> (default: ~/.sphinx): Specifies the directory where client parameters are stored. Particularly, it contains a masterkey which is used to derive secrets. If missing, it is generated by the init command. You <b>SHOULD</b> back up and encrypt this master key.</li> <li><b></b><b>rwd_keys</b><b></b> (default: False): Toggles whether the master password is required for authentication of management operations. The oracle is oblivious to this setting, this is purely a client-side toggle. In theory, it is possible to have different settings for different “records” on the oracle.</li> <li><b></b><b>validate_password</b><b></b> (default: True): Stores a 5-bit check digit on the server that helps to detect most master password typos, while slightly reducing security.</li> <li><b></b><b>userlist</b><b></b> (default: True): When disabled, it prevents the server from correlating all usernames belonging to the same SPHINX user for the same host. If disabled, the user must remember which username is used for each host.</li> <li><b></b><b>address</b><b></b> / <b></b><b>port</b><b></b>: These variables are only used for backward compatibility with old v1 servers. If no record is found with a v2 get operation, SPHINX will then attempt a v1-style get request and see if the record is available from “old times”. If a v1 record is found, a new v2-style record is created. A v1 get request for this particular record is not needed anymore.</li> <li><b></b><b>delete_upgraded</b><b></b> (default: False): Enables automatic deletion of v1 records after upgrading to v2. This setting is recommended unless using v1-only clients like androsphinx. It enables server operators to see if their users are finally completely v2, so that they can disable v1 support.</li> <li><b></b><b>threshold</b><b></b>: Specifies the number of servers required for SPHINX operations. If the [servers] section contains more than two entries, this value must be greater than 1 and less than the number of servers listed in the [servers] section: 1 &lt; threshold &lt; len(servers).</li>
</ul> <h3>Server Settings ([servers] section)</h3>
<p>The [servers] section contains one subsection per server. For example:</p>
<dl> 
 
<dd> <pre>[servers]
[servers.zero]
host=&quot;localhost&quot;
port=10000
ltsigkey = &quot;32byteBase64EncodedValue==&quot;
    </pre> </dd>
</dl>
<ul> <li><b>Section format:</b> [servers.&lt;name&gt;]. The name can be freely chosen and can be a public value. It is <b>important</b> to never change it, as long as you want to access your passwords on this server. This name value is used together with other values to create unique record IDs. If you change the name, the record IDs change, and you will not be able to access your old records.</li> <li><b></b><b>host</b><b></b> and <b></b><b>port</b><b></b>: should match what you set (or its admin publishes) in the oracle(1) server.</li> <li><b></b><b>ltsigkey</b><b></b>: This is the server’s long-term signing key for threshold operations. This should be a base64-encoded value; however, you can also store the raw binary key in a file and use the ltsigkey_path option instead. This key is only needed for threshold setup, and is not required in single-server mode.</li>
</ul>
<p>See oracle(1) for more configuration parameters.</p> <h2>SECURITY CONSIDERATIONS</h2>
<ul> <li>You <b>SHOULD</b> back up and encrypt your masterkey. You can do this using the qr key operation, recording other important details as well. Backing up webauthn_data_dir from the [websphinx] section is also recommended if using the web extension and WebAuthn.</li> <li><b></b><b>rwd_keys</b><b></b> setting:</li>
</ul> <ul> <li>If <b>False</b>: protects against offline master password brute-force attacks (a security guarantee of SPHINX).</li> <li>If <b>True</b>: prevents denial-of-service attacks where an attacker could change/delete records for known (host, username) pairs if they have the masterkey, but removes the offline brute-force protection.</li>
</ul>
<p>This is a trade-off between account password availability and master password confidentiality.</p> <ul> <li><b></b><b>validate_password</b><b></b>: Stores a 5-bit check digit on the server that helps to detect most master password typos. If enabled, this setting decreases security slightly but is generally safe to enable.</li> <li><b></b><b>userlist</b><b></b> (default: enabled): This configuration setting allows a server operator to correlate records belonging to the same SPHINX user for the same online service. If multiple accounts on the same service are managed by the same SPHINX server, the server operator can detect when a userlist record is updated and which SPHINX record belongs to this operation. This leaks some information that can be used by an adversarial server operator to correlate records.</li>
</ul> <h3>Password Entry Example</h3>
<p>In this documentation, echo is used only for demonstration. For real usage, use getpwd(1) from the contrib directory if you are not interested in customizing or consider something like:</p>
<dl> 
 
<dd> <pre>echo GETPIN | pinentry | grep '^D' | cut -c3- | sphinx create username example.com ulsd 0
    </pre> </dd>
</dl>
<p>Using pinentry, you can enable double password input, and password quality checks. It’s quite versatile.</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>https://www.ctrlc.hu/~stef/blog/posts/sphinx.html</p>
<p>https://www.ctrlc.hu/~stef/blog/posts/oprf.html</p>
<p>https://github.com/stef/opaque-store/</p>
<p>oracle(1), getpwd(1), opaquestore(1)</p>
