---
title: "MooseX::Types::Common::String(3)"
name: "moosex-types-common-string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-common-string/"
description: "MooseX::Types::Common::String – Commonly used string types"
---

<p>MooseX::Types::Common::String – Commonly used string types</p> <h2>VERSION</h2>
<p>version 0.001015</p> <h2>SYNOPSIS</h2>
<pre><code>    use MooseX::Types::Common::String qw/SimpleStr/;
    has short_str =&gt; (is =&gt; 'rw', isa =&gt; SimpleStr);
    ...
    #this will fail
    $object-&gt;short_str("string\nwith\nbreaks");</code></pre><h2>DESCRIPTION</h2>
<p>A set of commonly-used string type constraints that do not ship with Moose by default.</p>
<ul> <li>&quot;SimpleStr&quot; <p>A &quot;Str&quot; with no new-line characters and length &lt;= 255.</p> </li> <li>&quot;NonEmptySimpleStr&quot; <p>A &quot;SimpleStr&quot; with length &gt; 0.</p> </li> <li>&quot;LowerCaseSimpleStr&quot; <p>A &quot;NonEmptySimpleStr&quot; with no uppercase characters. A coercion exists via &quot;lc&quot; from &quot;NonEmptySimpleStr&quot;.</p> </li> <li>&quot;UpperCaseSimpleStr&quot; <p>A &quot;NonEmptySimpleStr&quot; with no lowercase characters. A coercion exists via &quot;uc&quot; from &quot;NonEmptySimpleStr&quot;.</p> </li> <li>&quot;Password&quot; <p>A &quot;NonEmptySimpleStr&quot; with length &gt; 3.</p> </li> <li>&quot;StrongPassword&quot; <p>A &quot;NonEmptySimpleStr&quot; with length &gt; 7 containing at least one non-alpha character.</p> </li> <li>&quot;NonEmptyStr&quot; <p>A &quot;Str&quot; with length &gt; 0.</p> </li> <li>&quot;LowerCaseStr&quot; <p>A &quot;Str&quot; with length &gt; 0 and no uppercase characters. A coercion exists via &quot;lc&quot; from &quot;NonEmptyStr&quot;.</p> </li> <li>&quot;UpperCaseStr&quot; <p>A &quot;Str&quot; with length &gt; 0 and no lowercase characters. A coercion exists via &quot;uc&quot; from &quot;NonEmptyStr&quot;.</p> </li> <li>&quot;NumericCode&quot; <p>A &quot;Str&quot; with no new-line characters that consists of only Numeric characters. Examples include, Social Security Numbers, Personal Identification Numbers, Postal Codes, HTTP Status Codes, etc. Supports attempting to coerce from a string that has punctuation or whitespaces in it ( e.g credit card number 4111-1111-1111-1111 ).</p> </li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Types::Common::Numeric</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-Common&gt; (or bug-MooseX-Types-Common@rt.cpan.org &lt;mailto:bug-MooseX-Types-Common@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Matt S Trout - mst (at) shadowcat.co.uk (&lt;https://www.shadowcat.co.uk/&gt;)</li> <li>K. James Cheetham &lt;jamie@shadowcat.co.uk&gt;</li> <li>Guillermo Roditi &lt;groditi@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Matt S Trout - mst (at) shadowcat.co.uk (&lt;https://www.shadowcat.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
