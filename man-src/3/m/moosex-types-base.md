---
title: "MooseX::Types::Base(3)"
name: "moosex-types-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-base/"
description: "MooseX::Types::Base – Type library base class"
---

<p>MooseX::Types::Base – Type library base class</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>DESCRIPTION</h2>
<p>You normally won't need to interact with this class by yourself. It is merely a collection of functionality that type libraries need to interact with moose and the rest of the MooseX::Types module.</p> <h2>METHODS</h2> <h3>import</h3>
<p>Provides the import mechanism for your library. See &quot;LIBRARY USAGE&quot; in MooseX::Types for syntax details on this.</p> <h3>get_type</h3>
<p>This returns a type from the library's store by its name.</p> <h3>type_names</h3>
<p>Returns a list of all known types by their name.</p> <h3>add_type</h3>
<p>Adds a new type to the library.</p> <h3>has_type</h3>
<p>Returns true or false depending on if this library knows a type by that name.</p> <h3>type_storage</h3>
<p>Returns the library's type storage hash reference. You shouldn't use this method directly unless you know what you are doing. It is not an internal method because overriding it makes virtual libraries very easy.</p> <h3>registered_class_types</h3>
<p>Returns the class types registered within this library. Don't use directly.</p> <h3>register_class_type</h3>
<p>Register a &quot;class_type&quot; for use in this library by class name.</p> <h3>get_registered_class_type</h3>
<p>Get a &quot;class_type&quot; registered in this library by name.</p> <h3>registered_role_types</h3>
<p>Returns the role types registered within this library. Don't use directly.</p> <h3>register_role_type</h3>
<p>Register a &quot;role_type&quot; for use in this library by role name.</p> <h3>get_registered_role_type</h3>
<p>Get a &quot;role_type&quot; registered in this library by role name.</p> <h2>SEE ALSO</h2>
<p>MooseX::Types::Moose</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types&gt; (or bug-MooseX-Types@rt.cpan.org &lt;mailto:bug-MooseX-Types@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Robert &quot;phaylon&quot; Sedlacek &lt;rs@474.at&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Robert &quot;phaylon&quot; Sedlacek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
