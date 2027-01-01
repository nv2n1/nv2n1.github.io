---
title: "Types::Standard::Dict(3)"
name: "types-standard-dict"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-standard-dict/"
description: "Types::Standard::Dict – exporter utility and utility functions for the Dict type constraint"
---

<p>Types::Standard::Dict – exporter utility and utility functions for the Dict type constraint</p> <h2>STATUS</h2>
<p>This module is not covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This is mostly internal code, but has one public-facing function.</p> <h3>Function</h3>
<dl> 
<dt>Types::Standard::Dict::combine(@dicts)</dt> 
<dd>Creates a combined type constraint, attempting to be permissive. <p>The following two types should be equivalent:</p>  <pre>  my $type1 = Types::Standard::Dict::combine(
    Dict[ name =&gt; Str ],
    Dict[ age =&gt; Int, Slurpy[HashRef[Int]] ],
    Dict[ id =&gt; Str, name =&gt; ArrayRef, Slurpy[ArrayRef] ],
  );
  
  my $type2 = Dict[
    name =&gt; Str|ArrayRef,
    age =&gt; Int,
    id =&gt; Str,
    Slurpy[ HashRef[Int] | ArrayRef ],
  ];
    </pre> <p>Note that a hashref satisfying the combined type wouldn't satisfy any of the individual <b>Dict</b> constraints, nor vice versa!</p> <p>This function can be exported:</p>  <pre>  use Types::Standard -types;
  use Types::Standard::Dict combine =&gt; { -as =&gt; 'combine_dicts' };
  
  my $type1 = combine_dicts(
    Dict[ name =&gt; Str ],
    Dict[ age =&gt; Int, Slurpy[HashRef[Int]] ],
    Dict[ id =&gt; Str, name =&gt; ArrayRef, Slurpy[ArrayRef] ],
  );
    </pre> </dd>
</dl> <h3>Exports</h3>
<p>Types::Standard::Dict can be used experimentally as an exporter.</p>

<pre>  use Types::Standard 'Str';
  use Types::Standard::Dict Credentials =&gt; { of =&gt; [
    username =&gt; Str,
    password =&gt; Str,
  ] };
</pre>
<p>This will export the following functions into your namespace:</p>
<dl> 
<dt>&quot;Credentials&quot;</dt> 
 
<dt>is_Credentials( $value )</dt> 
 
<dt>assert_Credentials( $value )</dt> 
 
<dt>to_Credentials( $value )</dt> 

</dl>
<p>Multiple types can be exported at once:</p>

<pre>  use Types::Standard -types;
  
  use Types::Standard::Dict (
    Credentials =&gt; { of =&gt; [
      username =&gt; Str,
      password =&gt; Str,
    ] },
    Headers =&gt; { of =&gt; [
      'Content-Type' =&gt; Optional[Str],
      'Accept'       =&gt; Optional[Str],
      'User-Agent'   =&gt; Optional[Str],
    ] },
  );
  
  # Exporting this separately so it can use the types defined by
  # the first export.
  use Types::Standard::Dict (
    HttpRequestData =&gt; { of =&gt; [
      credentials =&gt; Credentials,
      headers     =&gt; Headers,
      url         =&gt; Str,
      method      =&gt; Enum[ qw( OPTIONS HEAD GET POST PUT DELETE PATCH ) ],
    ] },
  );
  
  assert_HttpRequestData( {
    credentials =&gt; { username =&gt; 'bob', password =&gt; 's3cr3t' },
    headers     =&gt; { 'Accept' =&gt; 'application/json' },
    url         =&gt; 'http://example.net/api/v1/stuff',
    method      =&gt; 'GET',
  } );
</pre>
<p>It's possible to further constrain the hashref using &quot;where&quot;:</p>

<pre>  use Types::Standard::Dict MyThing =&gt; { of =&gt; [ ... ], where =&gt; sub { ... } };
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Types::Standard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
