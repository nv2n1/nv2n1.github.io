---
title: "Perl::Critic::Exception(3)"
name: "perl-critic-exception"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-exception/"
description: "Perl::Critic::Exception – A problem identified by Perl::Critic."
---

<p>Perl::Critic::Exception – A problem identified by Perl::Critic.</p> <h2>DESCRIPTION</h2>
<p>A base class for all problems discovered by Perl::Critic. This exists to enable differentiating exceptions from Perl::Critic code from those originating in other modules.</p>
<p>This is an abstract class. It should never be instantiated.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>METHODS</h2>
<dl> 
<dt>short_class_name()</dt> 
<dd>Retrieve the name of the class of this object with 'Perl::Critic::' stripped off.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
