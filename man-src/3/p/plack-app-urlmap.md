---
title: "Plack::App::URLMap(3)"
name: "plack-app-urlmap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-urlmap/"
description: "Plack::App::URLMap – Map multiple apps in different paths"
---

<p>Plack::App::URLMap – Map multiple apps in different paths</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::App::URLMap;
  my $app1 = sub { ... };
  my $app2 = sub { ... };
  my $app3 = sub { ... };
  my $urlmap = Plack::App::URLMap-&gt;new;
  $urlmap-&gt;map("/" =&gt; $app1);
  $urlmap-&gt;map("/foo" =&gt; $app2);
  $urlmap-&gt;map("http://bar.example.com/" =&gt; $app3);
  my $app = $urlmap-&gt;to_app;</code></pre><h2>DESCRIPTION</h2>
<p>Plack::App::URLMap is a PSGI application that can dispatch multiple applications based on URL path and host names (a.k.a &quot;virtual hosting&quot;) and takes care of rewriting &quot;SCRIPT_NAME&quot; and &quot;PATH_INFO&quot; (See &quot;HOW THIS WORKS&quot; for details). This module is inspired by Ruby's Rack::URLMap.</p> <h2>METHODS</h2>
<dl> 
<dt>map</dt> 
<dd> <pre>  $urlmap-&gt;map(&quot;/foo&quot; =&gt; $app);
  $urlmap-&gt;map(&quot;http://bar.example.com/&quot; =&gt; $another_app);
    </pre> <p>Maps URL path or an absolute URL to a PSGI application. The match order is sorted by host name length and then path length (longest strings first).</p> <p>URL paths need to match from the beginning and should match completely until the path separator (or the end of the path). For example, if you register the path &quot;/foo&quot;, it <i>will</i> match with the request &quot;/foo&quot;, &quot;/foo/&quot; or &quot;/foo/bar&quot; but it <i>won't</i> match with &quot;/foox&quot;.</p> <p>Mapping URLs with host names is also possible, and in that case the URL mapping works like a virtual host.</p> <p>Mappings will nest. If $app is already mapped to &quot;/baz&quot; it will match a request for &quot;/foo/baz&quot; but not &quot;/foo&quot;. See &quot;HOW THIS WORKS&quot; for more details.</p> </dd> 
<dt>mount</dt> 
<dd>Alias for &quot;map&quot;.</dd> 
<dt>to_app</dt> 
<dd> <pre>  my $handler = $urlmap-&gt;to_app;
    </pre> <p>Returns the PSGI application code reference. Note that the Plack::App::URLMap object is callable (by overloading the code dereference), so returning the object itself as a PSGI application should also work.</p> </dd>
</dl> <h2>PERFORMANCE</h2>
<p>If you &quot;map&quot; (or &quot;mount&quot; with Plack::Builder) N applications, Plack::App::URLMap will need to at most iterate through N paths to match incoming requests.</p>
<p>It is a good idea to use &quot;map&quot; only for a known, limited amount of applications, since mounting hundreds of applications could affect runtime request performance.</p> <h2>DEBUGGING</h2>
<p>You can set the environment variable &quot;PLACK_URLMAP_DEBUG&quot; to see how this application matches with the incoming request host names and paths.</p> <h2>HOW THIS WORKS</h2>
<p>This application works by <i>fixing</i> &quot;SCRIPT_NAME&quot; and &quot;PATH_INFO&quot; before dispatching the incoming request to the relocated applications.</p>
<p>Say you have a Wiki application that takes &quot;/index&quot; and &quot;/page/*&quot; and makes a PSGI application $wiki_app out of it, using one of supported web frameworks, you can put the whole application under &quot;/wiki&quot; by:</p>

<pre>  # MyWikiApp looks at PATH_INFO and handles /index and /page/*
  my $wiki_app = sub { MyWikiApp-&gt;run(@_) };
  
  use Plack::App::URLMap;
  my $app = Plack::App::URLMap-&gt;new;
  $app-&gt;mount(&quot;/wiki&quot; =&gt; $wiki_app);
</pre>
<p>When a request comes in with &quot;PATH_INFO&quot; set to &quot;/wiki/page/foo&quot;, the URLMap application $app strips the &quot;/wiki&quot; part from &quot;PATH_INFO&quot; and <b>appends</b> that to &quot;SCRIPT_NAME&quot;.</p>
<p>That way, if the $app is mounted under the root (i.e. &quot;SCRIPT_NAME&quot; is &quot;&quot;) with standalone web servers like Starman, &quot;SCRIPT_NAME&quot; is now locally set to &quot;/wiki&quot; and &quot;PATH_INFO&quot; is changed to &quot;/page/foo&quot; when $wiki_app gets called.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::Builder</p>
