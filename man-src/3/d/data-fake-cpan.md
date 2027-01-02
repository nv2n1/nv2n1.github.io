---
title: "Data::Fake::CPAN(3)"
name: "data-fake-cpan"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake-cpan/"
description: "Data::Fake::CPAN – a Data::Fake plugin for CPAN data and distributions"
---

<p>Data::Fake::CPAN – a Data::Fake plugin for CPAN data and distributions</p> <h2>VERSION</h2>
<p>version 0.027</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Fake qw(CPAN);
  my $dist = fake_cpan_distribution()-&gt;();
  my $archive = $dist-&gt;make_archive({ dir =&gt; '.' });
  say "Produced archive as $archive (cpan author: " . $dist-&gt;cpan_author . ")";
  say "- $_" for sort map {; $_-&gt;name } $dist-&gt;packages;</code></pre><p>This is a Data::Fake plugin for generating CPAN distributions. Right now, it can't be configured in any way, but future revisions might add some options. You can use this to generate libraries to test your CPAN-related tooling, to test PAUSE &lt;https://pause.perl.org&gt;. Make 10,000 and host your own competing CPAN. The possibilities are endless.</p><p>All the "fake_..." functions exported by Data::Fake::CPAN are exported by default, and you're meant to use them via "use Data::Fake". Like the rest of Data::Fake generators, they return subroutines that you must call to get the actual faked data.</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>fake_cpan_author</h3>
<p>This generator generates objects representing CPAN authors. These methods are provided</p>
<ul> <li>given_name - a first name from Data::Fake::Names</li> <li>surname - a surname from Data::Fake::Names</li> <li>full_name - given name, space, surname</li> <li>pauseid - an all caps PAUSE user id</li> <li>email_address - an email address</li> <li>name_and_email - a string in the form &quot;full_name &lt;email_address&gt;&quot;</li>
</ul>
<p>If you call this generator many times, you might get duplicated data, but the odds are not high.</p> <h3>fake_cpan_distribution</h3>
<p>This creates an entire CPAN distribution, as a Module::Faker::Dist object. It will contain at least one package, and possibly several.</p> <h3>fake_license</h3>
<p>This generator will spit out license values for a CPAN::Meta file, like &quot;perl_5&quot; or &quot;openssl&quot; or &quot;unknown&quot;.</p> <h3>fake_package_names</h3>
<pre>  my $generator = fake_package_names($n);
</pre>
<p>The constructed generator will return <i>n</i> package names. The first package name will be a prefix of all the rest of the package names.</p> <h3>fake_prereqs</h3>
<p>This generator will produce a reference to a hash that can be used as the &quot;prereqs&quot; entry in a CPAN::Meta file. Various type and phase combinations will be produced with unevenly distributed probabilities. All package names will be faked with &quot;fake_package_names&quot;.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
