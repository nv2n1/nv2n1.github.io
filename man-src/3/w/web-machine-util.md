---
title: "Web::Machine::Util(3)"
name: "web-machine-util"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-machine-util/"
description: "Web::Machine::Util – General Utility module"
---

<p>Web::Machine::Util – General Utility module</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use Web::Machine::Util;</code></pre><h2>DESCRIPTION</h2>
<p>This is just a basic utility module used internally by Web::Machine. There are no real user serviceable parts in here.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;first&quot;</dt> 
<dd>This is imported from List::Util and passed on here for export.</dd> 
<dt>&quot;pair_key&quot;</dt> 
 
<dt>&quot;pair_value&quot;</dt> 
<dd>These two functions are used for fetching the key and value out of a pair in the Web::Machine internals. We represent a pair simply as a HASH ref with one key.</dd> 
<dt>inflate_headers( $request )</dt> 
<dd>This will call &quot;inflate&quot; on an instance of HTTP::Headers::ActionPack.</dd> 
<dt>create_header( @args )</dt> 
<dd>This will call &quot;create&quot; on an instance of HTTP::Headers::ActionPack.</dd> 
<dt>&quot;create_date( $date_string | $time_peice )&quot;</dt> 
<dd>Given either a $date_string or an instance of Time::Piece, this will inflate it into a HTTP::Headers::ActionPack::DateHeader object, suitable for use in the FSM.</dd> 
<dt>&quot;bind_path( $path_spec, $path )&quot;</dt> 
<dd>Given a $path_spec (described below) and a $path, this will either bind the path to the spec and return and array of bound values, or it will return nothing. Returning nothing indicates that no match was found. Additionally, if this function is called in scalar context, and there is only one match, it will return that item. Otherwise it will return the array as normal. This all makes it easy to use the following idiom:  <pre>  if ( my $id = bind_path( '/:id', $request-&gt;path_info ) ) {
      # handle the case with an ID here
  }
  else {
      # handle other cases here
  }
    </pre> <p>The $path_spec follows a pretty standard convention. Literal path parts must match corresponding literal. Variable path parts are prefixed by a colon and are captured for returning later, if a question mark (?) prefixes the colon, that element will be considered optional. And lastly the &quot;splat&quot; operator (&quot;*&quot;) is supported and causes all the rest of the path segments to be returned. Below are a few examples of this:</p>  <pre>  spec                  path             result
  ------------------------------------------------------------
  /test/:foo/:bar       /test/1/2        ( 1, 2 )
  /test/:foo/:bar       /test/1/         undef #failure-case
  /test/*               /test/1/2/3      ( 1, 2, 3 )
  /user/:id/:action     /user/1/edit     ( 1, 'edit' )
  /?:id                 /201             ( 201 )
  /?:id                 /                ( )
    </pre> <p>This function is kept deliberately simple and it is expected that the user will use &quot;my&quot; in the array form to assign multiple variables, like this:</p>  <pre>  my ( $foo, $bar ) = bind_path( '/test/:foo/:bar', $path );
    </pre> <p>In the future we might add a &quot;bind_path_hash&quot; function which captures the variable names as well, but to be honest, if you feel you need that, you likely want one of the many excellent path dispatching modules available on CPAN.</p> <p><b>NOTE:</b> Some care should be taken when using path specs in which the only things are either optional parameters (prefixed with &quot;?:&quot;) or the &quot;splat&quot; operator (&quot;*&quot;) as they can return empty arrays, which in certain contexts can look like match failure. In these cases you can test the match in scalar context to verify, a match failure will be &quot;undef&quot; whereas a match success (in which nothing was matched) will return 0 (indicating an array with zero size).</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>bugs may be submitted through &lt;https://github.com/houseabsolute/webmachine-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
