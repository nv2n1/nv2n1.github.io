---
title: "HTML::FormFu::Constraint::Email(3)"
name: "html-formfu-constraint-email"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-email/"
description: "HTML::FormFu::Constraint::Email – Email Address Constraint"
---

<p>HTML::FormFu::Constraint::Email – Email Address Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Checks the input value is an email address according to the &quot;address&quot; method of Email::Valid.</p> <h2>METHODS</h2> <h3>options</h3>
<p>Arguments: $string</p>
<p>Arguments: \@strings</p>
<p>Arguments: \%keypairs</p>
<p>Options are passed to Email::Valid. An array or single option is passd through with each option as 'true'. Using a hash instead, you can pass through more specific key pair options. Remember in both cases to omitted the leading dash that you would otherwise need if using Email::Valid directly.</p>

<pre>  type: Email
  options:
    - macheck
    - tldcheck
    - fudge
    - fqdn
    - allow_ip
    - local_rules
</pre> <h3>SEE ALSO</h3>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>The available options are as per Email::Valid but without the '-'</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;, Dean Hamstead &quot;dean@bytefoundry.com.au&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
