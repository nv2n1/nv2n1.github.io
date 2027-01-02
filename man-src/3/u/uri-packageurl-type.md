---
title: "URI::PackageURL::Type(3)"
name: "uri-packageurl-type"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-packageurl-type/"
description: "URI::PackageURL::Type – PURL type definition class for URI::PackageURL"
---

<p>URI::PackageURL::Type – PURL type definition class for URI::PackageURL</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::PackageURL::Type;
  # Load 'cpan' PURL type definition
  $type = URI::PackageURL::Type-&gt;new('cpan');
  say $type-&gt;definition-&gt;{description};</code></pre><h2>DESCRIPTION</h2>
<p>URL::PackageURL::Type is the PURL type definition helper for URL::PackageURL.</p> <h3>FUNCTIONAL INTERFACE</h3>
<p><b><i>definition_dir</i></b><i></i></p>

<pre>    $path = URI::PackageURL::Type::definition_dir();
</pre>
<p>Return the local PURL type definitions directory.</p> <h3>OBJECT-ORIENTED INTERFACE</h3>
<p><b><i>new</i></b><i></i></p>

<pre>    $purl_type = URI::PackageURL::Type-&gt;new($purl_type)
</pre>
<p>Create new <b>URI::PackageURL::Type</b> instance and load PURL type definition for normalization and validation.</p>

<pre>    $purl_type = URI::PackageURL::Type-&gt;new('cpan');
</pre>
<p><b><i>normalize</i></b><i></i></p>

<pre>    $purl_type-&gt;normalize(%components)
</pre>
<p>Perform PURL components normalization:</p>

<pre>    %components = $purl_type-&gt;normalize(
        type      =&gt; 'CPAN',
        namespace =&gt; 'gdt',
        name      =&gt; 'URI-PackageURL'
    );
    say Dumper(\%components);
    # {
    #   type      =&gt; 'cpan',
    #   namespace =&gt; 'GDT',
    #   name      =&gt; 'URI-PackageURL'
    # }
</pre>
<p><b><i>validate</i></b><i></i></p>

<pre>    $purl_type-&gt;validate(%components)
</pre>
<p>Perform PURL components validation:</p>

<pre>    $purl_type-&gt;validate(
        type =&gt; 'CPAN',
        name =&gt; 'URI-PackageURL'
    );
</pre> <h3>Definition</h3>
<dl> 
<dt>$purl_type-&gt;schema_id</dt> 
 
<dt>$purl_type-&gt;type_name</dt> 
 
<dt>$purl_type-&gt;description</dt> 
 
<dt>$purl_type-&gt;default_repository_url</dt> 
 
<dt>$purl_type-&gt;examples</dt> 
 
<dt>$purl_type-&gt;repository</dt> 
 
<dt>$purl_type-&gt;note</dt> 
 
<dt>$purl_type-&gt;reference_urls</dt> 

</dl>
<p><i>Component definition</i></p>
<dl> 
<dt>$purl_type-&gt;namespace_definition</dt> 
 
<dt>$purl_type-&gt;name_definition</dt> 
 
<dt>$purl_type-&gt;version_definition</dt> 
 
<dt>$purl_type-&gt;qualifiers_definition</dt> 
 
<dt>$purl_type-&gt;subpath_definition</dt> 

</dl>
<p><i>Helpers</i></p>
<dl> 
<dt>$purl_type-&gt;component_have_definition($component)</dt> 
 
<dt>$purl_type-&gt;component_definition($component)</dt> 
 
<dt>$purl_type-&gt;component_case_sensitive($component)</dt> 
 
<dt>$purl_type-&gt;component_is_case_sensitive($component)</dt> 
 
<dt>$purl_type-&gt;component_is_optional($component)</dt> 
 
<dt>$purl_type-&gt;component_is_prohibited($component)</dt> 
 
<dt>$purl_type-&gt;component_is_required($component)</dt> 
 
<dt>$purl_type-&gt;component_native_name($component)</dt> 
 
<dt>$purl_type-&gt;component_normalization_rules($component)</dt> 
 
<dt>$purl_type-&gt;component_note($component)</dt> 
 
<dt>$purl_type-&gt;component_permitted_characters($component)</dt> 
 
<dt>$purl_type-&gt;component_requirement($component)</dt> 

</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/giterlizzi/perl-URI-PackageURL/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/giterlizzi/perl-URI-PackageURL&gt;</p>

<pre>    git clone https://github.com/giterlizzi/perl-URI-PackageURL.git
</pre> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Giuseppe Di Terlizzi &lt;gdt@cpan.org&gt;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2022-2026 by Giuseppe Di Terlizzi.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
