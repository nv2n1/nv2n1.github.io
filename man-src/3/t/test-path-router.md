---
title: "Test::Path::Router(3)"
name: "test-path-router"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-path-router/"
description: "Test::Path::Router – A testing module for testing routes"
---

<p>Test::Path::Router – A testing module for testing routes</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More plan =&gt; 1;
  use Test::Path::Router;
  my $router = Path::Router-&gt;new;
  # ... define some routes
  path_ok($router, 'admin/remove_user/56', '... this is a valid path');
  path_is($router,
      'admin/edit_user/5',
      {
          controller =&gt; 'admin',
          action     =&gt; 'edit_user',
          id         =&gt; 5,
      },
  '... the path and mapping match');
  mapping_ok($router, {
      controller =&gt; 'admin',
      action     =&gt; 'edit_user',
      id         =&gt; 5,
  }, '... this maps to a valid path');
  mapping_is($router,
      {
          controller =&gt; 'admin',
          action     =&gt; 'edit_user',
          id         =&gt; 5,
      },
      'admin/edit_user/5',
  '... the mapping and path match');
  routes_ok($router, {
      'admin' =&gt; {
          controller =&gt; 'admin',
          action     =&gt; 'index',
      },
      'admin/add_user' =&gt; {
          controller =&gt; 'admin',
          action     =&gt; 'add_user',
      },
      'admin/edit_user/5' =&gt; {
          controller =&gt; 'admin',
          action     =&gt; 'edit_user',
          id         =&gt; 5,
      }
  },
  "... our routes are valid");</code></pre><h2>DESCRIPTION</h2>
<p>This module helps in testing out your path routes, to make sure they are valid.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>path_ok ($router, </b><b>$path</b><b>, ?$message)</b></dt> 
 
<dt><b>path_not_ok ($router, </b><b>$path</b><b>, ?$message)</b></dt> 
 
<dt><b>path_is ($router, </b><b>$path</b><b>, </b><b>$mapping</b><b>, ?$message)</b></dt> 
 
<dt><b>mapping_ok ($router, </b><b>$mapping</b><b>, ?$message)</b></dt> 
 
<dt><b>mapping_not_ok ($router, </b><b>$mapping</b><b>, ?$message)</b></dt> 
 
<dt><b>mapping_is ($router, </b><b>$mapping</b><b>, </b><b>$path</b><b>, ?$message)</b></dt> 
 
<dt><b>routes_ok ($router, \%test_routes, ?$message)</b></dt> 
<dd>This test function will accept a set of %test_routes which will get checked against your $router instance. This will check to be sure that all paths in %test_routes procude the expected mappings, and that all mappings also produce the expected paths. It basically assures you that your paths are roundtrippable, so that you can be confident in them.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2011 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
