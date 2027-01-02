---
title: "FFI::C::Util(3)"
name: "ffi-c-util"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-util/"
description: "FFI::C::Util – Utility functions for dealing with structured C data"
---

<p>FFI::C::Util – Utility functions for dealing with structured C data</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::C::Util qw( perl_to_c take );
 use FFI::C::StructDef;
 use FFI::Platypus::Memory qw( free );
 
 my $def = FFI::C::StructDef-&gt;new(
   members =&gt; [
     x =&gt; 'uint8',
     y =&gt; 'sint64',
   ],
 );
 my $inst = $def-&gt;create;
 
 # initialize members
 perl_to_c($inst, { x =&gt; 1, y =&gt; 2 });
 
 # take ownership
 my $ptr = take $inst;
 
 # since we took ownership, we are responsible for freeing the memory:
 free $ptr;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some useful utility functions for dealing with the various def instances provided by FFI::C</p> <h2>FUNCTIONS</h2> <h3>perl_to_c</h3>
<pre> perl_to_c $instance, \%values;  # for Struct/Union
 perl_to_c $instance, \@values;  # for Array
</pre>
<p>This function initializes the members of an instance.</p> <h3>c_to_perl</h3>
<pre> my $perl = c_to_perl $instance;
</pre>
<p>This function takes an instance and returns the nested members as Perl data structures.</p> <h3>owned</h3>
<pre> my $bool = owned $instance;
</pre>
<p>Returns true of the $instance owns its allocated memory. That is, it will free up the allocated memory when it falls out of scope. Reasons an instance might not be owned are:</p>
<dl> 
<dt>the instance is nested inside another object that owns the memory</dt> 
 
<dt>the instance was returned from a C function that owns the memory</dt> 
 
<dt>ownership was taken away by the &quot;take&quot; function below.</dt> 

</dl> <h3>take</h3>
<pre> my $ptr = take $instance;
</pre>
<p>This function takes ownership of the instance pointer, and returns the opaque pointer. This means a couple of things:</p>
<dl> 
<dt>$instance will not free its data automatically</dt> 
<dd>You should call &quot;free&quot; on it manually to free the memory it is using.</dd> 
<dt>$instance cannot be used anymore</dt> 
<dd>So don't try to get/set any of its members, or pass it into a function.</dd>
</dl>
<p>The returned pointer can be cast into something else or passed into a function that takes an &quot;opaque&quot; argument.</p> <h3>addressof</h3>
<p>[version 0.11]</p>

<pre> my $ptr = addressof $instance;
</pre>
<p>This function returns the address (as an &quot;opaque&quot; type) of the instance object. This is similar to &quot;take&quot; above in that it gets you the address of the object, but doesn't take ownership of it, so care needs to be taken when using $ptr that the object is still allocated.</p> <h3>set_array_count</h3>
<pre> set_array_count $inst, $count;
</pre>
<p>This function sets the element count on a variable array returned from C (where normally there is no way to know from just the return value). If you try to set a count on a non-array or a fixed sized array an exception will be thrown.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::C</dt> 
 
<dt>FFI::C::Array</dt> 
 
<dt>FFI::C::ArrayDef</dt> 
 
<dt>FFI::C::Def</dt> 
 
<dt>FFI::C::File</dt> 
 
<dt>FFI::C::PosixFile</dt> 
 
<dt>FFI::C::Struct</dt> 
 
<dt>FFI::C::StructDef</dt> 
 
<dt>FFI::C::Union</dt> 
 
<dt>FFI::C::UnionDef</dt> 
 
<dt>FFI::C::Util</dt> 
 
<dt>FFI::Platypus::Record</dt> 

</dl> <h2>AUTHOR</h2>
<p>Graham Ollis &lt;plicease@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
