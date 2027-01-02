---
title: "CSAF::Util::Options(3)"
name: "csaf-util-options"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-util-options/"
description: "CSAF::Util::Options – Options utility for CSAF"
---

<p>CSAF::Util::Options – Options utility for CSAF</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::CSAF::Options {
        use Moo;
        with 'CSAF::Util::Options';
        has enable_foo =&gt; (is =&gt; 'rw', required =&gt; 1);
        has make_bar =&gt; (is =&gt; 'rw');
    }
    package My::CSAF {
        use Moo;
        use My::CSAF::Options;
        has options =&gt; (is =&gt; 'lazy', build =&gt; 1);
        sub _build_options { My::CSAF::Options-&gt;new }
        sub my_job {
            my $self = shift;
            $self-&gt;options-&gt;configure(make_bar =&gt; $bar);
            if ($self-&gt;options-&gt;enable_foo) {
                [...]
            }
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::Util::Options is Moo role and utility for CSAF.</p> <h3>ATTRIBUTES</h3>
<dl> 
<dt>config_file</dt> 
<dd>Load config from YAML file.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>configure</dt> 
<dd>Configure an item.  <pre>    $options-&gt;configure(
        foo =&gt; 'foo',
        bar =&gt; 'bar',
        baz =&gt; 'baz'
    );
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
