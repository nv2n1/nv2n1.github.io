---
title: "Lingua::EN::Number::IsOrdinal(3)"
name: "lingua-en-number-isordinal"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-number-isordinal/"
description: "Lingua::EN::Number::IsOrdinal – detect if English number is ordinal or cardinal"
---

<p>Lingua::EN::Number::IsOrdinal – detect if English number is ordinal or cardinal</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::EN::Number::IsOrdinal 'is_ordinal';
    ok is_ordinal('first');
    ok !is_ordinal('one');
    ok is_ordinal('2nd');
    ok !is_ordinal('2');</code></pre><h2>DESCRIPTION</h2>
<p>This module will tell you if a number, either in words or as digits, is a cardinal or ordinal number &lt;http://www.ego4u.com/en/cram-up/vocabulary/numbers/ordinal&gt;.</p>
<p>This is useful if you e.g. want to distinguish these types of numbers found with Lingua::EN::FindNumber and take different actions.</p> <h2>FUNCTIONS</h2> <h3>is_ordinal</h3>
<p>Takes a number as English words or digits (with or without ordinal suffix) and returns 1 for ordinal numbers and &quot;undef&quot; for cardinal numbers.</p>
<p>Checks that the whole parameter is a number using Lingua::EN::FindNumber or a regex in the case of digits, and if it isn't will throw a &quot;not a number&quot; exception.</p>
<p>This function can be optionally imported.</p> <h2>METHODS</h2> <h3>_is_ordinal</h3>
<p>Method version of &quot;is_ordinal&quot;, this is where the function is actually implemented. Can be overloaded in a subclass.</p> <h3>_is_number</h3>
<p>Returns 1 if the passed in string is a word-number as detected by Lingua::EN::FindNumber or is a cardinal or ordinal number made of digits and (for ordinal numbers) a suffix. Otherwise returns &quot;undef&quot;. Can be overloaded in a subclass.</p> <h2>SEE ALSO</h2>
<ul> <li>Lingua::EN::FindNumber</li> <li>Lingua::EN::Words2Nums</li> <li>Lingua::EN::Inflect::Phrase</li>
</ul> <h2>AUTHOR</h2>
<p>Rafael Kitover &lt;rkitover@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2013-2015 by Rafael Kitover</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
