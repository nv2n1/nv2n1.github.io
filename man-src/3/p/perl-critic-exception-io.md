---
title: "Perl::Critic::Exception::IO(3)"
name: "perl-critic-exception-io"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-exception-io/"
description: "Perl::Critic::Exception::IO – A problem with input or output."
---

<p>Perl::Critic::Exception::IO – A problem with input or output.</p> <h2>DESCRIPTION</h2>
<p>The outside world can do nasty things to your poor, innocent code.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>METHODS</h2>
<dl> 
<dt>file_name()</dt> 
<dd>Returns the name of the file that the problem was found with, if available.</dd> 
<dt>errno()</dt> 
<dd>The value of $ERRNO/$! at the time the problem was found.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Elliot Shank</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
