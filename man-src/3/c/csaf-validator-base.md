---
title: "CSAF::Validator::Base(3)"
name: "csaf-validator-base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-validator-base/"
description: "CSAF::Validator::Base – Base class for CSAF validation"
---

<p>CSAF::Validator::Base – Base class for CSAF validation</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Validator::Base;
    my $v = CSAF::Validator::Base-&gt;new( csaf =&gt; $csaf );</code></pre><h2>DESCRIPTION</h2> <h3>ATTRIBUTES</h3>
<dl> 
<dt>messages</dt> 
<dd>ARRAY of validation messages.</dd> 
<dt>tests</dt> 
<dd>ARRAY of test IDs.</dd>
</dl> <h3>METHODS</h3>
<p>CSAF::Validator::Base inherits all methods from CSAF::Base and implements the following new ones.</p>
<dl> 
<dt>add_message</dt> 
<dd>Add new CSAF::Validator::Message item.  <pre>    $v-&gt;add_message(
        type     =&gt; 'warning',
        category =&gt; 'optional',
        path     =&gt; '/document/tracking/initial_release_date',
        code     =&gt; '6.2.5',
        message  =&gt; 'Older Initial Release Date than Revision History'
    );
    </pre> </dd> 
<dt>exec_test</dt> 
<dd>Execute a single validation test.  <pre>    $v-&gt;exec_test('6.2.5');
    </pre> </dd> 
<dt>has_error</dt> 
<dd>Check if validation have error messages  <pre>    my @messages = $v-&gt;validate;
    if ($v-&gt;has_error) {
        say &quot;Invalid CSAF document&quot;;
        say $_ for (@messages);
    }
    </pre> </dd> 
<dt>has_warning</dt> 
<dd>Check if validation have warning messages  <pre>    my @messages = $v-&gt;validate;
    if ($v-&gt;has_warning) {
        say &quot;CSAF document with warnings&quot;;
        say $_ for (@messages);
    }
    </pre> </dd> 
<dt>validate</dt> 
<dd>Execute all validation tests and return all validation messages.  <pre>    my @messages = $v-&gt;validate;
    say $_ for (@messages);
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
