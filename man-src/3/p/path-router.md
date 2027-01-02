---
title: "Path::Router(3)"
name: "path-router"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-router/"
description: "Path::Router – A tool for routing paths"
---

<p>Path::Router – A tool for routing paths</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code>  my $router = Path::Router-&gt;new;
  $router-&gt;add_route('blog' =&gt; (
      defaults =&gt; {
          controller =&gt; 'blog',
          action     =&gt; 'index',
      },
      # you can provide a fixed "target"
      # for a match as well, this can be
      # anything you want it to be ...
      target =&gt; My::App-&gt;get_controller('blog')-&gt;get_action('index')
  ));
  $router-&gt;add_route('blog/:year/:month/:day' =&gt; (
      defaults =&gt; {
          controller =&gt; 'blog',
          action     =&gt; 'show_date',
      },
      # validate with ...
      validations =&gt; {
          # ... raw-Regexp refs
          year       =&gt; qr/\d{4}/,
          # ... custom Moose types you created
          month      =&gt; 'NumericMonth',
          # ... Moose anon-subtypes created inline
          day        =&gt; subtype('Int' =&gt; where { $_ &lt;= 31 }),
      }
  ));
  $router-&gt;add_route('blog/:action/?:id' =&gt; (
      defaults =&gt; {
          controller =&gt; 'blog',
      },
      validations =&gt; {
          action  =&gt; qr/\D+/,
          id      =&gt; 'Int',  # also use plain Moose types too
      }
  ));
  # even include other routers
  $router-&gt;include_router( 'polls/' =&gt; $another_router );
  # ... in your dispatcher
  # returns a Path::Router::Route::Match object
  my $match = $router-&gt;match('/blog/edit/15');
  # ... in your code
  my $uri = $router-&gt;uri_for(
      controller =&gt; 'blog',
      action     =&gt; 'show_date',
      year       =&gt; 2006,
      month      =&gt; 10,
      day        =&gt; 5,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a way of deconstructing paths into parameters suitable for dispatching on. It also provides the inverse in that it will take a list of parameters, and construct an appropriate uri for it.</p> <h3>Reversable</h3>
<p>This module places a high degree of importance on reversability. The value produced by a path match can be passed back in and you will get the same path you originally put in. The result of this is that it removes ambiguity and therefore reduces the number of possible mis-routings.</p> <h3>Verifyable</h3>
<p>This module also provides additional tools you can use to test and verify the integrity of your router. These include:</p>
<ul> <li>An interactive shell in which you can test various paths and see the match it will return, and also test the reversability of that match.</li> <li>A Test::Path::Router module which can be used in your applications test suite to easily verify the integrity of your paths.</li>
</ul> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
 
<dt><b>add_route ($path, ?%options)</b></dt> 
<dd>Adds a new route to the <i>end</i> of the routes list.</dd> 
<dt><b>insert_route ($path, </b><b>%options</b><b>)</b></dt> 
<dd>Adds a new route to the routes list. You may specify an &quot;at&quot; parameter, which would indicate the position where you want to insert your newly created route. The &quot;at&quot; parameter is the &quot;index&quot; position in the list, so it starts at 0. <p>Examples:</p>  <pre>    # You have more than three paths, insert a new route at
    # the 4th item
    $router-&gt;insert_route($path =&gt; (
        at =&gt; 3, %options
    ));
    # If you have less items than the index, then it's the same as
    # as add_route -- it's just appended to the end of the list
    $router-&gt;insert_route($path =&gt; (
        at =&gt; 1_000_000, %options
    ));
    # If you want to prepend, omit &quot;at&quot;, or specify 0
    $router-&gt;insert_Route($path =&gt; (
        at =&gt; 0, %options
    ));
    </pre> </dd> 
<dt><b>include_router ( </b><b>$path</b><b>, </b><b>$other_router</b><b> )</b></dt> 
<dd>These extracts all the route from $other_router and includes them into the invocant router and prepends $path to all their paths. <p>It should be noted that this does <b>not</b> do any kind of redispatch to the $other_router, it actually extracts all the paths from $other_router and inserts them into the invocant router. This means any changes to $other_router after inclusion will not be reflected in the invocant.</p> </dd> 
<dt><b>routes</b></dt> 
 
<dt><b>match ($path)</b></dt> 
<dd>Return a Path::Router::Route::Match object for the first route that matches the given $path, or &quot;undef&quot; if no routes match.</dd> 
<dt><b>uri_for (%path_descriptor)</b></dt> 
<dd>Find the path that, when passed to &quot;$router-&gt;match&quot;, would produce the given arguments. Returns the path without any leading &quot;/&quot;. Returns &quot;undef&quot; if no routes match.</dd> 
<dt><b>route_class ($classname)</b></dt> 
<dd>The class to use for routes. Defaults to Path::Router::Route.</dd> 
<dt><b>meta</b></dt> 

</dl> <h2>DEBUGGING</h2>
<p>You can turn on the verbose debug logging with the &quot;PATH_ROUTER_DEBUG&quot; environment variable.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2011 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
