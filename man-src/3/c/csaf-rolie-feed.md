---
title: "CSAF::ROLIE::Feed(3)"
name: "csaf-rolie-feed"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-rolie-feed/"
description: "CSAF::ROLIE::Feed – Build ROLIE (Resource-Oriented Lightweight Information Exchange) feed"
---

<p>CSAF::ROLIE::Feed – Build ROLIE (Resource-Oriented Lightweight Information Exchange) feed</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::ROLIE::Feed;
    my $rolie = CSAF::ROLIE::Feed-&gt;new;
    $rolie-&gt;options-&gt;configure(
        feed_id    =&gt; 'acme-csaf-feed-tlp-white',
        feed_title =&gt; 'ACME Security Advisory CSAF feed (TLP:WHITE)'
        base_url   =&gt; 'https://security.acme.tld/advisories/csaf'
    );
    # Add CSAF document entry
    $rolie-&gt;add_entry($csaf);
    if ($rolie-&gt;write) {
        say "ROLIE feed created";
    }</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::ROLIE::Feed build a ROLIE (Resource-Oriented Lightweight Information Exchange) feed using the CSAF documents.</p>
<p>&lt;https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html&gt;</p>
<p>The Resource Oriented Lightweight Information Exchange (ROLIE) is standard (RFC-8322) for exchanging security automation information between two machines, or between a machine and a human operator.</p>
<p>&lt;https://tools.ietf.org/html/rfc8322&gt;</p> <h3>ATTRIBUTES</h3>
<dl> 
<dt>id</dt> 
<dd>Feed ID</dd> 
<dt>title</dt> 
<dd>Feed title</dd> 
<dt>link</dt> 
 
<dt>category</dt> 
<dd>Feed category</dd> 
<dt>entry</dt> 
<dd>Feed entries</dd> 
<dt>updated</dt> 
<dd>Feed last update</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>$rolie-&gt;options</dt> 
<dd>Change the default options for CSAF::Options::ROLIE configurator.  <pre>    $rolie-&gt;options-&gt;configure(
        feed_title =&gt; 'ACME Security Advisory CSAF feed (TLP:WHITE)'
        base_url   =&gt; 'https://security.acme.tld/advisories/csaf'
    );
    </pre> </dd> 
<dt>$rolie-&gt;add_entry ( $csaf, [ $options ])</dt> 
<dd>Add a CSAF document to the ROLIE feed and provide a $options hash to include the integrity and signature files.  <pre>    $rolie-&gt;add_entry($csaf, {
        integrity =&gt; {
            sha256 =&gt; 0,
            sha512 =&gt; 1
        },
        signature =&gt; 1 
    });
    </pre> </dd> 
<dt>$rolie-&gt;from_csaf_directory ( [$path] )</dt> 
<dd>Create ROLIE feed from the provided CSAF directory in $path. If $path is not specified, the name will be taken from the &quot;csaf_directory&quot; option in CSAF::Options::ROLIE.  <pre>    $rolie-&gt;from_csaf_directory('/var/www/html/advisories/csaf');
    $rolie-&gt;write;
    </pre> </dd> 
<dt>$rolie-&gt;from_file ( $path )</dt> 
<dd>Import ROLIE feed from the provided file.</dd> 
<dt>$rolie-&gt;import_entry_from_file ( $path )</dt> 
<dd>Import only the entries from provided ROLIE feed file.</dd> 
<dt>$rolie-&gt;render</dt> 
<dd>Render a ROLIE feed in JSON.  <pre>    $rolie-&gt;render;
    </pre> </dd> 
<dt>$rolie-&gt;write ( [$path] )</dt> 
<dd>Render and write a ROLIE feed. If $path is not specified, the name will be taken from the &quot;feed_filename&quot; option in CSAF::Options::ROLIE (default &quot;csaf-feed-tlp-white.json&quot;).  <pre>    $rolie-&gt;write('acme-csaf-feed-tlp-white.json');
    </pre> </dd> 
<dt>$rolie-&gt;TO_JSON</dt> 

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
