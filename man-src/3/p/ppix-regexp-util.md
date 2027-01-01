---
title: "PPIx::Regexp::Util(3)"
name: "ppix-regexp-util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-util/"
description: "PPIx::Regexp::Util – Utility functions for PPIx::Regexp;"
---

<p>PPIx::Regexp::Util – Utility functions for PPIx::Regexp;</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Util qw{ __instance };
     .
     .
     .
 __instance( $foo, 'Bar' )
     or die '$foo is not a Bar';</code></pre><h2>DESCRIPTION</h2>
<p>This module contains utility functions for PPIx::Regexp which it is convenient to centralize.</p>
<p>Double-underscore subroutines are <b>private</b> to the &quot;PPIx-Regexp&quot; package. Their documentation is provided for the author's convenience only, and they are subject to change without notice. <i>Caveat user.</i></p>
<p>This module exports nothing by default.</p> <h2>SUBROUTINES</h2>
<p>This module can export the following subroutines:</p> <h3>is_ppi_regexp_element</h3>
<pre> is_ppi_regexp_element( $elem )
   and print &quot;$elem is a regexp of some sort\n&quot;;
</pre>
<p>This subroutine is public and supported.</p>
<p>This subroutine takes as its argument a PPI::Element. It returns a true value if the argument represents a regular expression of some sort, and a false value otherwise.</p> <h3>__instance</h3>
<pre> __instance( $foo, 'Bar' )
     and print '$foo isa Bar', &quot;\n&quot;;
</pre>
<p>This subroutine is <b>private</b> to the &quot;PPIx-Regexp&quot; package.</p>
<p>This subroutine returns true if its first argument is an instance of the class specified by its second argument. Unlike &quot;UNIVERSAL::isa&quot;, the result is always false unless the first argument is a reference.</p> <h3>__is_ppi_regexp_element</h3>
<pre> __is_ppi_regexp_element( $elem )
   and print &quot;$elem is a regexp of some sort\n&quot;;
</pre>
<p>This subroutine is <b>private</b> to the &quot;PPIx-Regexp&quot; package.</p>
<p>This is a synonym for <b>is_ppi_regexp_element()</b>, and is deprecated in favor of it. If called, it will complain via Carp::cluck() and then &quot;goto &amp;is_ppi_regexp_element&quot;.</p> <h3>__merge_perl_requirements</h3>
<p>This subroutine is <b>private</b> to the &quot;PPIx-Regexp&quot; package.</p>
<p>This subroutine merges perl requirements as returned by the various &quot;__perl_requirements()&quot; methods.</p> <h3>__ns_can</h3>
<p>This subroutine is <b>private</b> to the &quot;PPIx-Regexp&quot; package.</p>
<p>This method is analogous to can(), but returns a reference to the code only if it is actually implemented by the invoking name space.</p> <h3>__post_rebless_error</h3>
<p>This method is <b>private</b> to the &quot;PPIx-Regexp&quot; package. The intended use is to alias it to &quot;__PPIX_ELEM__post_reblessing()&quot;.</p>
<p>It takes arguments as name/value pairs. Argument &quot;{error}&quot; is the error message; if it is omitted you get a warning with stack trace. Argument &quot;{explanation}&quot; defaults to &quot;{error}&quot;.</p>
<p>It returns the number of errors to add to the parse.</p> <h3>raw_width</h3>
<p>This public method returns the minimum and maximum width matched by the element before taking into account such details as what the element actually is and how it is quantified.</p>
<p>This implementation is appropriate to things that match exactly one character -- i.e. it returns &quot;( 1, 1 )&quot;.</p> <h3>__to_ordinal_en</h3>
<p>This subroutine is <b>private</b> to the &quot;PPIx-Regexp&quot; package.</p>
<p>This subroutine takes as its argument an integer and returns a string representing its ordinal in English. For example</p>

<pre> say __to_ordinal_en( 17 );
 # 17th
</pre> <h3>width</h3>
<pre> my ( $min_wid, $max_wid ) = $self-&gt;width();
</pre>
<p>This public method (well, mixin) returns the minimum and maximum width of the text matched by the element.</p>
<p>Elements which import this method must also implement a raw_width() method which returns the unquantified width of the element.</p> <h2>EXPORT TAGS</h2>
<p>The following export tags are defined by this module. All are private to the &quot;PPIx-Regexp&quot; package unless otherwise documented.</p> <h3>all</h3>
<p>This tag exports everything exportable by this module.</p> <h3>width_one</h3>
<p>This tag is appropriate to an element which, when unquantified, matches exactly one character. It exports raw_width() and width().</p> <h2>SEE ALSO</h2>
<p>Params::Util, which I recommend, but in the case of &quot;PPIx::Regexp&quot; I did not want to introduce a dependency on an XS module when all I really wanted was the function of that module's _INSTANCE() subroutine.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
