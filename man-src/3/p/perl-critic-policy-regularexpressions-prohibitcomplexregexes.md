---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitComplexRegexes(3)"
name: "perl-critic-policy-regularexpressions-prohibitcomplexregexes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibitcomplexregexes/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitComplexRegexes – Split long regexps into smaller \"qr//\" chunks."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitComplexRegexes – Split long regexps into smaller &quot;qr//&quot; chunks.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Big regexps are hard to read, perhaps even the hardest part of Perl. A good practice to write digestible chunks of regexp and put them together. This policy flags any regexp that is longer than &quot;N&quot; characters, where &quot;N&quot; is a configurable value that defaults to 60. If the regexp uses the &quot;x&quot; flag, then the length is computed after parsing out any comments or whitespace.</p>
<p>Unfortunately the use of descriptive (and therefore longish) variable names can cause regexps to be in violation of this policy, so interpolated variables are counted as 4 characters no matter how long their names actually are.</p> <h2>CASE STUDY</h2>
<p>As an example, look at the regexp used to match email addresses in Email::Valid::Loose (tweaked lightly to wrap for POD)</p>

<pre>    (?x-ism:(?:[^(\040)&lt;&gt;@,;:&quot;.\\\[\]\000-\037\x80-\xff]+(?![^(\040)&lt;&gt;@,;:&quot;.\\\[\]
    \000-\037\x80-\xff])|&quot;[^\\\x80-\xff\n\015&quot;]*(?:\\[^\x80-\xff][^\\\x80-\xff\n\015
    &quot;]*)*&quot;)(?:(?:[^(\040)&lt;&gt;@,;:&quot;.\\\[\]\000-\037\x80-\xff]+(?![^(\040)&lt;&gt;@,;:&quot;.\\\[
    \]\000-\037\x80-\xff])|&quot;[^\\\x80-\xff\n\015&quot;]*(?:\\[^\x80-\xff][^\\\x80-\xff\n
    \015&quot;]*)*&quot;)|\.)*\@(?:[^(\040)&lt;&gt;@,;:&quot;.\\\[\]\000-\037\x80-\xff]+(?![^(\040)&lt;&gt;@,
    ;:&quot;.\\\[\]\000-\037\x80-\xff])|\[(?:[^\\\x80-\xff\n\015\[\]]|\\[^\x80-\xff])*\]
    )(?:\.(?:[^(\040)&lt;&gt;@,;:&quot;.\\\[\]\000-\037\x80-\xff]+(?![^(\040)&lt;&gt;@,;:&quot;.\\\[\]\000
    -\037\x80-\xff])|\[(?:[^\\\x80-\xff\n\015\[\]]|\\[^\x80-\xff])*\]))*)
</pre>
<p>which is constructed from the following code:</p>

<pre>    my $esc         = '\\\\';
    my $period      = '\.';
    my $space       = '\040';
    my $open_br     = '\[';
    my $close_br    = '\]';
    my $nonASCII    = '\x80-\xff';
    my $ctrl        = '\000-\037';
    my $cr_list     = '\n\015';
    my $qtext       = qq/[^$esc$nonASCII$cr_list\&quot;]/; # &quot;
    my $dtext       = qq/[^$esc$nonASCII$cr_list$open_br$close_br]/;
    my $quoted_pair = qq&lt;$esc&gt;.qq&lt;[^$nonASCII]&gt;;
    my $atom_char   = qq/[^($space)&lt;&gt;\@,;:\&quot;.$esc$open_br$close_br$ctrl$nonASCII]/;# &quot;
    my $atom        = qq&lt;$atom_char+(?!$atom_char)&gt;;
    my $quoted_str  = qq&lt;\&quot;$qtext*(?:$quoted_pair$qtext*)*\&quot;&gt;; # &quot;
    my $word        = qq&lt;(?:$atom|$quoted_str)&gt;;
    my $domain_ref  = $atom;
    my $domain_lit  = qq&lt;$open_br(?:$dtext|$quoted_pair)*$close_br&gt;;
    my $sub_domain  = qq&lt;(?:$domain_ref|$domain_lit)&gt;;
    my $domain      = qq&lt;$sub_domain(?:$period$sub_domain)*&gt;;
    my $local_part  = qq&lt;$word(?:$word|$period)*&gt;; # This part is modified
    $Addr_spec_re   = qr&lt;$local_part\@$domain&gt;;
</pre>
<p>If you read the code from bottom to top, it is quite readable. And, you can even see the one violation of RFC822 that Tatsuhiko Miyagawa deliberately put into Email::Valid::Loose to allow periods. Look for the &quot;|\.&quot; in the upper regexp to see that same deviation.</p>
<p>One could certainly argue that the top regexp could be re-written more legibly with &quot;m//x&quot; and comments. But the bottom version is self-documenting and, for example, doesn't repeat &quot;\x80-\xff&quot; 18 times. Furthermore, it's much easier to compare the second version against the source BNF grammar in RFC 822 to judge whether the implementation is sound even before running tests.</p> <h2>CONFIGURATION</h2>
<p>This policy allows regexps up to &quot;N&quot; characters long, where &quot;N&quot; defaults to 60. You can override this to set it to a different number with the &quot;max_characters&quot; setting. To do this, put entries in a <i>.perlcriticrc</i> file like this:</p>

<pre>    [RegularExpressions::ProhibitComplexRegexes]
    max_characters = 40
</pre> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
