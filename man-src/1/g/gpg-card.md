---
title: "gpg-card(1)"
name: "gpg-card"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-card/"
description: "gpg-card – Administrate Smart Cards"
---

<p><b>gpg-card</b> - Administrate Smart Cards</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-card [options]
gpg-card [options] command { -- command }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gpg-card</b> is used to administrate smart cards and USB tokens. It provides a superset of features from <b>gpg</b> <b>--card-edit</b> an can be considered a frontend to <b>scdaemon</b> which is a daemon started by <b>gpg-agent</b> to handle smart cards.</p>
<p>If <b>gpg-card</b> is invoked without commands an interactive mode is used.</p>
<p>If <b>gpg-card</b> is invoked with one or more commands the same commands as available in the interactive mode are run from the command line. These commands need to be delimited with a double-dash. If a double-dash or a shell specific character is required as part of a command the entire command needs to be put in quotes. If one of those commands returns an error the remaining commands are not anymore run unless the command was prefixed with a single dash.</p>
<p>A list of commands is available by using the command <b>help</b> and a brief description of each command is printed by using <b>help CMD</b>. See the section COMMANDS for a full description.</p>
<p>See the NOTES sections for instructions pertaining to specific cards or card applications.</p>
 <h2>COMMANDS</h2>
<p><b>gpg-card</b> understands the following commands, which have options of their own. The pseudo-option ‘--’ can be used to separate command options from arguments; if this pseudo option is used on the command line the entire command with options and arguments must be quoted, so that it is not mixed up with the ‘--’ as used on the command line to separate commands. Note that a short online help is available for all commands by prefixing them with ``help''. Command completion in the interactive mode is also supported.</p>

<dl> 
<dt><b>AUTHENTICATE [--setkey] [--raw] [&lt; <i>file</i>]|<i>key</i>]</b></dt> 
 
<dt><b>AUTH</b></dt> 
<dd>Authenticate to the card. Perform a mutual authentication either by reading the key from <i>file</i> or by taking it from the command line as <i>key</i>. Without the option <b>--raw</b> the key is expected to be hex encoded. To install a new administration key <b>--setkey</b> is used; this requires a prior authentication with the old key. This is used with PIV cards.   </dd> 
<dt><b>CAFPR [--clear] N</b></dt> 
<dd>Change the CA fingerprint number N of an OpenPGP card. N must be in the range 1 to 3. The option <b>--clear</b> clears the specified CA fingerprint N or all of them if N is 0 or not given.  </dd> 
<dt><b>FACTORY-RESET</b></dt> 
<dd>Do a complete reset of some OpenPGP and PIV cards. This command deletes all data and keys and resets the PINs to their default. Don't worry, you need to confirm before the command proceeds.  </dd> 
<dt><b>FETCH</b></dt> 
<dd>Retrieve a key using the URL data object of an OpenPGP card or if that is missing using the stored fingerprint.  </dd> 
<dt><b>FORCESIG</b></dt> 
<dd>Toggle the forcesig flag of an OpenPGP card.  </dd> 
<dt><b>GENERATE [--force] [--algo=<i>algo</i>{+<i>algo2</i>}] <i>keyref</i></b></dt> 
<dd>Create a new key on a card. Use <b>--force</b> to overwrite an existing key. Use &quot;help&quot; for <i>algo</i> to get a list of known algorithms. For OpenPGP cards several algos may be given. Note that the OpenPGP key generation is done interactively unless <b>--algo</b> or <i>keyref</i> are given.  </dd> 
<dt><b>KDF-SETUP</b></dt> 
<dd>Prepare the OpenPGP card KDF feature for this card.  </dd> 
<dt><b>LANG [--clear]</b></dt> 
<dd>Change the language info for the card. This info can be used by applications for a personalized greeting. Up to 4 two-digit language identifiers can be entered as a preference. The option <b>--clear</b> removes all identifiers. GnuPG does not use this info.  </dd> 
<dt><b>LIST [--cards] [--apps] [--info] [--no-key-lookup] [<i>n</i>] [<i>app</i>]</b></dt> 
 
<dt><b>L</b></dt> 
<dd>This command reads all information from the current card and display them in a human readable format. The first section shows generic information vaialable for all cards. The next section shows information pertaining to keys which depend on the actual card and application. <p>With <i>n</i> given select and list the n-th card; with <i>app</i> also given select that application. To select an <i>app</i> on the current card use &quot;-&quot; for <i>n</i>. The serial number of the card may be used instead of <i>n</i>.</p> <p>The option <b>--cards</b> lists the serial numbers of available cards. The option <b>--apps</b> lists all card applications. The option <b>--info</b> selects a card and prints its serial number. The option <b>--no-key-lookup</b> suppresses the listing of matching OpenPGP or X.509 keys.</p>   </dd> 
<dt><b>LOGIN [--clear] [&lt; <i>file</i>]</b></dt> 
<dd>Set the login data object of OpenPGP cards. If <i>file</i> is given the data is is read from that file. This allows one to store binary data in the login field. The option <b>--clear</b> deletes the login data object.  </dd> 
<dt><b>NAME [--clear]</b></dt> 
<dd>Set the name field of an OpenPGP card. With option <b>--clear</b> the stored name is cleared off the card.  </dd> 
<dt><b>PASSWD [--reset|--nullpin] [<i>pinref</i>]</b></dt> 
<dd>Change or unblock the PINs. Note that in interactive mode and without a <i>pinref</i> a menu is presented for certain cards.&quot; In non-interactive mode and without a <i>pinref</i> a default value i used for these cards. The option <b>--reset</b> is used with TCOS cards to reset the PIN using the PUK or vice versa; the option <i>--nullpin</i> is used for these cards to set the initial PIN.  </dd> 
<dt><b>PRIVATEDO [--clear] <i>n</i> [&lt; <i>file</i>]</b></dt> 
<dd>Change the private data object <i>n</i> of an OpenPGP card. <i>n</i> must be in the range 1 to 4. If <i>file</i> is given the data is is read from that file. The option <b>--clear</b> clears the data.  </dd> 
<dt><b>QUIT</b></dt> 
 
<dt><b>Q</b></dt> 
<dd>Stop processing and terminate <b>gpg-card</b>.  </dd> 
<dt><b>READCERT [--openpgp] <i>certref</i> &gt; <i>file</i></b></dt> 
<dd>Read the certificate for key <i>certref</i> and store it in <i>file</i>. With option <b>--openpgp</b> an OpenPGP keyblock wrapped in a dedicated CMS content type (OID=1.3.6.1.4.1.11591.2.3.1) is expected and extracted to <i>file</i>. Note that for current OpenPGP cards a certificate may only be available at the <i>certref</i> &quot;OPENPGP.3&quot;.  </dd> 
<dt><b>RESET</b></dt> 
<dd>Send a reset to the card daemon.  </dd> 
<dt><b>SALUTATION [--clear]</b></dt> 
 
<dt><b>SALUT</b></dt> 
<dd>Change the salutation info for the card. This info can be used by applications for a personalized greeting. The option <b>--clear</b> removes this data object. GnuPG does not use this info.  </dd> 
<dt><b>UIF <i>N</i> [on|off|permanent]</b></dt> 
<dd>Change the User Interaction Flag. That flags tells whether the confirmation button of a token shall be used. <i>n</i> must in the range 1 to 3. &quot;permanent&quot; is the same as &quot;on&quot; but the flag can't be changed anmore.  </dd> 
<dt><b>UNBLOCK</b></dt> 
<dd>Unblock a PIN using a PUK or Reset Code. Note that OpenPGP cards prior to version 2 can't use this; instead the <b>PASSWD</b> can be used to set a new PIN.  </dd> 
<dt><b>URL [--clear]</b></dt> 
<dd>Set the URL data object of an OpenPGP card. That data object can be used by by <b>gpg</b>'s <b>--fetch</b> command to retrieve the full public key. The option <b>--clear</b> deletes the content of that data object.  </dd> 
<dt><b>VERIFY [<i>chvid</i>]</b></dt> 
<dd>Verify the PIN identified by <i>chvid</i> or the default PIN.  </dd> 
<dt><b>WRITECERT <i>certref</i> &lt; <i>file</i></b></dt> 
 
<dt><b>WRITECERT --openpgp <i>certref</i> [&lt; <i>file</i>|<i>fpr</i>]</b></dt> 
 
<dt><b>WRITECERT --clear <i>certref</i></b></dt> 
<dd>Write a certificate to the card under the id <i>certref</i>. The option <b>--clear</b> removes the certificate from the card. The option <b>--openpgp</b> expects an OpenPGP keyblock and stores it encapsulated in a CMS container; the keyblock is taken from <i>file</i> or directly from the OpenPGP key identified by fingerprint <i>fpr</i>.  </dd> 
<dt><b>WRITEKEY [--force] <i>keyref</i> <i>keygrip</i></b></dt> 
<dd>Write a private key object identified by <i>keygrip</i> to the card under the id <i>keyref</i>. Option <b>--force</b> allows overwriting an existing key.  </dd> 
<dt><b>CHECKKEYS [--ondisk] [--delete-clear-copy] [--delete-protected-copy]</b></dt> 
<dd>Print a list of keys noticed on all inserted cards. With <b>--ondisk</b> only smartcard keys with a copy on disk are listed. With <b>--delete-clear-copy</b> copies of smartcard keys stored on disk without any protection will be deleted. With <b>--delete-protected-copy</b> password protected copies of smartcard keys stored on disk will be deleted. <p>This command creates missing shadow keys. The delete options print the status of the keys before they are deleted.</p> <p>The format of the output is:</p> </dd>
</dl> <dl> 
<dt><b>Serial number</b></dt> 
<dd>A hex-string with the serial number of the card.</dd> 
<dt><b>Type</b></dt> 
<dd>This gives the type of the card's application. For example &quot;OpenPGP&quot; or &quot;PIV&quot;.</dd> 
<dt><b>Keygrip</b></dt> 
<dd>A hex-string identifying a key.</dd> 
<dt><b>Keyref</b></dt> 
<dd>The application slot where the key is stored on the card. For example &quot;OpenPGP.1&quot;</dd> 
<dt><b>Status</b></dt> 
<dd>The status of the key. The most common value is &quot;shadowed&quot; for a key where only the public key along with the card's serial number is stored on the disk. The value &quot;clear&quot; indicates that a copy of the card's key is stored unprotected on disk. The value &quot;protected&quot; indicated that a copy of the car's key is stored on disk but is protected by a password. The value &quot;error&quot; may also be shown if there was a problem reading information from the card.</dd>
</dl> 
<dl> 
<dt><b>YUBIKEY <i>cmd</i> <i>args</i></b></dt> 
<dd>Various commands pertaining to Yubikey tokens with <i>cmd</i> being:</dd>
</dl> <dl> 
<dt><b>LIST</b></dt> 
<dd>List supported and enabled Yubikey applications.</dd> 
<dt><b>ENABLE usb|nfc|all [otp|u2f|opgp|piv|oath|fido2|all]</b></dt> 
 
<dt><b>DISABLE</b></dt> 
<dd>Enable or disable the specified or all applications on the given interface.</dd>
</dl>  <h2>NOTES (OPENPGP)</h2>
<p>The support for OpenPGP cards in <b>gpg-card</b> is not yet complete. For missing features, please continue to use <b>gpg</b> <b>--card-edit</b>.</p>
 <h2>NOTES (PIV)</h2>
<p>GnuPG has support for PIV cards (``Personal Identity Verification'' as specified by NIST Special Publication 800-73-4). This section describes how to initialize (personalize) a fresh Yubikey token featuring the PIV application (requires Yubikey-5). We assume that the credentials have not yet been changed and thus are:</p>
<dl> 
<dt><b>Authentication key</b></dt> 
<dd>This is a 24 byte key described by the hex string <br/> <b>010203040506070801020304050607080102030405060708</b>.</dd> 
<dt><b>PIV Application PIN</b></dt> 
<dd>This is the string <b>123456</b>.</dd> 
<dt><b>PIN Unblocking Key</b></dt> 
<dd>This is the string <b>12345678</b>.</dd>
</dl>
<p>See the example section on how to change these defaults. For production use it is important to use secure values for them. Note that the Authentication Key is not queried via the usual Pinentry dialog but needs to be entered manually or read from a file. The use of a dedicated machine to personalize tokens is strongly suggested.</p>
<p>To see what is on the card, the command <b>list</b> can be given. We will use the interactive mode in the following (the string <i>gpg/card&gt;</i> is the prompt). An example output for a fresh card is:</p>
 <pre>gpg/card&gt; list
Reader ...........: 1050:0407:X:0
Card type ........: yubikey
Card firmware ....: 5.1.2
Serial number ....: D2760001240102010006090746250000
Application type .: OpenPGP
Version ..........: 2.1
[...]</pre> <p>It can be seen by the ``Application type'' line that GnuPG selected the OpenPGP application of the Yubikey. This is because GnuPG assigns the highest priority to the OpenPGP application. To use the PIV application of the Yubikey several methods can be used:</p>
<p>With a Yubikey 5 or later the OpenPGP application on the Yubikey can be disabled:</p>
 <pre>gpg/card&gt; yubikey disable all opgp
gpg/card&gt; yubikey list
Application  USB    NFC
-----------------------
OTP          yes    yes
U2F          yes    yes
OPGP         no     no
PIV          yes    no
OATH         yes    yes
FIDO2        yes    yes
gpg/card&gt; reset</pre> <p>The <b>reset</b> is required so that the GnuPG system rereads the card. Note that disabled applications keep all their data and can at any time be re-enabled (use ‘help yubikey’).</p>
<p>Another option, which works for all Yubikey versions, is to disable the support for OpenPGP cards in scdaemon. This is done by adding the line</p>
 <pre>disable-application openpgp</pre> <p>to ‘<i>~/.gnupg/scdaemon.conf</i>’ and by restarting scdaemon, either by killing the process or by using ‘gpgconf --kill scdaemon’. Finally the default order in which card applications are tried by scdaemon can be changed. For example to prefer PIV over OpenPGP it is sufficient to add</p>
 <pre>application-priority piv</pre> <p>to ‘<i>~/.gnupg/scdaemon.conf</i>’ and to restart <b>scdaemon</b>. This has an effect only on tokens which support both, PIV and OpenPGP, but does not hamper the use of OpenPGP only tokens.</p>
<p>With one of these methods employed the <b>list</b> command of <b>gpg-card</b> shows this:</p>
 <pre>gpg/card&gt; list
Reader ...........: 1050:0407:X:0
Card type ........: yubikey
Card firmware ....: 5.1.2
Serial number ....: FF020001008A77C1
Application type .: PIV
Version ..........: 1.0
Displayed s/n ....: yk-9074625
PIN usage policy .: app-pin
PIN retry counter : - 3 -
PIV authentication: [none]
      keyref .....: PIV.9A
Card authenticat. : [none]
      keyref .....: PIV.9E
Digital signature : [none]
      keyref .....: PIV.9C
Key management ...: [none]
      keyref .....: PIV.9D</pre> <p>In case several tokens are plugged into the computer, gpg-card will show only one. To show another token the number of the token (0, 1, 2, ...) can be given as an argument to the <b>list</b> command. The command ‘list --cards’ prints a list of all inserted tokens.</p>
<p>Note that the ``Displayed s/n'' is printed on the token and also shown in Pinentry prompts asking for the PIN. The four standard key slots are always shown, if other key slots are initialized they are shown as well. The <i>PIV authentication</i> key (internal reference <i>PIV.9A</i>) is used to authenticate the card and the card holder. The use of the associated private key is protected by the Application PIN which needs to be provided once and the key can the be used until the card is reset or removed from the reader or USB port. GnuPG uses this key with its <i>Secure Shell</i> support. The <i>Card</i> <i>authentication</i> key (<i>PIV.9E</i>) is also known as the CAK and used to support physical access applications. The private key is not protected by a PIN and can thus immediately be used. The <i>Digital</i> <i>signature</i> key (<i>PIV.9C</i>) is used to digitally sign documents. The use of the associated private key is protected by the Application PIN which needs to be provided for each signing operation. The <i>Key management</i> key (<i>PIV.9D</i>) is used for encryption. The use of the associated private key is protected by the Application PIN which needs to be provided only once so that decryption operations can then be done until the card is reset or removed from the reader or USB port.</p>
<p>We now generate three of the four keys. Note that GnuPG does currently not use the the <i>Card authentication</i> key; however, that key is mandatory by the PIV standard and thus we create it too. Key generation requires that we authenticate to the card. This can be done either on the command line (which would reveal the key):</p>
 <pre>gpg/card&gt; auth 010203040506070801020304050607080102030405060708</pre> <p>or by reading the key from a file. That file needs to consist of one LF terminated line with the hex encoded key (as above):</p>
 <pre>gpg/card&gt; auth &lt; myauth.key</pre> <p>As usual ‘help auth’ gives help for this command. An error message is printed if a non-matching key is used. The authentication is valid until a reset of the card or until the card is removed from the reader or the USB port. Note that that in non-interactive mode the ‘&lt;’ needs to be quoted so that the shell does not interpret it as a its own redirection symbol.</p>

<p>Here are the actual commands to generate the keys:</p>
 <pre>gpg/card&gt; generate --algo=nistp384 PIV.9A
PIV card no. yk-9074625 detected
gpg/card&gt; generate --algo=nistp256 PIV.9E
PIV card no. yk-9074625 detected
gpg/card&gt; generate --algo=rsa2048 PIV.9C
PIV card no. yk-9074625 detected</pre> <p>If a key has already been created for one of the slots an error will be printed; to create a new key anyway the option ‘--force’ can be used. Note that only the private and public keys have been created but no certificates are stored in the key slots. In fact, GnuPG uses its own non-standard method to store just the public key in place of the the certificate. Other application will not be able to make use these keys until <b>gpgsm</b> or another tool has been used to create and store the respective certificates. Let us see what the list command now shows:</p>
 <pre>gpg/card&gt; list
Reader ...........: 1050:0407:X:0
Card type ........: yubikey
Card firmware ....: 5.1.2
Serial number ....: FF020001008A77C1
Application type .: PIV
Version ..........: 1.0
Displayed s/n ....: yk-9074625
PIN usage policy .: app-pin
PIN retry counter : - 3 -
PIV authentication: 213D1825FDE0F8240CB4E4229F01AF90AC658C2E
      keyref .....: PIV.9A  (auth)
      algorithm ..: nistp384
Card authenticat. : 7A53E6CFFE7220A0E646B4632EE29E5A7104499C
      keyref .....: PIV.9E  (auth)
      algorithm ..: nistp256
Digital signature : 32A6C6FAFCB8421878608AAB452D5470DD3223ED
      keyref .....: PIV.9C  (sign,cert)
      algorithm ..: rsa2048
Key management ...: [none]
      keyref .....: PIV.9D</pre> <p>The primary information for each key is the <i>keygrip</i>, a 40 byte hex-string identifying the key. This keygrip is a unique identifier for the specific parameters of a key. It is used by <b>gpg-agent</b> and other parts of GnuPG to associate a private key to its protocol specific certificate format (X.509, OpenPGP, or SecureShell). Below the keygrip the key reference along with the key usage capabilities are show. Finally the algorithm is printed in the format used by <b></b> {gpg}. At that point no other information is shown because for these new keys gpg won't be able to find matching certificates.</p>
<p>Although we could have created the <i>Key management</i> key also with the generate command, we will create that key off-card so that a backup exists. To accomplish this a key needs to be created with either <b>gpg</b> or <b>gpgsm</b> or imported in one of these tools. In our example we create a self-signed X.509 certificate (exit the gpg-card tool, first):</p>
 <pre>$ gpgsm --gen-key -o encr.crt
   (1) RSA
   (2) Existing key
   (3) Existing key from card
Your selection? 1
What keysize do you want? (3072) 2048
Requested keysize is 2048 bits
Possible actions for a RSA key:
   (1) sign, encrypt
   (2) sign
   (3) encrypt
Your selection? 3
Enter the X.509 subject name: CN=Encryption key for yk-9074625,O=example,C=DE
Enter email addresses (end with an empty line):
&gt; otto@example.net
&gt;
Enter DNS names (optional; end with an empty line):
&gt;
Enter URIs (optional; end with an empty line):
&gt;
Create self-signed certificate? (y/N) y
These parameters are used:
    Key-Type: RSA
    Key-Length: 2048
    Key-Usage: encrypt
    Serial: random
    Name-DN: CN=Encryption key for yk-9074625,O=example,C=DE
    Name-Email: otto@example.net
Proceed with creation? (y/N)
Now creating self-signed certificate.  This may take a while ...
gpgsm: about to sign the certificate for key: &amp;34798AAFE0A7565088101CC4AE31C5C8C74461CB
gpgsm: certificate created
Ready.
$ gpgsm --import encr.crt
gpgsm: certificate imported
gpgsm: total number processed: 1
gpgsm:               imported: 1</pre> <p>Note the last step which imported the created certificate. If you you instead created a certificate signing request (CSR) instead of a self-signed certificate and sent this off to a CA you would do the same import step with the certificate received from the CA. Take note of the keygrip (prefixed with an ampersand) as shown during the certificate creation or listed it again using ‘gpgsm --with-keygrip -k otto@example.net’. Now to move the key and certificate to the card start <b>gpg-card</b> again and enter:</p>
 <pre>gpg/card&gt; writekey PIV.9D 34798AAFE0A7565088101CC4AE31C5C8C74461CB
gpg/card&gt; writecert PIV.9D &lt; encr.crt</pre> <p>If you entered a passphrase to protect the private key, you will be asked for it via the Pinentry prompt. On success the key and the certificate has been written to the card and a <b>list</b> command shows:</p>
 <pre>[...]
Key management ...: 34798AAFE0A7565088101CC4AE31C5C8C74461CB
      keyref .....: PIV.9D  (encr)
      algorithm ..: rsa2048
      used for ...: X.509
        user id ..: CN=Encryption key for yk-9074625,O=example,C=DE
        user id ..: &lt;otto@example.net&gt;</pre> <p>In case the same key (identified by the keygrip) has been used for several certificates you will see several ``used for'' parts. With this the encryption key is now fully functional and can be used to decrypt messages encrypted to this certificate. <b>Take care:</b> the original key is still stored on-disk and should be moved to a backup medium. This can simply be done by copying the file ‘<i>34798AAFE0A7565088101CC4AE31C5C8C74461CB.key</i>’ from the directory ‘<i>~/.gnupg/private-keys-v1.d/</i>’ to the backup medium and deleting the file at its original place.</p>
<p>The final example is to create a self-signed certificate for digital signatures. Leave <b>gpg-card</b> using <b>quit</b> or by pressing Control-D and use gpgsm:</p>
 <pre>$ gpgsm --learn
$ gpgsm --gen-key -o sign.crt
Please select what kind of key you want:
   (1) RSA
   (2) Existing key
   (3) Existing key from card
Your selection? 3
Serial number of the card: FF020001008A77C1
Available keys:
   (1) 213D1825FDE0F8240CB4E4229F01AF90AC658C2E PIV.9A nistp384
   (2) 7A53E6CFFE7220A0E646B4632EE29E5A7104499C PIV.9E nistp256
   (3) 32A6C6FAFCB8421878608AAB452D5470DD3223ED PIV.9C rsa2048
   (4) 34798AAFE0A7565088101CC4AE31C5C8C74461CB PIV.9D rsa2048
Your selection? 3
Possible actions for a RSA key:
   (1) sign, encrypt
   (2) sign
   (3) encrypt
Your selection? 2
Enter the X.509 subject name: CN=Signing key for yk-9074625,O=example,C=DE
Enter email addresses (end with an empty line):
&gt; otto@example.net
&gt;
Enter DNS names (optional; end with an empty line):
&gt;
Enter URIs (optional; end with an empty line):
&gt;
Create self-signed certificate? (y/N)
These parameters are used:
    Key-Type: card:PIV.9C
    Key-Length: 1024
    Key-Usage: sign
    Serial: random
    Name-DN: CN=Signing key for yk-9074625,O=example,C=DE
    Name-Email: otto@example.net
Proceed with creation? (y/N) y
Now creating self-signed certificate.  This may take a while ...
gpgsm: about to sign the certificate for key: &amp;32A6C6FAFCB8421878608AAB452D5470DD3223ED
gpgsm: certificate created
Ready.
$ gpgsm --import sign.crt
gpgsm: certificate imported
gpgsm: total number processed: 1
gpgsm:               imported: 1</pre> <p>The use of ‘gpgsm --learn’ is currently necessary so that gpg-agent knows what keys are available on the card. The need for this command will eventually be removed. The remaining commands are similar to the creation of an on-disk key. However, here we select the ‘Digital signature’ key. During the creation process you will be asked for the Application PIN of the card. The final step is to write the certificate to the card using <b>gpg-card</b>:</p>
 <pre>gpg/card&gt; writecert PIV.9C &lt; sign.crt</pre> <p>By running list again we will see the fully initialized card:</p>
 <pre>Reader ...........: 1050:0407:X:0
Card type ........: yubikey
Card firmware ....: 5.1.2
Serial number ....: FF020001008A77C1
Application type .: PIV
Version ..........: 1.0
Displayed s/n ....: yk-9074625
PIN usage policy .: app-pin
PIN retry counter : - [verified] -
PIV authentication: 213D1825FDE0F8240CB4E4229F01AF90AC658C2E
      keyref .....: PIV.9A  (auth)
      algorithm ..: nistp384
Card authenticat. : 7A53E6CFFE7220A0E646B4632EE29E5A7104499C
      keyref .....: PIV.9E  (auth)
      algorithm ..: nistp256
Digital signature : 32A6C6FAFCB8421878608AAB452D5470DD3223ED
      keyref .....: PIV.9C  (sign,cert)
      algorithm ..: rsa2048
      used for ...: X.509
        user id ..: CN=Signing key for yk-9074625,O=example,C=DE
        user id ..: &lt;otto@example.net&gt;
Key management ...: 34798AAFE0A7565088101CC4AE31C5C8C74461CB
      keyref .....: PIV.9D  (encr)
      algorithm ..: rsa2048
      used for ...: X.509
        user id ..: CN=Encryption key for yk-9074625,O=example,C=DE
        user id ..: &lt;otto@example.net&gt;</pre> <p>It is now possible to sign and to encrypt with this card using gpgsm and to use the ‘PIV authentication’ key with ssh:</p>
 <pre>$ ssh-add -l
384 SHA256:0qnJ0Y0ehWxKcx2frLfEljf6GCdlO55OZed5HqGHsaU cardno:yk-9074625 (ECDSA)</pre> <p>As usual use ssh-add with the uppercase ‘-L’ to list the public ssh key. To use the certificates with Thunderbird or Mozilla, please consult the Scute manual for details.</p>
<p>If you want to use the same PIV keys also for OpenPGP (for example on a Yubikey to avoid switching between OpenPGP and PIV), this is also possible:</p>
 <pre>$ gpgsm --learn
$ gpg --full-gen-key
Please select what kind of key you want:
   (1) RSA and RSA (default)
   (2) DSA and Elgamal
   (3) DSA (sign only)
   (4) RSA (sign only)
  (14) Existing key from card
Your selection? 14
Serial number of the card: FF020001008A77C1
Available keys:
   (1) 213D1825FDE0F8240CB4E4229F01AF90AC658C2E PIV.9A nistp384 (auth)
   (2) 7A53E6CFFE7220A0E646B4632EE29E5A7104499C PIV.9E nistp256 (auth)
   (3) 32A6C6FAFCB8421878608AAB452D5470DD3223ED PIV.9C rsa2048 (cert,sign)
   (4) 34798AAFE0A7565088101CC4AE31C5C8C74461CB PIV.9D rsa2048 (encr)
Your selection? 3
Please specify how long the key should be valid.
         0 = key does not expire
      &lt;n&gt;  = key expires in n days
      &lt;n&gt;w = key expires in n weeks
      &lt;n&gt;m = key expires in n months
      &lt;n&gt;y = key expires in n years
Key is valid for? (0)
Key does not expire at all
Is this correct? (y/N) y
GnuPG needs to construct a user ID to identify your key.
Real name:
Email address: otto@example.net
Comment:
You selected this USER-ID:
    &quot;otto@example.net&quot;
Change (N)ame, (C)omment, (E)mail or (O)kay/(Q)uit? o
gpg: key C3AFA9ED971BB365 marked as ultimately trusted
gpg: revocation certificate stored as '[...]D971BB365.rev'
public and secret key created and signed.
Note that this key cannot be used for encryption.  You may want to use
the command &quot;--edit-key&quot; to generate a subkey for this purpose.
pub   rsa2048 2019-04-04 [SC]
      7F899AE2FB73159DD68A1B20C3AFA9ED971BB365
uid                      otto@example.net</pre> <p>Note that you will be asked two times to enter the PIN of your PIV card. If you run <b>gpg</b> in <b>--expert</b> mode you will also ge given the option to change the usage flags of the key. The next typescript shows how to add the encryption subkey:</p>
 <pre>$ gpg --edit-key 7F899AE2FB73159DD68A1B20C3AFA9ED971BB365
Secret key is available.
sec  rsa2048/C3AFA9ED971BB365
     created: 2019-04-04  expires: never       usage: SC
     card-no: FF020001008A77C1
     trust: ultimate      validity: ultimate
[ultimate] (1). otto@example.net
gpg&gt; addkey
Secret parts of primary key are stored on-card.
Please select what kind of key you want:
   (3) DSA (sign only)
   (4) RSA (sign only)
   (5) Elgamal (encrypt only)
   (6) RSA (encrypt only)
  (14) Existing key from card
Your selection? 14
Serial number of the card: FF020001008A77C1
Available keys:
   (1) 213D1825FDE0F8240CB4E4229F01AF90AC658C2E PIV.9A nistp384 (auth)
   (2) 7A53E6CFFE7220A0E646B4632EE29E5A7104499C PIV.9E nistp256 (auth)
   (3) 32A6C6FAFCB8421878608AAB452D5470DD3223ED PIV.9C rsa2048 (cert,sign)
   (4) 34798AAFE0A7565088101CC4AE31C5C8C74461CB PIV.9D rsa2048 (encr)
Your selection? 4
Please specify how long the key should be valid.
         0 = key does not expire
      &lt;n&gt;  = key expires in n days
      &lt;n&gt;w = key expires in n weeks
      &lt;n&gt;m = key expires in n months
      &lt;n&gt;y = key expires in n years
Key is valid for? (0)
Key does not expire at all
Is this correct? (y/N) y
Really create? (y/N) y
sec  rsa2048/C3AFA9ED971BB365
     created: 2019-04-04  expires: never       usage: SC
     card-no: FF020001008A77C1
     trust: ultimate      validity: ultimate
ssb  rsa2048/7067860A98FCE6E1
     created: 2019-04-04  expires: never       usage: E
     card-no: FF020001008A77C1
[ultimate] (1). otto@example.net
gpg&gt; save</pre> <p>Now you can use your PIV card also with <b>gpg</b>.</p>

 <h2>OPTIONS</h2>
<p><b>gpg-card</b> understands these options:</p>

<dl> 
<dt><b>--with-colons</b></dt> 
<dd>This option has currently no effect.  </dd> 
<dt><b>--status-fd <i>n</i></b></dt> 
<dd>Write special status strings to the file descriptor <i>n</i>. This program returns only the status messages SUCCESS or FAILURE which are helpful when the caller uses a double fork approach and can't easily get the return code of the process.  </dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable extra informational output.  </dd> 
<dt><b>--quiet</b></dt> 
<dd>Disable almost all informational output.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print version of the program and exit.  </dd> 
<dt><b>--help</b></dt> 
<dd>Display a brief help page and exit.  </dd> 
<dt><b>--no-autostart</b></dt> 
<dd>Do not start the gpg-agent if it has not yet been started and its service is required. This option is mostly useful on machines where the connection to gpg-agent has been redirected to another machines.  </dd> 
<dt><b>--no-history</b></dt> 
<dd>In interactive mode the command line history is usually saved and restored to and from a file below the GnuPG home directory. This option inhibits the use of that file.  </dd> 
<dt><b>--agent-program <i>file</i></b></dt> 
<dd>Specify the agent program to be started if none is running. The default value is determined by running <b>gpgconf</b> with the option <b>--list-dirs</b>.  </dd> 
<dt><b>--gpg-program <i>file</i></b></dt> 
<dd>Specify a non-default gpg binary to be used by certain commands.  </dd> 
<dt><b>--gpgsm-program <i>file</i></b></dt> 
<dd>Specify a non-default gpgsm binary to be used by certain commands.  </dd> 
<dt><b>--chuid <i>uid</i></b></dt> 
<dd>Change the current user to <i>uid</i> which may either be a number or a name. This can be used from the root account to run gpg-card for another user. If <i>uid</i> is not the current UID a standard PATH is set and the envvar GNUPGHOME is unset. To override the latter the option <b>--homedir</b> can be used. This option has only an effect when used on the command line. This option has currently no effect at all on Windows.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-scdaemon/">scdaemon</a></b>(1)</p>
