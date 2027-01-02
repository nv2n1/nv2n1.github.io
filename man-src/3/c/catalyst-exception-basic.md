---
title: "Catalyst::Exception::Basic(3)"
name: "catalyst-exception-basic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-exception-basic/"
description: "Catalyst::Exception::Basic – Basic Catalyst Exception Role"
---

<p>Catalyst::Exception::Basic – Basic Catalyst Exception Role</p> <h2>SYNOPSIS</h2>
<pre><code>   package My::Exception;
   use Moose;
   use namespace::clean -except =&gt; 'meta';
   with 'Catalyst::Exception::Basic';
   # Elsewhere..
   My::Exception-&gt;throw( qq/Fatal exception/ );</code></pre><p>See also Catalyst and Catalyst::Exception.</p><h2>DESCRIPTION</h2>
<p>This is the basic Catalyst Exception role which implements all of Catalyst::Exception::Interface.</p> <h2>ATTRIBUTES</h2> <h3>message</h3>
<p>Holds the exception message.</p> <h2>METHODS</h2> <h3>as_string</h3>
<p>Stringifies the exception's message attribute. Called when the object is stringified by overloading.</p> <h3>throw( $message )</h3> <h3>throw( message =&gt; $message )</h3> <h3>throw( error =&gt; $error )</h3>
<p>Throws a fatal exception.</p> <h3>rethrow( $exception )</h3>
<p>Rethrows a caught exception.</p> <h3>meta</h3>
<p>Provided by Moose</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
