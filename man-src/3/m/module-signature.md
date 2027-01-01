---
title: "Module::Signature(3)"
name: "module-signature"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-signature/"
description: "Module::Signature – Module signature file manipulation"
---

<p>Module::Signature – DEPRECATED Module signature file manipulation</p> <h2>VERSION</h2>
<p>version 0.96</p> <h2>SYNOPSIS</h2>
<p>As a shell command:</p><pre><code>    % cpansign              # verify an existing SIGNATURE, or
                            # make a new one if none exists
    % cpansign sign         # make signature; overwrites existing one
    % cpansign -s           # same thing
    % cpansign verify       # verify a signature
    % cpansign -v           # same thing
    % cpansign -v --skip    # ignore files in MANIFEST.SKIP
    % cpansign help         # display this documentation
    % cpansign -h           # same thing</code></pre><p>In programs:</p><pre><code>    use Module::Signature qw(sign verify SIGNATURE_OK);
    sign();
    sign(overwrite =&gt; 1);       # overwrites without asking
    # see the CONSTANTS section below
    (verify() == SIGNATURE_OK) or die "failed!";</code></pre><h2>DESCRIPTION</h2>
<p><b>Module::Signature</b> adds cryptographic authentications to CPAN distributions, via the special <i>SIGNATURE</i> file.</p>
<p>If you are a module user, all you have to do is to remember to run &quot;cpansign -v&quot; (or just &quot;cpansign&quot;) before issuing &quot;perl Makefile.PL&quot; or &quot;perl Build.PL&quot;; that will ensure the distribution has not been tampered with.</p>
<p>Module authors can easily add the <i>SIGNATURE</i> file to the distribution tarball; see &quot;NOTES&quot; below for how to do it as part of &quot;make dist&quot;.</p>
<p>If you <i>really</i> want to sign a distribution manually, simply add &quot;SIGNATURE&quot; to <i>MANIFEST</i>, then type &quot;cpansign -s&quot; immediately before &quot;make dist&quot;. Be sure to delete the <i>SIGNATURE</i> file afterwards.</p>
<p>Please also see &quot;NOTES&quot; about <i>MANIFEST.SKIP</i> issues, especially if you are using <b>Module::Build</b> or writing your own <i>MANIFEST.SKIP</i>.</p>
<p>Signatures made with Module::Signature prior to version 0.82 used the SHA1 algorithm by default. SHA1 is now considered broken, and therefore module authors are strongly encouraged to regenerate their <i>SIGNATURE</i> files. Users verifying old SHA1 signature files will receive a warning.</p> <h2>NAME</h2>
<p>Module::Signature - Module signature file manipulation</p> <h2>DEPRECATION NOTICE</h2>
<p><b>Module::Signature</b> has been deprecated because it does not provide the user with the security assurance that its usage would imply.</p>
<p>Module authors, who have used <b>Module::Signature</b>, have not always replaced their keys before they expire. Depending on a user's configuration it can cause issues with the installation of those modules.</p>
<p>In addition, since it was written, the key server infrastructure has changed and the ability to securely find keys has greatly diminished.</p>
<p>Module authors should remove the SIGNATURE file when they upload new versions to PAUSE. Module users should uninstall <b>Module::Signature</b>.</p> <h2>VARIABLES</h2>
<p>No package variables are exported by default.</p>
<dl> 
<dt>$Verbose</dt> 
<dd>If true, Module::Signature will give information during processing including gpg output. If false, Module::Signature will be as quiet as possible as long as everything is working ok. Defaults to false.</dd> 
<dt>$SIGNATURE</dt> 
<dd>The filename for a distribution's signature file. Defaults to &quot;SIGNATURE&quot;.</dd> 
<dt>$AUTHOR</dt> 
<dd>The key ID used for signature. If empty/null/0, &quot;gpg&quot;'s configured default ID, or the most recently added key within the secret keyring for &quot;Crypt::OpenPGP&quot;, will be used for the signature.</dd> 
<dt>$KeyServer</dt> 
<dd>The OpenPGP key server for fetching the author's public key (currently only implemented on &quot;gpg&quot;, not &quot;Crypt::OpenPGP&quot;). May be set to a false value to prevent this module from fetching public keys.</dd> 
<dt>$KeyServerPort</dt> 
<dd>The OpenPGP key server port, defaults to 11371.</dd> 
<dt>$Timeout</dt> 
<dd>Maximum time to wait to try to establish a link to the key server. Defaults to 3.</dd> 
<dt>$AutoKeyRetrieve</dt> 
<dd>Whether to automatically fetch unknown keys from the key server. Defaults to 1.</dd> 
<dt>$Cipher</dt> 
<dd>The default cipher used by the &quot;Digest&quot; module to make signature files. Defaults to &quot;SHA256&quot;, but may be changed to other ciphers via the &quot;MODULE_SIGNATURE_CIPHER&quot; environment variable if the SHA256 cipher is undesirable for the user. <p>The cipher specified in the <i>SIGNATURE</i> file's first entry will be used to validate its integrity. For &quot;SHA256&quot;, the user needs to have any one of these modules installed: <b>Digest::SHA</b>, <b>Digest::SHA256</b>, or <b>Digest::SHA::PurePerl</b>.</p> </dd> 
<dt>$Preamble</dt> 
<dd>The explanatory text written to newly generated <i>SIGNATURE</i> files before the actual entries.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>Module::Signature</b> honors these environment variables:</p>
<dl> 
<dt>MODULE_SIGNATURE_AUTHOR</dt> 
<dd>Works like $AUTHOR.</dd> 
<dt>MODULE_SIGNATURE_CIPHER</dt> 
<dd>Works like $Cipher.</dd> 
<dt>MODULE_SIGNATURE_VERBOSE</dt> 
<dd>Works like $Verbose.</dd> 
<dt>MODULE_SIGNATURE_KEYSERVER</dt> 
<dd>Works like $KeyServer.</dd> 
<dt>MODULE_SIGNATURE_KEYSERVERPORT</dt> 
<dd>Works like $KeyServerPort.</dd> 
<dt>MODULE_SIGNATURE_TIMEOUT</dt> 
<dd>Works like $Timeout.</dd>
</dl> <h2>CONSTANTS</h2>
<p>These constants are not exported by default.</p>
<dl> 
<dt>CANNOT_VERIFY (0E0)</dt> 
<dd>Cannot verify the OpenPGP signature, maybe due to the lack of a network connection to the key server, or if neither gnupg nor Crypt::OpenPGP exists on the system.</dd> 
<dt>SIGNATURE_OK (0)</dt> 
<dd>Signature successfully verified.</dd> 
<dt>SIGNATURE_MISSING (-1)</dt> 
<dd>The <i>SIGNATURE</i> file does not exist.</dd> 
<dt>SIGNATURE_MALFORMED (-2)</dt> 
<dd>The signature file does not contains a valid OpenPGP message.</dd> 
<dt>SIGNATURE_BAD (-3)</dt> 
<dd>Invalid signature detected -- it might have been tampered with.</dd> 
<dt>SIGNATURE_MISMATCH (-4)</dt> 
<dd>The signature is valid, but files in the distribution have changed since its creation.</dd> 
<dt>MANIFEST_MISMATCH (-5)</dt> 
<dd>There are extra files in the current directory not specified by the MANIFEST file.</dd> 
<dt>CIPHER_UNKNOWN (-6)</dt> 
<dd>The cipher used by the signature file is not recognized by the &quot;Digest&quot; and &quot;Digest::*&quot; modules.</dd>
</dl> <h2>NOTES</h2> <h3>Signing your module as part of &quot;make dist&quot;</h3>
<p>The easiest way is to use <b>Module::Install</b>:</p>

<pre>    sign;       # put this before &quot;WriteAll&quot;
    WriteAll;
</pre>
<p>For <b>ExtUtils::MakeMaker</b> (version 6.18 or above), you may do this:</p>

<pre>    WriteMakefile(
        (MM-&gt;can('signature_target') ? (SIGN =&gt; 1) : ()),
        # ... original arguments ...
    );
</pre>
<p>Users of <b>Module::Build</b> may do this:</p>

<pre>    Module::Build-&gt;new(
        (sign =&gt; 1),
        # ... original arguments ...
    )-&gt;create_build_script;
</pre> <h3><i>MANIFEST.SKIP</i> Considerations</h3>
<p>(The following section is lifted from Iain Truskett's <b>Test::Signature</b> module, under the Perl license. Thanks, Iain!)</p>
<p>It is <b>imperative</b> that your <i>MANIFEST</i> and <i>MANIFEST.SKIP</i> files be accurate and complete. If you are using &quot;ExtUtils::MakeMaker&quot; and you do not have a <i>MANIFEST.SKIP</i> file, then don't worry about the rest of this. If you do have a <i>MANIFEST.SKIP</i> file, or you use &quot;Module::Build&quot;, you must read this.</p>
<p>Since the test is run at &quot;make test&quot; time, the distribution has been made. Thus your <i>MANIFEST.SKIP</i> file should have the entries listed below.</p>
<p>If you're using &quot;ExtUtils::MakeMaker&quot;, you should have, at least:</p>

<pre>    #defaults
    ^Makefile$
    ^blib/
    ^pm_to_blib
    ^blibdirs
</pre>
<p>These entries are part of the default set provided by &quot;ExtUtils::Manifest&quot;, which is ignored if you provide your own <i>MANIFEST.SKIP</i> file.</p>
<p>If you are using &quot;Module::Build&quot;, you should have two extra entries:</p>

<pre>    ^Build$
    ^_build/
</pre>
<p>If you don't have the correct entries, &quot;Module::Signature&quot; will complain that you have:</p>

<pre>    ==&gt; MISMATCHED content between MANIFEST and distribution files! &lt;==
</pre>
<p>You should note this during normal development testing anyway.</p> <h3>Testing signatures</h3>
<p>You may add this code as <i>t/0-signature.t</i> in your distribution tree:</p>

<pre>    #!/usr/bin/perl
    use strict;
    print &quot;1..1\n&quot;;
    if (!$ENV{TEST_SIGNATURE}) {
        print &quot;ok 1 # skip Set the environment variable&quot;,
                    &quot; TEST_SIGNATURE to enable this test\n&quot;;
    }
    elsif (!-s 'SIGNATURE') {
        print &quot;ok 1 # skip No signature file found\n&quot;;
    }
    elsif (!eval { require Module::Signature; 1 }) {
        print &quot;ok 1 # skip &quot;,
                &quot;Next time around, consider install Module::Signature, &quot;,
                &quot;so you can verify the integrity of this distribution.\n&quot;;
    }
    elsif (!eval { require Socket; Socket::inet_aton('keyserver.ubuntu.com') }) {
        print &quot;ok 1 # skip &quot;,
                &quot;Cannot connect to the keyserver\n&quot;;
    }
    else {
        (Module::Signature::verify() == Module::Signature::SIGNATURE_OK())
            or print &quot;not &quot;;
        print &quot;ok 1 # Valid signature\n&quot;;
    }
    __END__
</pre>
<p>If you are already using <b>Test::More</b> for testing, a more straightforward version of <i>t/0-signature.t</i> can be found in the <b>Module::Signature</b> distribution.</p>
<p>Note that &quot;MANIFEST.SKIP&quot; is considered by default only when $ENV{TEST_SIGNATURE} is set to a true value.</p>
<p>Also, if you prefer a more full-fledged testing package, and are willing to inflict the dependency of <b>Module::Build</b> on your users, Iain Truskett's <b>Test::Signature</b> might be a better choice.</p> <h2>SEE ALSO</h2>
<p>Digest, Digest::SHA, Digest::SHA::PurePerl</p>
<p>ExtUtils::Manifest, Crypt::OpenPGP, Test::Signature</p>
<p>Module::Install, ExtUtils::MakeMaker, Module::Build</p>
<p>Dist::Zilla::Plugin::Signature</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>LICENSE</h2>
<p>This work is under a <b>CC0 1.0 Universal</b> License, although a portion of the documentation (as detailed above) is under the Perl license.</p>
<p>To the extent possible under law, 唐鳳 has waived all copyright and related or neighboring rights to Module-Signature.</p>
<p>This work is published from Taiwan.</p>
<p>&lt;http://creativecommons.org/publicdomain/zero/1.0&gt;</p> <h2>AUTHOR</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by waved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
