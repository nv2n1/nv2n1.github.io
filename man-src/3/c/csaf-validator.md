---
title: "CSAF::Validator(3)"
name: "csaf-validator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-validator/"
description: "CSAF::Validator – Conformance Validator"
---

<p>CSAF::Validator – Conformance Validator</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Validator;
    my $v = CSAF::Validator( csaf =&gt; $csaf );
    my @messages = $v-&gt;validate;
    if ($v-&gt;has_error) {
        say "Validator errors";
        say $_ for (@messages);
    }</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::Validator reads documents and performs a check against the JSON schema (CSAF::Validator::Schema), performs all mandatory (CSAF::Validator::MandatoryTests), optional (CSAF::Validator::OptionalTests) and informative tests (CSAF::Validator::Informative).</p>
<p>Conformance profiles:</p>
<ul> <li>CSAF basic validator: A program that reads a document and checks it against the JSON schema and performs mandatory tests.</li> <li>CSAF extended validator: A CSAF basic validator that additionally performs optional tests.</li> <li>CSAF full validator: A CSAF extended validator that additionally performs informative tests.</li>
</ul>
<p>&lt;https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html&gt;</p> <h3>METHODS</h3>
<p>CSAF::Validator inherits all methods from CSAF::Validator::Base and implements the following new ones.</p>
<dl> 
<dt>validate ( [$type] )</dt> 
<dd>Execute all validation tests type (&quot;schema&quot;, &quot;mandatory&quot;, &quot;optional&quot; and &quot;informative&quot;) and return all validation messages.  <pre>    my @messages = $v-&gt;validate;
    say $_ for (@messages);
    # Execute only the mandatory tests
    my @messages = $v-&gt;validate('mandatory');
    Carp::croak 'Validation error' if @messages;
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
