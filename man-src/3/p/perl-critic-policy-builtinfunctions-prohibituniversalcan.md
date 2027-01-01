---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitUniversalCan(3)"
name: "perl-critic-policy-builtinfunctions-prohibituniversalcan"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibituniversalcan/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitUniversalCan – Write \"eval { $foo->can($name) }\" instead of \"UNIVERSAL::can($foo, $name)\"."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitUniversalCan – Write &quot;eval { $foo-&gt;can($name) }&quot; instead of &quot;UNIVERSAL::can($foo, $name)&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<pre>    print UNIVERSAL::can($obj, 'Foo::Bar') ? 'yes' : 'no';  #not ok
    print eval { $obj-&gt;can('Foo::Bar') } ? 'yes' : 'no';    #ok
</pre>
<p>As of Perl 5.9.3, the use of UNIVERSAL::can as a function has been deprecated and the method form is preferred instead. Formerly, the functional form was recommended because it gave valid results even when the object was &quot;undef&quot; or an unblessed scalar. However, the functional form makes it impossible for packages to override can(), a technique which is crucial for implementing mock objects and some facades.</p>
<p>See UNIVERSAL::can for a more thorough discussion of this topic.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitUniversalIsa</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2023 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
