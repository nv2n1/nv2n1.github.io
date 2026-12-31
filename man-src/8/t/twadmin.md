---
title: "twadmin(8)"
name: "twadmin"
section: "8"
letter: "t"
url: "/docs/linux/man/8-twadmin/"
description: "twadmin – Tripwire administrative and utility tool"
---

<p>twadmin – Tripwire administrative and utility tool</p> <h2>SYNOPSIS</h2>
<pre><code>twadmin { -m F | --create-cfgfile } options...
configfile.txt
twadmin { -m f | --print-cfgfile } [ options... ]
twadmin { -m P | --create-polfile } [ options... ]
policyfile.txt
twadmin { -m p | --print-polfile } [ options... ]
twadmin { -m R | --remove-encryption } [ options... ]
file1 [ file2... ]
twadmin { -m E | --encrypt } [ options... ]
file1 [ file2... ]
twadmin { -m e | --examine } [ options... ]
file1 [ file2... ]
twadmin { -m G | --generate-keys } options...
twadmin { -m C | --change-passphrases } options...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>twadmin</b> utility is used to perform certain administrative functions related to <i>Tripwire</i> files and configuration options. Specifically, <b>twadmin</b> allows encoding, decoding, signing, and verification of <i>Tripwire</i> files, and provides a means to generate and change local and site keys.</p> <h3>Creating a configuration file (--create-cfgfile)</h3>
<p>This command mode designates an existing text file as the new configuration file for <i>Tripwire</i>. The plain text configuration file must be specified on the command line. Using the site key, the new configuration file is encoded and saved.</p> <h3>Printing a configuration file (--print-cfgfile)</h3>
<p>This command mode prints the specified encoded and signed configuration file in clear-text form to standard output.</p> <h3>Replacing a policy file (--create-polfile)</h3>
<p>This command mode designates an existing text file as the new policy file for <i>Tripwire</i>. The plain text policy file must be specified on the command line. Using the site key, the new policy file is encoded and saved.</p> <h3>Printing a policy file (--print-polfile)</h3>
<p>This command mode prints the specified encoded and signed policy file in clear-text form to standard output.</p> <h3>Removing encryption from a file (--remove-encryption)</h3>
<p>This command mode allows the user to remove signing from signed configuration, policy, database, or report files. Multiple files may be specified on the command line. The user will need to enter the appropriate local or site keyfile, or both if a combination of files is to be verified. Even with the cryptographic signing removed, these files will be in a binary encoded (non-human-readable) form.</p> <h3>Encrypting a file (--encrypt)</h3>
<p>This command mode allows the user to sign configuration, policy, database files, or reports. Multiple files may be specified on the command line. The files will be signed using either the site or local key, as appropriate for the type of file. To automate the process, the passphrase for the key files can be included on the command line.</p> <h3>Examining the signing status of a file (--examine)</h3>
<p>This command allows the user to examine the listed files and print a report of their signing status. This report displays the filename, file type, whether or not a file is signed, and what key (if any) is used to sign it.</p> <h3>Generating keys (--generate-keys)</h3>
<p>This command mode generates site and/or local key files with names specified by the user.</p> <h3>Changing passphrases (--change-passphrases)</h3>
<p>This command reencrypts the private part of the site and/or local key files using the key filenames and passphrases specified by the user.</p> <h2>OPTIONS</h2> <h3>Creating a configuration file:</h3> <table> <tr> <td><b>-m F</b></td> <td><b>--create-cfgfile</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-Q </b><i>passphrase</i><b></b></td> <td><b>--site-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-e</b></td> <td><b>--no-encryption</b></td> </tr>
</table><p><i>configfile.txt</i></p>
<dl> 
<dt><b>-m F</b>, <b>--create-cfgfile</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Specify the destination of the encoded (and optionally signed) configuration file.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Use the specified site key file to encode and sign the new configuration file. Exactly one of (<b>-S</b>) or (<b>-e</b>) must be specified.</dd> 
<dt><b>-Q</b><i> passphrase, </i><b>--site-passphrase</b><i> passphrase</i></dt> 
<dd>Specifies passphrase to be used with site key for configuration file encoding and signing. Valid only in conjunction with (<b>-S</b>).</dd> 
<dt><b>-e</b>, <b>--no-encryption</b></dt> 
<dd>Do not sign the configuration file being stored. The configuration file will still be compressed, and will not be human-readable. Mutually exclusive with (<b>-Q</b>) and (<b>-S</b>).</dd> 
<dt><i>configfile.txt</i></dt> 
<dd>Specifies the text configuration file that will become the new configuration file.  </dd>
</dl> <h3>Printing a configuration file:</h3> <table> <tr> <td><b>-m f</b></td> <td><b>--print-cfgfile</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr>
</table> <dl> 
<dt><b>-m f</b>, <b>--print-cfgfile</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Print the specified configuration file.  </dd>
</dl> <h3>Creating a policy file:</h3> <table> <tr> <td><b>-m P</b></td> <td><b>--create-polfile</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-p </b><i>polfile</i><b></b></td> <td><b>--polfile </b><i>polfile</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-Q </b><i>passphrase</i><b></b></td> <td><b>--site-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-e</b></td> <td><b>--no-encryption</b></td> </tr>
</table><p><i>policyfile.txt</i></p>
<dl> 
<dt><b>-m P</b>, <b>--create-polfile</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-p</b><i> polfile, </i><b>--polfile</b><i> polfile</i></dt> 
<dd>Specify the destination of the encoded (and optionally signed) policy file.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Use the specified site key file. Mutually exclusive with (<b>-e</b>).</dd> 
<dt><b>-Q</b><i> passphrase, </i><b>--site-passphrase</b><i> passphrase</i></dt> 
<dd>Specifies passphrase to be used with site key for policy signing. Mutually exclusive with (<b>-e</b>).</dd> 
<dt><b>-e</b>, <b>--no-encryption</b></dt> 
<dd>Do not sign the policy file being stored. The policy file will still be compressed, and will not be human-readable. Mutually exclusive with (<b>-Q</b>) and (<b>-S</b>).</dd> 
<dt><i>policyfile.txt</i></dt> 
<dd>Specifies the text policy file that will become the new policy file.  </dd>
</dl> <h3>Printing a policy file:</h3> <table> <tr> <td><b>-m p</b></td> <td><b>--print-polfile</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-p </b><i>polfile</i><b></b></td> <td><b>--polfile </b><i>polfile</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr>
</table> <dl> 
<dt><b>-m p</b>, <b>--print-polfile</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-p</b><i> polfile, </i><b>--polfile</b><i> polfile</i></dt> 
<dd>Print the specified policy file.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Use the specified site key file.  </dd>
</dl> <h3>Removing encryption from a file:</h3> <table> <tr> <td><b>-m R</b></td> <td><b>--remove-encryption</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-P </b><i>passphrase</i><b></b></td> <td><b>--local-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-Q </b><i>passphrase</i><b></b></td> <td><b>--site-passphrase </b><i>passphrase</i><b></b></td> </tr>
</table><p><i>file1</i> [ <i>file2...</i> ]</p>
<dl> 
<dt><b>-m R</b>, <b>--remove-encryption</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Specify the local keyfile to use to verify database files and reports.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Specify the site keyfile to use to verify configuration and policy files.</dd> 
<dt><b>-P</b><i> passphrase, </i><b>--local-passphrase</b><i> passphrase</i></dt> 
<dd>Specify the passphrase to use when verifying with the old local keyfile.</dd> 
<dt><b>-Q</b><i> passphrase, </i><b>--site-passphrase</b><i> passphrase</i></dt> 
<dd>Specify the passphrase to use when verifying with the old site keyfile.</dd> 
<dt><i>file1</i> [ <i>file2...</i> ]</dt> 
<dd>List of files from which signing is to be removed.  </dd>
</dl> <h3>Encrypting a file:</h3> <table> <tr> <td><b>-m E</b></td> <td><b>--encrypt</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-P </b><i>passphrase</i><b></b></td> <td><b>--local-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-Q </b><i>passphrase</i><b></b></td> <td><b>--site-passphrase </b><i>passphrase</i><b></b></td> </tr>
</table><p><i>file1</i> [ <i>file2...</i> ]</p>
<dl> 
<dt><b>-m E</b>, <b>--encrypt</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Specify the local keyfile to use to sign database files and reports.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Specify the site keyfile to use to sign configuration and policy files.</dd> 
<dt><b>-P</b><i> passphrase, </i><b>--local-passphrase</b><i> passphrase</i></dt> 
<dd>Specify the passphrase to use when signing with the local keyfile.</dd> 
<dt><b>-Q</b><i> passphrase, </i><b>--site-passphrase</b><i> passphrase</i></dt> 
<dd>Specify the passphrase to use when signing with the site keyfile.</dd> 
<dt><i>file1</i> [ <i>file2...</i> ]</dt> 
<dd>List of files to sign using the new key(s).  </dd>
</dl> <h3>Examining the encryption status of a file:</h3> <table> <tr> <td><b>-m e</b></td> <td><b>--examine</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr>
</table><p><i>file1</i> [ <i>file2...</i> ]</p>
<dl> 
<dt><b>-m e</b>, <b>--examine</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Specifies the key to use as a local key.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Specifies the key to use as a site key.</dd> 
<dt><i>file1</i> [ <i>file2...</i> ]</dt> 
<dd>List of files to examine.  </dd>
</dl> <h3>Generating keys:</h3> <table> <tr> <td><b>-m G</b></td> <td><b>--generate-keys</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-P </b><i>passphrase</i><b></b></td> <td><b>--local-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-Q </b><i>passphrase</i><b></b></td> <td><b>--site-passphrase </b><i>passphrase</i><b></b></td> </tr>
</table> <dl> 
<dt><b>-m G</b>, <b>--generate-keys</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Generate the local key into the specified file. At least one of (<b>-L</b>) or (<b>-S</b>) must be specified.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Generate the site key into the specified file. At least one of (<b>-S</b>) or (<b>-L</b>) must be specified.</dd> 
<dt><b>-P</b><i> passphrase, </i><b>--local-passphrase</b><i> passphrase</i></dt> 
<dd>Specify local passphrase to be used when generating the local key.</dd> 
<dt><b>-Q</b><i> passphrase, </i><b>--site-passphrase</b><i> passphrase</i></dt> 
<dd>Specify site passphrase to be used when generating the site key.</dd> 
<dt><b>‐K</b><i> size, </i><b>--key-size</b><i> size</i></dt> 
<dd>Specify the key size (1024 or 2048 bits) when generating keys. (Default is 1024.)  </dd>
</dl> <h3>Changing passphrases:</h3> <table> <tr> <td><b>-m C</b></td> <td><b>--change-passphrases</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-P </b><i>passphrase</i><b></b></td> <td><b>--local-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-Q </b><i>passphrase</i><b></b></td> <td><b>--site-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b></b></td> <td><b>--local-passphrase-old </b><i>passphraseOld</i><b></b></td> </tr> <tr> <td><b></b></td> <td><b>--site-passphrase-old </b><i>passphraseOld</i><b></b></td> </tr>
</table> <dl> 
<dt><b>-m C</b>, <b>--change-passphrases</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Change passphrase used to encrypt the private key in the specified localkey file. At least one of (<b>-L</b>) or (<b>-S</b>) must be specified.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Change passphrase used to encrypt the private key in the specified sitekey file. At least one of (<b>-L</b>) or (<b>-S</b>) must be specified.</dd> 
<dt><b>-P</b><i> passphrase, </i><b>--local-passphrase</b><i> passphrase</i></dt> 
<dd>Specify passphrase used to encrypt the private key in the specified localkey file.</dd> 
<dt><b>-Q</b><i> passphrase, </i><b>--site-passphrase</b><i> passphrase</i></dt> 
<dd>Specify passphrase used to encrypt the private key in the specified sitekey file.</dd> 
<dt><b>--local-passphrase-old</b><i> passphraseOld</i></dt> 
<dd>Specify passphrase used to decrypt the private key in the specified localkey file.</dd> 
<dt><b>--site-passphrase-old</b><i> passphraseOld</i></dt> 
<dd>Specify passphrase used to decrypt the private key in the specified sitekey file.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>twadmin</b> exits 0 on success, 1 on error.</p> <h2>VERSION INFORMATION</h2>
<p>This man page describes <b>twadmin</b> version 2.4.</p> <h2>AUTHORS</h2>
<p>Tripwire, Inc.</p> <h2>COPYING PERMISSIONS</h2>
<p>Permission is granted to make and distribute verbatim copies of this man page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this man page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this man page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by Tripwire, Inc.</p>
<p>Copyright 2000-2018 Tripwire, Inc. Tripwire is a registered trademark of Tripwire, Inc. in the United States and other countries. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-twintro/">twintro</a></b>(8), <b><a href="/docs/linux/man/8-tripwire/">tripwire</a></b>(8), <b><a href="/docs/linux/man/8-twprint/">twprint</a></b>(8), <b><a href="/docs/linux/man/8-siggen/">siggen</a></b>(8), <b><a href="/docs/linux/man/4-twconfig/">twconfig</a></b>(4), <b><a href="/docs/linux/man/4-twpolicy/">twpolicy</a></b>(4), <b><a href="/docs/linux/man/5-twfiles/">twfiles</a></b>(5)</p>
