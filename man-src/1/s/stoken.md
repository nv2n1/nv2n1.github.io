---

title: "stoken(1)"
name: "stoken"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stoken/"
description: "stoken – software token for cryptographic authentication"
---

<p>stoken – software token for cryptographic authentication</p> <h2>SYNOPSIS</h2>
<p>stoken [tokencode] [--stdin] [--force] [--next] [opts]</p><p>stoken import {--file=file | --token=token_string} [--force] [opts]</p><p>stoken setpin [opts]</p><p>stoken setpass [opts]</p><p>stoken show [--seed] [opts]</p><p>stoken export [{--blocks | --iphone | --android | --v3 | --sdtid | --qr=file.png | --show-qr}] [opts]</p><p>stoken issue [--template=file]</p><p>stoken help</p><p>stoken version</p><h2>DESCRIPTION</h2>
<p><b>stoken</b> is a software token compatible with RSA SecurID 128-bit (AES) tokens. The command-line interface provides facilities for importing new tokens, displaying the current tokencode, encrypting the seed with a user-specified password, storing the user's PIN alongside the token, and viewing or exporting the token data.</p> <h2>BASIC USAGE</h2>
<p>Use <b>stoken import</b> to decode a token string and write it into <i>~/.stokenrc</i>. This may prompt for a device ID and/or password, depending on what options your administrator used to create the token. The token string can be provided on the command line, or read from a text file.</p>
<p><b>stoken</b> will autodetect the following types of token strings:</p>
<dl> 
<dt><b>286510182209303756117707012447003320623006...</b></dt> 
 
<dt><b>29658-21098-45467-64675-65731-01441-11337...</b></dt> 
<dd>Pure numeric (81-digit) &quot;ctf&quot; (compressed token format) strings, with or without dashes. These may have been furnished as-is, or they could have been derived from an <i>sdtid</i> file by the RSA <i>TokenConverter</i> program.</dd> 
<dt><b>com.rsa.securid.iphone://ctf?ctfData=229639330774927764401...</b></dt> 
<dd>iPhone-compatible token strings.</dd> 
<dt><b>http://127.0.0.1/securid/ctf?ctfData=250494932146245277466...</b></dt> 
 
<dt><b>http://127.0.0.1/securid/ctf?ctfData=AwAAfBc3QSopPxxjLGnxf...</b></dt> 
<dd>Android-compatible token strings.</dd> 
<dt><b>&lt;?xml version=...</b></dt> 
<dd>RSA <i>sdtid</i>-formatted XML files. These should be imported from a file: <b>stoken import --file=FILE.SDTID</b>.</dd>
</dl>
<p>Tokens supplied as QR codes can be converted back to standard URIs by running <b><a href="/docs/linux/man/1-zbarimg/">zbarimg</a></b>(1) on the image file.</p>
<p>The device ID, if used, can be viewed in the &quot;about&quot; menu for the RSA soft token app on the phone. Numeric ctf strings and smartphone tokens bound to a device ID contain a seed that is encrypted using the device ID, so the ID must be furnished before stoken can successfully import the token. <i>sdtid</i> files can be imported without knowledge of the device ID, as long as the password (if any) is known.</p>
<p>By default, <b>stoken import</b> will refuse to overwrite an existing token in <i>~/.stokenrc</i>. The <b>--force</b> switch overrides this check.</p>
<p><b>stoken import</b> will normally prompt for a new password, which is used to encrypt the seed before storing it in <i>~/.stokenrc</i>. This can be bypassed by entering an empty password, or specifying <b>--new-password=''</b> on the command line. It is recommended to choose a longer, hard-to-guess passphrase for this purpose.</p>
<p>After a token has been imported, running <b>stoken</b> with no arguments will prompt for any required password or PIN, then display the current tokencode.</p>
<p>Tokencodes are computed from the raw (decrypted) seed data, the current time of day, and the PIN. If the same seed is installed on multiple devices, they should all produce identical tokencodes. If they do not, double-check the timezone setting and consider using NTP to synchronize the system time to a known good source.</p>
<p><b>stoken setpin</b> can be used to save the PIN in <i>~/.stokenrc</i>. Not all tokens will require a PIN; this can be configured by the SecurID administrator when generating new tokens. Setting an empty PIN will remove the PIN from <i>~/.stokenrc</i> so that the user will be prompted every time it is required. See the <b>SECURITY CONSIDERATIONS</b> section below for additional details.</p>
<p><b>stoken setpass</b> encrypts the seed and PIN (if present) in <i>~/.stokenrc</i> with a user-selectable password or passphrase. If an empty password is entered, the password will be removed. See the <b>SECURITY CONSIDERATIONS</b> section below for additional details.</p> <h2>VIEWING TOKENS</h2>
<p><b>stoken show</b> displays information about the current token, typically read from <i>~/.stokenrc</i>. The <b>--seed</b> option displays the encrypted and decrypted seed bytes (which should be treated as sensitive data, as they can be used to derive tokencodes).</p>
<p><b>stoken export</b> translates the current token into a format suitable for importation to another device.</p>
<p><b>stoken issue</b> generates a new software token in XML <i>sdtid</i> format. A template file, itself in <i>sdtid</i> format, may be provided to override some or all of the human-readable fields. This would permit appropriate serial numbers, expiration dates, usernames, etc. to be specified. If Secret, Seed, or MAC fields are present in the template file, they will be ignored.</p> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>--rcfile=</b><i>file</i><b></b></dt> 
<dd>Use an alternate <i>.stokenrc</i> configuration file. This is typically used to support multiple tokens on the same user's UNIX account. Note that the <i>.stokenrc</i> file stores additional data (such as the PIN), so it cannot be parsed as a &quot;raw&quot; token string by <b>stoken --file</b>.</dd> 
<dt><b>--password=</b><i>password</i><b>, </b><b>-p</b><b> </b><i>password</i><b></b></dt> 
<dd>Use a password supplied from the command line, instead of prompting the user. See notes in <b>SECURITY CONSIDERATIONS</b> below.</dd> 
<dt><b>--pin=</b><i>pin</i><b>, </b><b>-n</b><b> </b><i>pin</i><b></b></dt> 
<dd>Use a PIN supplied from the command line, instead of prompting the user. See notes in <b>SECURITY CONSIDERATIONS</b> below. If you save your PIN in <i>~/.stokenrc</i>, note that <b>--pin=0000</b> is often required when activating a new soft token for the first time.</dd> 
<dt><b>--devid=</b><i>devid</i><b></b></dt> 
<dd>Use a device ID supplied from the command line to decrypt the token. A token can be bound to a class GUID device ID (i.e. a certain type of device, such as &quot;iPhone&quot; or &quot;Android&quot;), a unique device ID (one specific unit), or nothing. <b>stoken</b> will attempt to autodetect matches with a class GUID, but on rare occasions this results in false positives due to hash collisions. In these cases, the bound device ID should be specified on the command line to override autodetection.</dd>
</dl> <h2>EXPORT OPTIONS</h2>
<dl> 
<dt><b>--new-password=</b><i>password</i><b></b></dt> 
<dd>Supply the encryption password from the command line for operations that write out a token string or <i>.stokenrc</i> file: <b>import</b>, <b>export</b>, <b>setpass</b>, and <b>issue</b>. See notes in <b>SECURITY CONSIDERATIONS</b> below.</dd> 
<dt><b>--keep-password</b></dt> 
<dd>If the token in the <i>.stokenrc</i> file is protected with a password, retain the same password when exporting the token. By default, the <b>export</b> operation will not encrypt the token with a password; note that it may not be possible to enter all possible passwords on devices with limited text input capabilities (such as feature phones).</dd> 
<dt><b>--new-pin=</b><i>pin</i><b></b></dt> 
<dd>Supply a new PIN from the command line for the <b>setpin</b> operation. See notes in <b>SECURITY CONSIDERATIONS</b> below.</dd> 
<dt><b>--new-devid=</b><i>devid</i><b></b></dt> 
<dd>Used with the <b>export</b> or <b>issue</b> command to encrypt the new token with a specific device ID. This is only used for testing purposes.</dd> 
<dt><b>--blocks</b>, <b>--iphone</b>, <b>--android</b>, <b>--v3</b></dt> 
<dd>Used with the <b>export</b> command to select the output format. See examples in <b>BASIC USAGE</b>. By default, the <b>export</b> command will print an unformatted 81-digit string to standard output.</dd> 
<dt><b>--sdtid</b>, <b>--xml</b></dt> 
<dd>These options are synonyms. Both export a token to standard output in RSA's <i>sdtid</i> XML format.</dd> 
<dt><b>--qr=</b><i>file.png</i><b></b></dt> 
<dd>Encode the token as a QR code and write it to <i>file.png</i>. This requires the <b>qrencode</b> program to be installed.</dd> 
<dt><b>--show-qr</b></dt> 
<dd>Encode the token as a QR code and immediately display it on the screen. This requires the <b>qrencode</b> program to be installed. If the <b>QR_VIEWER</b> environment variable is set, <b>stoken</b> will use that program as the preferred viewer. Otherwise it will try to execute a few common Linux image viewers, and give up if none of them exist.</dd> 
<dt><b>--template=</b><i>file</i><b></b></dt> 
<dd>Used with the <b>export</b> or <b>issue</b> commands to override fields in the XML output. The template file should look like any standard <i>sdtid</i> file, but all fields are optional and will default to reasonably sane values if omitted. This can be used to force the output XML to use a specific serial number, user name, expiration date, etc. Correct MAC checksums will be (re)computed on the provided values. See the <i>examples</i> directory in the source distribution for more information.</dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--use-time=</b>{<i>unix_time</i>|<b>+</b><i>offset</i><b>|</b><b>-</b><i>offset</i><b>}</b></dt> 
<dd>Instead of generating a tokencode based on the current time of day, force a specific time, or adjust the current time based on a positive or negative offset (specified in seconds). This is only used for testing purposes.</dd> 
<dt><b>--next</b></dt> 
<dd>Generate the next tokencode instead of the current tokencode. For a 60-second token, this is equivalent to <b>--use-time=+60</b>.</dd> 
<dt><b>--stdin</b>, <b>-s</b></dt> 
<dd>When generating a tokencode that requires <i>either</i> a password or PIN, read the password or PIN as single line from standard input. This is intended to allow external programs to call <i>stoken</i> to generate single-use passwords without user intervention; see <b>NON-INTERACTIVE USE</b> below.</dd> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Override token expiration date checks (for <b>tokencode</b>) or token overwrite checks (for <b>import</b>).</dd> 
<dt><b>--batch</b>, <b>-b</b></dt> 
<dd>Abort with an error exit code if any user input is required. Intended for automated operation and testing.</dd> 
<dt><b>--file=</b><i>file</i><b></b></dt> 
<dd>Read a ctf string, an Android/iPhone URI, or an XML <i>sdtid</i> token from <i>file</i> instead of the <i>.stokenrc</i> configuration. Most <b>stoken</b> commands accept this flag, but it is expected that the typical user will save his token in <i>~/.stokenrc</i> instead of supplying it by hand on every invocation. Typically <b>--file</b> and <b>--token</b> are only used for the <b>import</b> command.</dd> 
<dt><b>--token=</b><i>token_string</i><b></b></dt> 
<dd>Use a token from the command line instead of the <i>.stokenrc</i> file. See above notes on <b>--file</b>.</dd> 
<dt><b>--random</b></dt> 
<dd>Generate a random token on the fly. Used for testing or demonstrations only. These tokens should <b>not</b> be used for real authentication.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display basic usage information.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>SECURITY CONSIDERATIONS</h2>
<p>Software tokens, unlike hardware tokens, are relatively easy to replicate. Systems that store soft token seeds should be carefully guarded to prevent unauthorized disclosure. The use of whole-disk encryption, such as TrueCrypt, is strongly recommended for laptops and other portable devices that are easily lost or stolen.</p>
<p><b>stoken</b> permits users to store their PIN in <i>~/.stokenrc</i> to allow for automated (scriptable) generation of tokencodes, but the risks of this approach should be carefully weighed against the benefits.</p>
<p>Using the <b>setpass</b> command to encrypt the seed and PIN in <i>~/.stokenrc</i> provides some degree of protection against unauthorized access, but does not necessarily cover all possible attack vectors. A host that is already compromised (e.g. running a keylogger) will not provide adequate protection for any seed(s) stored on it.</p>
<p><b>stoken</b> encryption passwords may be up to 40 characters long. A longer passphrase constructed from several random words can provide more protection from brute-force attacks than a shorter password.</p>
<p>Entering a password or PIN on the command line is generally unsafe on multiuser systems, as other users may be able to view the command line arguments in <b>ps</b> or similar utilities. The command line could also be cached in shell history files.</p>
<p>Encoding QR tokens may expose the seed data through <b>ps</b>, and the <b>--show-qr</b> option writes temporary PNG files in <b>/tmp</b>.</p>
<p><b>stoken</b> attempts to lock pages to prevent swapping out to disk, but does not scrub secrets from process memory.</p> <h2>NON-INTERACTIVE USE</h2>
<p>Other applications, such as VPN clients, may want to invoke <b>stoken</b> non-interactively to generate single-use passwords. Three usage modes are supported, depending on the level of security (and/or convenience) that is required:</p> <h3>No password or PIN</h3>
<p>The user configures <b>stoken</b> to print a tokencode immediately upon invocation, with no prompts, by using <b>setpin</b> to store the PIN in <i>~/.stokenrc</i> and using <b>setpass</b> to set an empty password. The other application can then invoke <b>stoken --batch</b> and read the tokencode through a pipe from standard output.</p>
<p>This provides no security for the seed, but may be useful in applications where (re-)authentication is frequent or unattended operation is required.</p> <h3>Save the PIN and set a password</h3>
<p>The user configures <b>stoken</b> to encrypt the <i>~/.stokenrc</i> secrets with a password using <b>setpass</b>, then saves the PIN with <b>setpin</b>. The PIN and the seed will both be encrypted with the password. The other application will request the password from the user, then call <b>stoken --stdin</b>, write the password to <b>stoken</b>'s standard input through a pipe, and read back a tokencode from <b>stoken</b>'s standard output.</p> <h3>No password; prompt for the PIN</h3>
<p>Similar to above, but set an empty password using <b>setpass</b>, do not save the PIN in <i>~/.stokenrc</i>, and pass the PIN to <b>stoken --stdin</b> via standard input.</p> <h2>BUGS/TODO</h2>
<p><i>sdtid</i> support is still new and may choke on unexpected input. As a short-term workaround you can try commenting out the sanity checks in <b>sdtid_decrypt()</b> to see if the problem goes away.</p>
<p>Features under development include: hardware token seeds (and the <b>stoken split</b> command needed to work with them), and support for non-Linux hosts.</p>
<p>Patches are always welcome.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stoken-gui/">stoken-gui</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt>~/.stokenrc</dt> 
<dd>Default configuration file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kevin Cernekee &lt;cernekee@gmail.com&gt;</p>
