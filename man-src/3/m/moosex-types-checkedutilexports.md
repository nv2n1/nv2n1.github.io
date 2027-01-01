---
title: "MooseX::Types::CheckedUtilExports(3)"
name: "moosex-types-checkedutilexports"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-checkedutilexports/"
description: "MooseX::Types::CheckedUtilExports – Wrap Moose::Util::TypeConstraints to be safer for MooseX::Types"
---

<p>MooseX::Types::CheckedUtilExports – Wrap Moose::Util::TypeConstraints to be safer for MooseX::Types</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>DESCRIPTION</h2>
<p>Prevents errors like:</p>

<pre>    subtype Foo =&gt;
    ...
</pre>
<p>Which should be written as:</p>

<pre>    subtype Foo,
    ...
</pre>
<p>When using MooseX::Types. Exported by that module.</p>
<p>Exports checked versions of the following subs:</p>
<p>&quot;type&quot; &quot;subtype&quot; &quot;maybe_type&quot; &quot;duck_type&quot; &quot;enum&quot; &quot;coerce&quot; &quot;from&quot; &quot;as&quot;</p>
<p>While &quot;class_type&quot; and &quot;role_type&quot; will also register the type in the library.</p>
<p>From Moose::Util::TypeConstraints. See that module for syntax.</p> <h2>SEE ALSO</h2>
<p>MooseX::Types</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types&gt; (or bug-MooseX-Types@rt.cpan.org &lt;mailto:bug-MooseX-Types@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Robert &quot;phaylon&quot; Sedlacek &lt;rs@474.at&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Robert &quot;phaylon&quot; Sedlacek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
