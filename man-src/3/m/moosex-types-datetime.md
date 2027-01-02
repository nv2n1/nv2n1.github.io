---
title: "MooseX::Types::DateTime(3)"
name: "moosex-types-datetime"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-datetime/"
description: "MooseX::Types::DateTime – DateTime related constraints and coercions for Moose"
---

<p>MooseX::Types::DateTime – DateTime related constraints and coercions for Moose</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<p>Export Example:</p><pre><code>    use MooseX::Types::DateTime qw(TimeZone);
    has time_zone =&gt; (
        isa =&gt; TimeZone,
        is =&gt; "rw",
        coerce =&gt; 1,
    );
    Class-&gt;new( time_zone =&gt; "Africa/Timbuktu" );</code></pre><h2>DESCRIPTION</h2>
<p>This module packages several Moose::Util::TypeConstraints with coercions, designed to work with the DateTime suite of objects.</p>
<p>Namespaced Example:</p>

<pre>    use MooseX::Types::DateTime;
    has time_zone =&gt; (
        isa =&gt; 'DateTime::TimeZone',
        is =&gt; &quot;rw&quot;,
        coerce =&gt; 1,
    );
    Class-&gt;new( time_zone =&gt; &quot;Africa/Timbuktu&quot; );
</pre> <h2>CONSTRAINTS</h2>
<dl> 
<dt>DateTime</dt> 
<dd>A class type for DateTime.</dd>
</dl> <dl> 
<dt>from &quot;Num&quot;</dt> 
<dd>Uses &quot;from_epoch&quot; in DateTime. Floating values will be used for sub-second precision, see DateTime for details.</dd> 
<dt>from &quot;HashRef&quot;</dt> 
<dd>Calls &quot;new&quot; in DateTime with the hash entries as arguments.</dd>
</dl> 
<dl> 
<dt>Duration</dt> 
<dd>A class type for DateTime::Duration</dd>
</dl> <dl> 
<dt>from &quot;Num&quot;</dt> 
<dd>Uses &quot;new&quot; in DateTime::Duration and passes the number as the &quot;seconds&quot; argument. <p>Note that due to leap seconds, DST changes etc this may not do what you expect. For instance passing in 86400 is not always equivalent to one day, although there are that many seconds in a day. See &quot;How Date Math is Done&quot; in DateTime for more details.</p> </dd> 
<dt>from &quot;HashRef&quot;</dt> 
<dd>Calls &quot;new&quot; in DateTime::Duration with the hash entries as arguments.</dd>
</dl> 
<dl> 
<dt>DateTime::Locale</dt> 
<dd>A class type for DateTime::Locale::root with the name DateTime::Locale.</dd>
</dl> <dl> 
<dt>from &quot;Str&quot;</dt> 
<dd>The string is treated as a language tag (e.g. &quot;en&quot; or &quot;he_IL&quot;) and given to &quot;load&quot; in DateTime::Locale.</dd> 
<dt>from Locale::Maktext</dt> 
<dd>The &quot;Locale::Maketext/language_tag&quot; attribute will be used with &quot;load&quot; in DateTime::Locale.</dd> 
<dt>DateTime::TimeZone</dt> 
<dd>A class type for DateTime::TimeZone.</dd>
</dl> <dl> 
<dt>from &quot;Str&quot;</dt> 
<dd>Treated as a time zone name or offset. See &quot;USAGE&quot; in DateTime::TimeZone for more details on the allowed values. <p>Delegates to &quot;new&quot; in DateTime::TimeZone with the string as the &quot;name&quot; argument.</p> </dd>
</dl>   <h2>SEE ALSO</h2>
<p>MooseX::Types::DateTime::MoreCoercions</p>
<p>DateTime, DateTimeX::Easy</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/MooseX-Types-DateTime&gt; and a star in GitHub &lt;https://github.com/moose/MooseX-Types-DateTime&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-DateTime&gt; (or bug-MooseX-Types-DateTime@rt.cpan.org &lt;mailto:bug-MooseX-Types-DateTime@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>John Napiorkowski &lt;jjnapiork@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by יובל קוג'מן (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
