---
title: "CSAF::Options::Writer(3)"
name: "csaf-options-writer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-options-writer/"
description: "CSAF::Options::Writer – CSAF::Writer configurator"
---

<p>CSAF::Options::Writer – CSAF::Writer configurator</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Options::Writer;
    my $options = CSAF::Options::Writer-&gt;new( );
    $options-&gt;configure(
        create_sha256_integrity =&gt; 0,
        create_gpg_signature    =&gt; 1,
        update_index            =&gt; 1,
        update_changes          =&gt; 1
    );
    if (my $passphrase = get_passphrase_from_stdin) {
        $options-&gt;gpg_passphrase($passphrase);
    }</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::Options::Writer is a configurator of CSAF::Writer.</p> <h3>METHODS</h3>
<p>CSAF::Options::Writer inherits all methods from CSAF::Util::Options.</p> <h3>ATTRIBUTES</h3>
<dl> 
<dt>update_index</dt> 
<dd>Create and update the &quot;index.txt&quot; file (default &quot;TRUE&quot;).</dd> 
<dt>update_changes</dt> 
<dd>Create and update the &quot;changes.csv&quot; file (default &quot;TRUE&quot;).</dd> 
<dt>create_sha256_integrity</dt> 
<dd>Create SHA256 integrity file &quot;*.sha256&quot; for the provided CSAF document (default &quot;TRUE&quot;).</dd> 
<dt>create_sha512_integrity</dt> 
<dd>Create SHA512 integrity file &quot;*.sha512&quot; for the provided CSAF document (default &quot;TRUE&quot;).</dd> 
<dt>create_gpg_signature</dt> 
<dd>Sign the CSAF document with GPG and create signature file &quot;*.sha256&quot; (default &quot;FALSE&quot;).</dd> 
<dt>gpg_key</dt> 
<dd>Specify the default GPG key.</dd> 
<dt>gpg_passphrase</dt> 
<dd>Specify the passphrase for the provided GPG key.</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/giterlizzi/perl-CSAF/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/giterlizzi/perl-CSAF&gt;</p>

<pre>    git clone https://github.com/giterlizzi/perl-CSAF.git
</pre> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Giuseppe Di Terlizzi &lt;gdt@cpan.org&gt;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2023-2025 by Giuseppe Di Terlizzi.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
