---
title: "Catalyst::Exception::Interface(3)"
name: "catalyst-exception-interface"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-exception-interface/"
description: "Catalyst::Exception::Interface – Role defining the interface for Catalyst exceptions"
---

<p>Catalyst::Exception::Interface – Role defining the interface for Catalyst exceptions</p> <h2>SYNOPSIS</h2>
<pre><code>   package My::Catalyst::Like::Exception;
   use Moose;
   use namespace::clean -except =&gt; 'meta';
   with 'Catalyst::Exception::Interface';
   # This comprises the required interface.
   sub as_string { 'the exception text for stringification' }
   sub throw { shift; die @_ }
   sub rethrow { shift; die @_ }</code></pre><h2>DESCRIPTION</h2>
<p>This is a role for the required interface for Catalyst exceptions.</p>
<p>It ensures that all exceptions follow the expected interface, and adds overloading for stringification when composed onto a class.</p> <h2>REQUIRED METHODS</h2> <h3>as_string</h3> <h3>throw</h3> <h3>rethrow</h3> <h2>METHODS</h2> <h3>meta</h3>
<p>Provided by Moose</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Catalyst</dt> 
 
<dt>Catalyst::Exception</dt> 

</dl> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
