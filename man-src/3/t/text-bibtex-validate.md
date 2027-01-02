---
title: "Text::BibTeX::Validate(3)"
name: "text-bibtex-validate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bibtex-validate/"
description: "Text::BibTeX::Validate – validator for BibTeX format"
---

<p>Text::BibTeX::Validate – validator for BibTeX format</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::BibTeX;
    use Text::BibTeX::Validate qw( validate_BibTeX );
    my $bibfile = Text::BibTeX::File-&gt;new( 'bibliography.bib' );
    while( my $entry = Text::BibTeX::Entry-&gt;new( $bibfile ) ) {
        for my $warning (validate_BibTeX( $entry )) {
            print STDERR "$warning\n";
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>Text::BibTeX::Validate checks the standard fields of BibTeX entries for their compliance with their format. In particular, value of &quot;email&quot; is checked against RFC 822 mandated email address syntax, value of &quot;doi&quot; is checked to start with 10. and contain at least one &quot;/&quot; and so on. Some nonstandard fields as &quot;isbn&quot;, &quot;issn&quot; and &quot;url&quot; are also checked. Failures of checks are returned as instances of Text::BibTeX::Validate::Warning.</p> <h2>METHODS</h2> <h3>validate_BibTeX( $what )</h3>
<p>Takes plain Perl hash reference containing BibTeX fields and their values, as well as Text::BibTeX::Entry instances and returns an array of validation messages as instances of Text::BibTeX::Validate::Warning.</p> <h3>clean_BibTeX( $what )</h3>
<p>Takes the same input as &quot;validate_BibTeX&quot; and attempts to reconcile trivial issues like dropping the resolver URL part of DOIs (see &quot;shorten_DOI&quot; method) and converting month numbers into three-letter abbreviations.</p> <h3>shorten_DOI( $doi )</h3>
<p>Remove the resolver URL part, as well as &quot;doi:&quot; prefixes, from DOIs.</p> <h2>AUTHORS</h2>
<p>Andrius Merkys, &lt;merkys@cpan.org&gt;</p>
