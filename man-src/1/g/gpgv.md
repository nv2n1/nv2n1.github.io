---

title: "gpgv(1)"
name: "gpgv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgv/"
description: "gpgv – Verify OpenPGP signatures"
---

<p><b>gpgv</b> - Verify OpenPGP signatures</p> <h2>SYNOPSIS</h2>
<pre><code>gpgv [options] signed_files</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgv</b> is an OpenPGP signature verification tool.</p>
<p>This program is actually a stripped-down version of <b>gpg</b> which is only able to check signatures. It is somewhat smaller than the fully-blown <b>gpg</b> and uses a different (and simpler) way to check that the public keys used to make the signature are valid. There are no configuration files and only a few options are implemented.</p>
<p><b>gpgv</b> assumes that all keys in the keyring are trustworthy. That does also mean that it does not check for expired or revoked keys.</p>
<p>If no <b>--keyring</b> option is given, <b>gpgv</b> looks for a ``default'' keyring named ‘<i>trustedkeys.kbx</i>’ (preferred) or ‘<i>trustedkeys.gpg</i>’ in the home directory of GnuPG, either the default home directory or the one set by the <b>--homedir</b> option or the <b>GNUPGHOME</b> environment variable. If any <b>--keyring</b> option is used, <b>gpgv</b> will not look for the default keyring. The <b>--keyring</b> option may be used multiple times and all specified keyrings will be used together.</p>

 <h2>RETURN VALUE</h2>
<p>The program returns 0 if everything is fine, 1 if at least one signature was bad, and other error codes for fatal errors.</p>
 <h2>OPTIONS</h2>
<p><b>gpgv</b> recognizes these options:</p>

<dl> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Gives more information during processing. If used twice, the input data is listed in detail.  </dd> 
<dt><b>--quiet</b></dt> 
 
<dt><b>-q</b></dt> 
<dd>Try to be as quiet as possible.  </dd> 
<dt><b>--keyring <i>file</i></b></dt> 
<dd>Add <i>file</i> to the list of keyrings. If <i>file</i> begins with a tilde and a slash, these are replaced by the HOME directory. If the filename does not contain a slash, it is assumed to be in the home-directory (&quot;~/.gnupg&quot; if --homedir is not used).  </dd> 
<dt><b>--output <i>file</i></b></dt> 
 
<dt><b>-o <i>file</i></b></dt> 
<dd>Write output to <i>file</i>; to write to stdout use <b>-</b>. This option can be used to get the signed text from a cleartext or binary signature; it also works for detached signatures, but in that case this option is in general not useful. Note that an existing file will be overwritten.   </dd> 
<dt><b>--status-fd <i>n</i></b></dt> 
<dd>Write special status strings to the file descriptor <i>n</i>. See the file DETAILS in the documentation for a listing of them.  </dd> 
<dt><b>--logger-fd <b>n</b></b></dt> 
<dd>Write log output to file descriptor <b>n</b> and not to stderr.  </dd> 
<dt><b>--log-file <b>file</b></b></dt> 
<dd>Same as <b>--logger-fd</b>, except the logger data is written to file <b>file</b>. Use ‘<i>socket://</i>’ to log to socket.  </dd> 
<dt><b>--ignore-time-conflict</b></dt> 
<dd>GnuPG normally checks that the timestamps associated with keys and signatures have plausible values. However, sometimes a signature seems to be older than the key due to clock problems. This option turns these checks into warnings.  </dd> 
<dt><b>--homedir <i>dir</i></b></dt> 
<dd>Set the name of the home directory to <i>dir</i>. If this option is not used, the home directory defaults to ‘<i>~/.gnupg</i>’. It is only recognized when given on the command line. It also overrides any home directory stated through the environment variable ‘<i>GNUPGHOME</i>’ or (on Windows systems) by means of the Registry entry <i>HKCU\Software\GNU\GnuPG:HomeDir</i>. <p>On Windows systems it is possible to install GnuPG as a portable application. In this case only this command line option is considered, all other ways to set a home directory are ignored.</p>  </dd> 
<dt><b>--weak-digest <b>name</b></b></dt> 
<dd>Treat the specified digest algorithm as weak. Signatures made over weak digests algorithms are normally rejected. This option can be supplied multiple times if multiple algorithms should be considered weak. MD5 is always considered weak, and does not need to be listed explicitly.  </dd> 
<dt><b>--enable-special-filenames</b></dt> 
<dd>This option enables a mode in which filenames of the form ‘<i>-&amp;n</i>’, where n is a non-negative decimal number, refer to the file descriptor n and not to a file with that name.  </dd> 
<dt><b>--assert-pubkey-algo <i>algolist</i></b></dt> 
<dd>This option works in the same way as described for <b>gpg</b>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>gpgv <b>pgpfile</b></b></dt> 
 
<dt><b>gpgv <b>sigfile</b> [<b>datafile</b>]</b></dt> 
<dd>Verify the signature of the file. The second form is used for detached signatures, where <b>sigfile</b> is the detached signature (either ASCII-armored or binary) and <b>datafile</b> contains the signed data; if <b>datafile</b> is &quot;-&quot; the signed data is expected on <b>stdin</b>; if <b>datafile</b> is not given the name of the file holding the signed data is constructed by cutting off the extension (&quot;.asc&quot;, &quot;.sig&quot; or &quot;.sign&quot;) from <b>sigfile</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.gnupg/trustedkeys.gpg</b></dt> 
<dd>The default keyring with the allowed keys.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Used to locate the default home directory.  </dd> 
<dt><b>GNUPGHOME</b></dt> 
<dd>If set directory used instead of &quot;~/.gnupg&quot;.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
