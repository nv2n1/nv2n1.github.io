---
title: "Plack::Session::Store::Cache(3)"
name: "plack-session-store-cache"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session-store-cache/"
description: "Plack::Session::Store::Cache – Cache session store"
---

<p>Plack::Session::Store::Cache – Cache session store</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::Session::Store::Cache;
  use CHI;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable 'Session',
          store =&gt; Plack::Session::Store::Cache-&gt;new(
              cache =&gt; CHI-&gt;new(driver =&gt; 'FastMmap')
          );
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This will persist session data using any module which implements the Cache interface. This offers a lot of flexibility due to the many excellent Cache, Cache::Cache and CHI drivers available.</p>
<p>This is a subclass of Plack::Session::Store and implements its full interface.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ( </b><b>%params</b><b> )</b></dt> 
<dd>The constructor expects the <i>cache</i> param to be an object instance which has the <i>get</i>, <i>set</i>, and <i>remove</i> methods, it will throw an exception if that is not the case.</dd> 
<dt><b>cache</b></dt> 
<dd>A simple accessor for the cache handle.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Masahiro Chiba</p>
