---
title: "URI::PackageURL::App(3)"
name: "uri-packageurl-app"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-packageurl-app/"
description: "URI::PackageURL::App – URI::PackageURL (PURL) Command Line Interface"
---

<p>$type – $type_name</p> <h2>DESCRIPTION</h2>
<p>$description</p> <h2>SYNTAX</h2>
<p>The structure of a PURL for this package type is:</p>
<p>$purl_syntax</p>
<p>MAN</p>

<pre>    foreach my $component (qw[namespace name version subpath]) {
        next unless $definition-&gt;component_have_definition($component);
        my $requirement          = $definition-&gt;component_requirement($component);
        my $permitted_characters = $definition-&gt;component_permitted_characters($component);
        my $normalization_rules  = $definition-&gt;component_normalization_rules($component);
        my $case_sensitive       = $definition-&gt;component_case_sensitive($component);
        my $native_name          = $definition-&gt;component_native_name($component);
        my $note                 = $definition-&gt;component_note($component);
        $man .= sprintf &quot;=head2 %s\n\n&quot;, ucfirst $component;
        $man .= &quot;=over 2\n\n&quot;;
        if ($requirement) {
            $man .= sprintf &quot;=item B&lt;Requirement&gt;: %s\n\n&quot;, ucfirst($requirement);
        }
        if ($permitted_characters) {
            $man .= sprintf &quot;=item B&lt;Permitted Characters&gt;: %s\n\n&quot;, ucfirst($permitted_characters);
        }
        if ($case_sensitive) {
            $man .= sprintf &quot;=item B&lt;Is Case Sensitive&gt;: %s\n\n&quot;, ($case_sensitive ? 'Yes' : 'No');
        }
        if (@{$normalization_rules}) {
            $man .= &quot;=item B&lt;Normalization Rules&gt;:\n\n&quot;;
            $man .= &quot;=over 2\n\n&quot;;
            foreach (@{$normalization_rules}) {
                $man .= sprintf &quot;=item * %s\n\n&quot;, $_;
            }
            $man .= &quot;=back\n\n&quot;;
        }
        if ($native_name) {
            $man .= &quot;=item B&lt;Native Label&gt;: $native_name\n\n&quot;;
        }
        $man .= &quot;=back\n\n&quot;;
        if ($note) {
            $man .= sprintf &quot;%s\n\n&quot;, _md_to_pod($note);
        }
    }
    if (@{$qualifiers_definition}) {
        $man .= &quot;=head2 Qualifiers\n\n&quot;;
        $man .= &quot;=over 2\n\n&quot;;
        foreach my $qualifier (@{$qualifiers_definition}) {
            $man .= sprintf &quot;=item C&lt;%s&gt;\n\n&quot;, $qualifier-&gt;{key};
            if (my $requirement = $qualifier-&gt;{requirement}) {
                $man .= sprintf &quot;Requirement: %s\n\n&quot;, ucfirst($requirement);
            }
            if (my $native_name = $qualifier-&gt;{native_name}) {
                $man .= sprintf &quot;Native name: %s\n\n&quot;, $native_name;
            }
            if (my $default_value = $qualifier-&gt;{default_value}) {
                $man .= sprintf &quot;Default value: %s\n\n&quot;, $default_value;
            }
            $man .= sprintf &quot;%s\n\n&quot;, _md_to_pod($qualifier-&gt;{description});
        }
        $man .= &quot;=back\n\n&quot;;
    }
    if ($repository) {
        my $use_repository         = $repository-&gt;{use_repository} ? 'Yes' : 'No';
        my $default_repository_url = $repository-&gt;{default_repository_url};
        $man .= &quot;=head1 REPOSITORY\n\n&quot;;
        $man .= &quot;=over\n\n&quot;;
        $man .= sprintf &quot;=item B&lt;Use repository&gt;: %s\n\n&quot;,         $repository-&gt;{use_repository} ? 'Yes' : 'No';
        $man .= sprintf &quot;=item B&lt;Default repository URL&gt;: %s\n\n&quot;, $repository-&gt;{default_repository_url} || '(none)';
        $man .= &quot;=back\n\n&quot;;
        if (my $note = $repository-&gt;{note}) {
            $man .= sprintf &quot;%s\n\n&quot;, _md_to_pod($note);
        }
    }
    if (@{$examples}) {
        $man .= &quot;=head1 EXAMPLES\n\n&quot;;
        $man .= &quot;=over 2\n\n&quot;;
        foreach (@{$examples}) {
            $man .= sprintf &quot;=item * %s\n\n&quot;, $_;
        }
        $man .= &quot;=back\n\n&quot;;
    }
    if ($note) {
        $man .= &quot;=head1 NOTES\n\n&quot;;
        $man .= sprintf &quot;$note\n\n&quot;;
    }
    $man .= &quot;=head1 REFERENCES\n\n&quot;;
    $man .= &quot;=over 2\n\n&quot;;
    $man .= sprintf &quot;=item * %s schema ID, L&lt;%s&gt;\n\n&quot;, $type_name, $schema_id;
    foreach (@{$reference_urls}) {
        $man .= sprintf &quot;=item * %s reference, L&lt;%s&gt;\n\n&quot;, $type_name, $_;
    }
    $man .= &quot;=item * PURL specification, L&lt;https://github.com/package-url/purl-spec&gt;\n\n&quot;;
    $man .= &quot;=item * VERS specification, L&lt;https://github.com/package-url/vers-spec&gt;\n\n&quot;;
    $man .= &quot;=back\n\n&quot;;
    Pod::Text-&gt;new-&gt;parse_string_document($man, \my $output);
    exit;
</pre>
<p>}</p>
<p>1;</p>
<p>__END__</p> <h2>NAME</h2>
<p>URI::PackageURL::App - URI::PackageURL (PURL) Command Line Interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use URI::PackageURL::App qw(run);
    run(\@ARGV);</code></pre><h2>DESCRIPTION</h2>
<p>URI::PackageURL::App &quot;Command Line Interface&quot; helper module for &quot;purl-tool(1)&quot;.</p>
<dl> 
<dt>URI::PackageURL-&gt;run(@args)</dt> 
<dd>Execute the command</dd> 
<dt>cli_error($error)</dt> 
<dd>Clean error</dd>
</dl> <h2>AUTHOR</h2>
<p>Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2022-2026 Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
