---
title: "Perl::Critic::Policy::InputOutput::RequireEncodingWithUTF8Layer(3)"
name: "perl-critic-policy-inputoutput-requireencodingwithutf8layer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-requireencodingwithutf8layer/"
description: "Perl::Critic::Policy::InputOutput::RequireEncodingWithUTF8Layer – Write \"open $fh, q{<:encoding(UTF-8)}, $filename;\" instead of \"open $fh, q{<:utf8}, $filename;\"."
---

<p>Perl::Critic::Policy::InputOutput::RequireEncodingWithUTF8Layer – Write &quot;open $fh, q{&lt;:encoding(UTF-8)}, $filename;&quot; instead of &quot;open $fh, q{&lt;:utf8}, $filename;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Use of the &quot;:utf8&quot; I/O layer (as opposed to :encoding(UTF8) or :encoding(UTF-8)) was suggested in the Perl documentation up to version 5.8.8. This may be OK for output, but on input &quot;:utf8&quot; does not validate the input, leading to unexpected results.</p>
<p>An exploit based on this behavior of &quot;:utf8&quot; is exhibited on PerlMonks at &lt;http://www.perlmonks.org/?node_id=644786&gt;. The exploit involves a string read from an external file and sanitized with &quot;m/^(\w+)$/&quot;, where $1 nonetheless ends up containing shell meta-characters.</p>
<p>To summarize:</p>

<pre> open $fh, '&lt;:utf8', 'foo.txt';             # BAD
 open $fh, '&lt;:encoding(UTF8)', 'foo.txt';   # GOOD
 open $fh, '&lt;:encoding(UTF-8)', 'foo.txt';  # BETTER
</pre>
<p>See the Encode documentation for the difference between &quot;UTF8&quot; and &quot;UTF-8&quot;. The short version is that &quot;UTF-8&quot; implements the Unicode standard, and &quot;UTF8&quot; is liberalized.</p>
<p>For consistency's sake, this policy checks files opened for output as well as input. For complete coverage it also checks binmode() calls, where the direction of operation can not be determined.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>Because &quot;Perl::Critic&quot; does a static analysis, this policy can not detect cases like</p>

<pre> my $encoding = ':utf8';
 binmode $fh, $encoding;
</pre>
<p>where the encoding is computed.</p> <h2>SEE ALSO</h2>
<p>PerlIO</p>
<p>Encode</p>
<p>&quot;perldoc -f binmode&quot;</p>
<p>&lt;http://www.socialtext.net/perl5/index.cgi?the_utf8_perlio_layer&gt;</p>
<p>&lt;http://www.perlmonks.org/?node_id=644786&gt;</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>wyant at cpan dot org</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2011 Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
