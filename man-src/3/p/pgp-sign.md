---
title: "PGP::Sign(3)"
name: "pgp-sign"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgp-sign/"
description: "PGP::Sign – Create detached PGP signatures for data, securely"
---

<p>PGP::Sign – Create detached PGP signatures for data, securely</p> <h2>SYNOPSIS</h2>
<pre><code>    use PGP::Sign;
    my $keyid = '&lt;some-key-id&gt;';
    my $passphrase = '&lt;passphrase-for-key&gt;';
    my @data = ('lines to', 'be signed');
    # Object-oriented API.
    my $pgp = PGP::Sign-&gt;new();
    my $signature = $pgp-&gt;sign($keyid, $passphrase, @data);
    my $signer = $pgp-&gt;verify($signature, @data);
    # Legacy API.
    $signature = pgp_sign($keyid, $passphrase, @data);
    $signer = pgp_verify($signature, undef, @data);
    my @errors = PGP::Sign::pgp_error();</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.20 or later, the IPC::Run module, and either GnuPG v1 or GnuPG v2. It is only tested on UNIX-derivative systems and is moderately unlikely to work on Windows.</p> <h2>DESCRIPTION</h2>
<p>This module supports only two OpenPGP operations: Generate and check detached PGP signatures for arbitrary text data. It doesn't do encryption, it doesn't manage keyrings, it doesn't verify signatures, it just signs things and checks signatures. It was written to support Usenet applications like control message generation and PGPMoose.</p>
<p>There are two APIs, an object-oriented one and a legacy function API. The function API is configured with global variables and has other legacy warts. It will continue to be supported for backwards compatibility, but the object-oriented API is recommended for all new code. The object-oriented API was added in PGP::Sign 1.00.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new PGP::Sign object. This should be used for all subsequent API calls. ARGS should be a hash reference with one or more of the following keys.</dd>
</dl> <dl> 
<dt>home</dt> 
<dd>The GnuPG home directory containing keyrings and other configuration (as controlled with the <b>--homedir</b> flag or the GNUPGHOME environment variable). If not set, uses the GnuPG default. This directory must contain keyrings with the secret keys used for signing and the public keys used for verification, and must be in the format expected by the GnuPG version used (see the &quot;style&quot; parameter).</dd> 
<dt>munge</dt> 
<dd>If set to a true value, PGP::Sign will strip trailing spaces (only spaces, not arbitrary whitespace) when signing or verifying signatures. This will make the resulting signatures and verification compatible with programs that generate or verify cleartext signatures, since OpenPGP implementations ignore trailing spaces when generating or checking cleartext signatures.</dd> 
<dt>path</dt> 
<dd>The path to the GnuPG binary to use. If not set, PGP::Sign defaults to running <b>gpg</b> (as found on the user's PATH) for a &quot;style&quot; setting of &quot;GPG&quot; and <b>gpg1</b> (as found on the user's PATH) for a &quot;style&quot; setting of &quot;GPG1&quot;. <p>PGP::Sign does not support <b>gpgv</b> (it passes options that it does not understand). This parameter should point to a full GnuPG implementation.</p> </dd> 
<dt>style</dt> 
<dd>The style of OpenPGP backend to use, chosen from &quot;GPG&quot; for GnuPG v2 (the default) and &quot;GPG1&quot; for GnuPG v1. <p>If set to &quot;GPG1&quot;, PGP::Sign will pass the command-line flags for maximum backwards compatibility, including forcing v3 signatures instead of the current version. This is interoperable with PGP 2.6.2, at the cost of using deprecated protocols and cryptographic algorithms with known weaknesses.</p> </dd> 
<dt>tmpdir</dt> 
<dd>The path to a temporary directory to use when verifying signatures. PGP::Sign has to write files to disk for signature verification and will do so in this directory. If not given, PGP::Sign will use File::Temp's default.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>sign(KEYID, PASSPHRASE, SOURCE[, SOURCE ...])</dt> 
<dd>Create an OpenPGP signature over all the data contained in the SOURCE parameters, using KEYID to make the signature. PASSPHRASE is the passphrase for this private key. KEYID can be in any format accepted by GnuPG. <p>The data given in the SOURCE parameters can be given in a wide variety of formats: scalar variables, arrays, references to scalars or arrays, globs or references to globs (assumed to be an open file), IO::File objects, or code references.</p> <p>If given a code reference, that function will be repeatedly called to obtain more data until it returns undef. This allows passing in an anonymous sub that transforms the data on the fly (escaping initial dashes, for instance) without having to make an in-memory copy.</p> <p>The returned signature is the ASCII-armored block with embedded newlines but with the marker lines and all headers stripped.</p> <p>PGP::Sign will always pass the <b>--textmode</b> flag to GnuPG to force treatment of all input data as text and canonicalize line endings before generating the signature. If configured with the &quot;GPG1&quot; style, PGP::Sign will also pass the <b>--force-v3-sigs</b> and <b>--allow-weak-digest-algos</b> flags to allow use of old PGP keys and generate signatures that are compatible with old versions of PGP.</p> <p>On error, <b>sign()</b> will call <b>croak()</b>.</p> </dd> 
<dt>verify(SIGNATURE, SOURCE[, SOURCE ...])</dt> 
<dd>Verify a signature. PGP::Sign will attempt to verify the signature in detached mode. The signature must be in the same format as returned by <b>sign()</b>: an ASCII-armored block with embedded newlines but with the marker lines and all headers stripped. <b>verify()</b> accepts data sources in the SOURCE parameters in the same formats accepted by <b>sign()</b>. <p><b>verify()</b> returns the user ID of the signer, not the fingerprint or hex key ID. If the signature does not verify, <b>verify()</b> will return the empty string. For other errors, it will call <b>croak()</b>.</p> <p>As with <b>sign()</b>, PGP::Sign will always pass the <b>--textmode</b> flag to GnuPG. It will also always pass <b>--allow-weak-digest-algos</b> to allow verification of old signatures.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>The legacy function interface is supported for backwards compatibility with earlier versions of PGP::Sign. It is not recommended for any new code. Prefer the object-oriented API.</p>
<p><b>pgp_sign()</b> and <b>pgp_verify()</b> are exported by default.</p>
<dl> 
<dt>pgp_sign(KEYID, PASSPHRASE, SOURCE[, SOURCE ...])</dt> 
<dd>Equivalent to creating a new PGP::Sign object and then calling its <b>sign()</b> method with the given parameters. The parameters to the object will be set based on the global variables described in &quot;VARIABLES&quot;. The &quot;path&quot; parameter will be set to $PGP::Sign::PGPS. <p>When called in a scalar context, <b>pgp_sign()</b> returns the signature, the same as the <b>sign()</b> method. When called in an array context, <b>pgp_sign()</b> returns a two-item list. The second item is the fixed string &quot;GnuPG&quot;. Historically, this was the version of the OpenPGP implementation, taken from the Version header of the signature, but this header is no longer set by GnuPG and had no practical use, so <b>pgp_sign()</b> now always returns that fixed value.</p> <p>On error, <b>pgp_sign()</b> returns undef or an empty list, depending on context. To get the corresponding errors, call <b>pgp_error()</b>.</p> </dd> 
<dt>pgp_verify(SIGNATURE, VERSION, SOURCE[, SOURCE ...])</dt> 
<dd>Equivalent to creating a new PGP::Sign object and then calling its <b>verify()</b> method with the SIGNATURE and SOURCE parameters. The parameters to the object will be set based on the global variables described in &quot;VARIABLES&quot;. The &quot;path&quot; parameter will be set to $PGP::Sign::PGPV. <p>The VERSION parameter may be anything and is ignored.</p> <p><b>pgp_verify()</b> returns the user ID of the signer (not the hex key ID or fingerprint) on success, an empty string if the signature is invalid, and undef on any other error. On error, <b>pgp_sign()</b> returns undef or an empty list, depending on context. To get the corresponding errors, call <b>pgp_error()</b>.</p> </dd> 
<dt><b>pgp_error()</b></dt> 
<dd>Return the errors encountered by the last <b>pgp_sign()</b> or <b>pgp_verify()</b> call, or undef or the empty list depending on context if there were no error. A bad signature passed to <b>pgp_verify()</b> is not considered an error for this purpose. <p>In an array context, a list of lines (including the ending newlines) is returned. In a scalar context, a string with embedded newlines is returned.</p> <p>This function is not exported by default and must be explicitly requested.</p> </dd>
</dl> <h2>VARIABLES</h2>
<p>The following variables control the behavior of the legacy function interface. They are not used for the object-oriented API, which replaces them with parameters to the <b>new()</b> class method.</p>
<dl> 
<dt>$PGP::Sign::MUNGE</dt> 
<dd>If set to a true value, PGP::Sign will strip trailing spaces (only spaces, not arbitrary whitespace) when signing or verifying signatures. This will make the resulting signatures and verification compatible with programs that generate or verify cleartext signatures, since OpenPGP implementations ignore trailing spaces when generating or checking cleartext signatures.</dd> 
<dt>$PGP::Sign::PGPPATH</dt> 
<dd>The GnuPG home directory containing keyrings and other configuration (as controlled with the <b>--homedir</b> flag or the GNUPGHOME environment variable). If not set, uses the GnuPG default. This directory must contain keyrings with the secret keys used for signing and the public keys used for verification, and must be in the format expected by the GnuPG version used (see $PGP::Sign::PGPSTYLE).</dd> 
<dt>$PGP::Sign::PGPSTYLE</dt> 
<dd>What style of command line arguments and responses to expect from PGP. Must be either &quot;GPG&quot; for GnuPG v2 or &quot;GPG1&quot; for GnuPG v1. The default is &quot;GPG&quot;. <p>If set to &quot;GPG1&quot;, PGP::Sign will pass the command-line flags for maximum backwards compatibility, including forcing v3 signatures instead of the current version. This is interoperable with PGP 2.6.2, at the cost of using deprecated protocols and cryptographic algorithms with known weaknesses.</p> </dd> 
<dt>$PGP::Sign::PGPS</dt> 
<dd>The path to the program used by <b>pgp_sign()</b>. If not set, PGP::Sign defaults to running <b>gpg</b> (as found on the user's PATH) if $PGP::Sign::PGPSTYLE is set to &quot;GPG&quot; and <b>gpg1</b> (as found on the user's PATH) if $PGP::Sign::PGPSTYLE is set to &quot;GPG1&quot;.</dd> 
<dt>$PGP::Sign::PGPV</dt> 
<dd>The path to the program used by <b>pgp_verify()</b>. If not set, PGP::Sign defaults to running <b>gpg</b> (as found on the user's PATH) if $PGP::Sign::PGPSTYLE is set to &quot;GPG&quot; and <b>gpg1</b> (as found on the user's PATH) if $PGP::Sign::PGPSTYLE is set to &quot;GPG1&quot;. <p>PGP::Sign does not support <b>gpgv</b> (it passes options that it does not understand). This variable should point to a full GnuPG implementation.</p> </dd> 
<dt>$PGP::Sign::TMPDIR</dt> 
<dd>The directory in which temporary files are created. Defaults to whatever directory File::Temp chooses to use by default.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>All environment variables that GnuPG normally honors will be passed along to GnuPG and will likely have their expected effects. This includes GNUPGHOME, unless it is overridden by setting the &quot;path&quot; parameter to the <b>new()</b> constructor or $PGP::Sign::PGPPATH for the legacy interface.</p> <h2>DIAGNOSTICS</h2>
<p>Error messages thrown by <b>croak()</b> or (for the legacy interface) are mostly the output from GnuPG or from IPC::Run if it failed to run GnuPG. The exceptions are:</p>
<dl> 
<dt>Execution of %s failed with status %s</dt> 
<dd>GnuPG failed and returned the given status code.</dd> 
<dt>No signature returned by GnuPG</dt> 
<dd>We tried to generate a signature but, although GnuPG succeeded, the output didn't contain anything that looked like a signature.</dd> 
<dt>print failed: %s</dt> 
<dd>When writing out the data for signing or verification, print failed with the given error.</dd> 
<dt>Unknown OpenPGP backend style %s</dt> 
<dd>The parameter to the &quot;style&quot; option of the <b>new()</b> constructor, or the setting of $PGP::Sign::PGPSTYLE, is not one of the recognized values.</dd>
</dl> <h2>BUGS</h2>
<p>The <b>verify()</b> method returns a user ID, which is a poor choice and may be insecure unless used very carefully. PGP::Sign should support an option to return richer information about the signature verification, including the long hex key ID.</p>
<p>PGP::Sign does not currently work with binary data, as it unconditionally forces text mode using the <b>--textmode</b> option.</p>
<p>There is no way to tell PGP::Sign to not allow unsafe digest algorithms when generating or verifying signatures.</p>
<p>The whitespace munging support addresses the most common difference between cleartext and detached signatures, but does not deal with all of the escaping issues that are different between those two modes. It's likely that extracting a cleartext signature and verifying it with this module or using a signature from this module as a cleartext signature will not work in all cases.</p> <h2>CAVEATS</h2>
<p>This module is fairly good at what it does, but it doesn't do very much. At one point, I had plans to provide more options and more configurability in the future, particularly the ability to handle binary data, that would probably mean API changes. I'm not sure at this point whether that will ever happen.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1997-2000, 2002, 2004, 2018, 2020 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>gpg1</b>(1), File::Temp</p>
<p>RFC 4880 &lt;https://tools.ietf.org/html/rfc4880&gt;, which is the current specification for the OpenPGP message format.</p>
<p>The current version of PGP::Sign is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/pgp-sign/&gt;.</p>
