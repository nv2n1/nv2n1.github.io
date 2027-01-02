---
title: "CSAF::Writer(3)"
name: "csaf-writer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-writer/"
description: "CSAF::Writer – Write and distributes CSAF documents"
---

<p>CSAF::Writer – Write and distributes CSAF documents</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Writer;
    my $writer = CSAF::Writer-&gt;new(
        csaf      =&gt; $csaf,
        directory =&gt; '/var/www/html/advisories/csaf'
    );
    $writer-&gt;options-&gt;configure(
        create_gpg_signature =&gt; 1
        gpg_key              =&gt; '0123456789',
        gpg_passphrase       =&gt; 'MY_C00L_Passphrase!'
    );
    if ($writer-&gt;write) {
        say "CSAF document created";
    }</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::Writer covers most of the requirements of &quot;Distributing CSAF documents&quot;.</p>
<ul> <li>7.1.2 Requirement 2: Filename</li> <li>7.1.11 Requirement 11: One folder per year</li> <li>7.1.12 Requirement 12: index.txt</li> <li>7.1.13 Requirement 13: changes.csv</li> <li>7.1.18 Requirement 18: Integrity</li> <li>7.1.19 Requirement 19: Signatures</li>
</ul>
<p>&lt;https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html&gt;</p> <h3>METHODS</h3>
<p>CSAF::Writer inherits all methods from CSAF::Base and implements the following new ones.</p>
<dl> 
<dt>$writer-&gt;write ( $directory_path )</dt> 
<dd>Write the CSAF document in the specified $directory and create this structure:  <pre>     [ ROOT ]
        |
        |--&gt; [ YEAR ]
        |       |--&gt; CSAF document (.json)
        |       |--&gt; SHA256 integrity file (.sha256)
        |       |--&gt; SHA512 integrity file (.sha512)
        |       \--&gt; GPG signature file (.asc)
        |
        |--&gt; Index file (index.txt)
        \--&gt; Changes file (changes.csv)
    </pre> <p>This directory structure is &quot;ready&quot; to be published through in webserver (Apache, NGINX and others) via &quot;HTTPS&quot;.</p>  <pre>    $writer-&gt;write('/var/www/html/advisories/csaf');
    </pre> </dd> 
<dt>$writer-&gt;options</dt> 
<dd>Change the default options for CSAF::Options::Writer configurator.  <pre>    $writer-&gt;options-&gt;configure(
        create_sha256_integrity =&gt; 0,
        create_gpg_signature    =&gt; 1,
        update_index            =&gt; 1,
        update_changes          =&gt; 1
    );
    if (my $passphrase = get_passphrase_from_stdin) {
        $writer-&gt;options-&gt;gpg_passphrase($passphrase);
    }
    </pre> </dd>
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
