---

title: "paperkey(1)"
name: "paperkey"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paperkey/"
description: "paperkey – extract secret information out of OpenPGP secret keys"
---

<p>paperkey – extract secret information out of OpenPGP secret keys</p> <h2>SYNOPSIS</h2>
<p>paperkey [--secret-key=FILE] [--output=FILE] [--output-type=base16|raw] [--output-width=WIDTH]</p><p>paperkey --pubring=FILE [--secrets=FILE] [--input-type=auto|base16|raw] [--output=FILE] [--ignore-crc-error] [--comment=STRING] [--file-format]</p><p>paperkey --version</p><h2>MOTIVATION</h2>
<p>As with all data, secret keys should be backed up. In fact, secret keys should be backed up even better than other data, because they are impossible to recreate should they ever be lost. All files encrypted to lost keys are forever (or at least for a long time) undecipherable. In addition to keeping backups of secret key information on digital media such as USB-sticks or CDs it is reasonable to keep an if-all-else-fails copy on plain old paper, for use should your digital media ever become unreadable for whatever reason. Stored properly, paper is able to keep information for several decades or longer.</p>
<p>With GnuPG, PGP, or other OpenPGP implementations the secret key usually contains a lot more than just the secret numbers that are important. They also hold all the public values of key pairs, user ids, expiration times and more. In order to minimize the information that has to be entered manually or with the help of OCR, QR code or similar software, <b>paperkey</b> extracts just the secret information out of OpenPGP secret keys. For recovering a secret key it is assumed that the public key is still available, for instance from public Internet keyservers.</p> <h2>DESCRIPTION</h2>
<p><b>paperkey</b> has two modes of operation:</p>
<p>The first mode creates &quot;paperkeys&quot; by extracting just the secret information from a secret key, formatting the data in a way suitable for printing or in a raw mode for further processing.</p>
<p>The other mode rebuilds secret keys from such a paperkey and a copy of the public key, also verifying the checksums embedded in the paperkey. This mode is selected when the <b>--pubring</b> option is used, which is required in that case. If a passphrase was set on the original secret key, the same passphrase is set on the rebuilt key.</p>
<p>Input is read from standard-in except when the <b>--secret-key</b> or <b>--secrets</b> option is used; output is printed to standard-out, unless changed with the <b>--output</b> option.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>Please note that <b>paperkey</b> does not change the protection and encryption status of and security requirements for storing your secret key. If the secret key was protected by a passphrase so is the paperkey. If the secret key was unprotected the paperkey will not be protected either.</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b> Display a short help message and exit successfully.</p>
<dl> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Print version information and copyright information and exit successfully.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Print status and progress information to standard-error while processing the input. Repeat for even more output.</dd> 
<dt><b>--output=</b><i>FILE</i>, <b>-o</b></dt> 
<dd>Redirect output to the file given instead of printing to standard-output.</dd> 
<dt><b>--comment=</b><i>STRING</i></dt> 
<dd>Include the specified comment in the base16 output.</dd> 
<dt><b>--file-format</b></dt> 
<dd>Paperkey automatically includes the file format it uses as comments at the top of the base16 output. This command simply prints out the file format and exits successfully.</dd>
</dl> <h2>OPTIONS FOR EXTRACTING SECRET INFORMATION</h2>
<dl> 
<dt><b>--output-type=base16</b>, <b>--output-type=raw</b></dt> 
<dd>Select the output type. The base16 style encodes the information in the style of a classic hex-dump, including line numbers and per-line CRC checksums to facilitate localizing errors in the input file during the recovery phase. The raw, or binary, mode is just a raw dump of the secret information, intended for feeding to barcode generators or the like.</dd> 
<dt><b>--output-width=</b><i>WIDTH</i></dt> 
<dd>Choose line width in the base16 output mode. The default is 78 characters.</dd> 
<dt><b>--secret-key=</b><i>FILE</i></dt> 
<dd>File to read the secret key from. If this option is not given <b>paperkey</b> reads from standard-input.</dd>
</dl> <h2>OPTIONS FOR RE-CREATING PRIVATE KEYS</h2>
<dl> 
<dt><b>--input-type=auto</b>, <b>--input-type=base16</b>, <b>--input-type=raw</b></dt> 
<dd>Specify that the given input is either in base16 format, as produced by <b>paperkey</b>, or in raw format. The default, auto, tries to automatically detect the format in use.</dd> 
<dt><b>--pubring=</b><i>FILE</i></dt> 
<dd>File to read public key information from. It is assumed that the user can get the public key from sources like public Internet keyservers.</dd> 
<dt><b>--secrets=</b><i>FILE</i></dt> 
<dd>File to read the extracted secrets, the paperkey, from. If this is not given then the information is read from standard-input.</dd> 
<dt><b>--ignore-crc-error</b></dt> 
<dd>Do not reject corrupt input and continue despite any CRC errors.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Take the secret key in key.gpg and generate a text file to-be-printed.txt that contains the secret data:</p>
<p><b>$ paperkey --secret-key my-secret-key.gpg --output to-be-printed.txt</b></p>
<p>Take the secret key data in my-key-text-file.txt and combine it with my-public-key.gpg to reconstruct my-secret-key.gpg:</p>
<p><b>$ paperkey --pubring my-public-key.gpg --secrets my-key-text-file.txt --output my-secret-key.gpg</b></p>
<p>If --output is not specified, the output goes to stdout. If --secret-key is not specified, the data is read from stdin so you can do things like:</p>
<p><b>$ gpg --export-secret-key my-key | paperkey | lpr</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>http://www.jabberwocky.com/software/paperkey/</b></p> <h2>AUTHORS</h2>
<p><b>paperkey</b> is written by David Shaw &lt;dshaw@jabberwocky.com&gt;.</p>
