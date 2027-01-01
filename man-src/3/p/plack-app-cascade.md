---
title: "Plack::App::Cascade(3)"
name: "plack-app-cascade"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-cascade/"
description: "Plack::App::Cascade – Cascadable compound application"
---

<p>Plack::App::Cascade – Cascadable compound application</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::App::Cascade;
  use Plack::App::URLMap;
  use Plack::App::File;
  # Serve static files from multiple search paths
  my $cascade = Plack::App::Cascade-&gt;new;
  $cascade-&gt;add( Plack::App::File-&gt;new(root =&gt; "/www/example.com/foo")-&gt;to_app );
  $cascade-&gt;add( Plack::App::File-&gt;new(root =&gt; "/www/example.com/bar")-&gt;to_app );
  my $app = Plack::App::URLMap-&gt;new;
  $app-&gt;map("/static", $cascade);
  $app-&gt;to_app;</code></pre><h2>DESCRIPTION</h2>
<p>Plack::App::Cascade is a Plack middleware component that compounds several apps and tries them to return the first response that is not 404.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  $app = Plack::App::Cascade-&gt;new(apps =&gt; [ $app1, $app2 ]);
    </pre> <p>Creates a new Cascade application.</p> </dd> 
<dt>add</dt> 
<dd> <pre>  $app-&gt;add($app1);
  $app-&gt;add($app2, $app3);
    </pre> <p>Appends a new application to the list of apps to try. You can pass the multiple apps to the one &quot;add&quot; call.</p> </dd> 
<dt>catch</dt> 
<dd> <pre>  $app-&gt;catch([ 403, 404 ]);
    </pre> <p>Sets which error codes to catch and process onwards. Defaults to 404.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::App::URLMap Rack::Cascade</p>
