---
title: "Perl::PrereqScanner::Scanner::Perl5(3)"
name: "perl-prereqscanner-scanner-perl5"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-prereqscanner-scanner-perl5/"
description: "Perl::PrereqScanner::Scanner::Perl5 – scan for core Perl 5 language indicators of required modules"
---

<p>Perl::PrereqScanner::Scanner::Perl5 – scan for core Perl 5 language indicators of required modules</p> <h2>VERSION</h2>
<p>version 1.100</p> <h2>DESCRIPTION</h2>
<p>This scanner will look for the following indicators:</p>
<ul> <li>plain lines beginning with &quot;use&quot;, &quot;require&quot;, or &quot;no&quot; in your perl modules and scripts, including minimum perl version</li> <li>regular inheritance declared with the &quot;base&quot; and &quot;parent&quot; pragmata</li>
</ul>
<p>Since Perl does not allow you to supply a version requirement with a &quot;require&quot; statement, the scanner will check the statement after the &quot;require Module&quot; to see if it is &quot;Module-&gt;VERSION( minimum_version );&quot;.</p>
<p>In order to provide a minimum version, that method call must meet the following requirements:</p>
<ul> <li>it must be the very next statement after &quot;require Module&quot;. Nothing can separate them but whitespace and comments (and one semicolon).</li> <li>&quot;Module&quot; must be a bareword, and match the &quot;require&quot; exactly.</li> <li>&quot;minimum_version&quot; must be a literal number, v-string, or single-quoted string. Double quotes are not allowed.</li>
</ul> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Jerome Quelin</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
