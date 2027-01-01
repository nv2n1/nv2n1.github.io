---
title: "Perl::Critic::Exception::Fatal(3)"
name: "perl-critic-exception-fatal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-exception-fatal/"
description: "Perl::Critic::Exception::Fatal – A problem that should cause Perl::Critic to stop running."
---

<p>Perl::Critic::Exception::Fatal – A problem that should cause Perl::Critic to stop running.</p> <h2>DESCRIPTION</h2>
<p>Something went wrong and processing should not continue. You should never specifically look for this exception or one of its subclasses.</p>
<p>Note: the constructor invokes &quot;show_trace&quot; in Exception::Class to force stack-traces to be included in the standard stringification.</p>
<p>This is an abstract class. It should never be instantiated.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>METHODS</h2>
<dl> 
<dt>full_message()</dt> 
<dd>Overrides &quot;full_message&quot; in Exception::Class to include extra information.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
