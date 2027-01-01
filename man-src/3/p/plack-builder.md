---
title: "Plack::Builder(3)"
name: "plack-builder"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-builder/"
description: "Plack::Builder – OO and DSL to enable Plack Middlewares"
---

<p>Plack::Builder – OO and DSL to enable Plack Middlewares</p> <h2>SYNOPSIS</h2>
<pre><code>  # in .psgi
  use Plack::Builder;
  my $app = sub { ... };
  builder {
      enable "Deflater";
      enable "Session", store =&gt; "File";
      enable "Debug", panels =&gt; [ qw(DBITrace Memory Timer) ];
      enable "+My::Plack::Middleware";
      $app;
  };
  # use URLMap
  builder {
      mount "/foo" =&gt; builder {
          enable "Foo";
          $app;
      };
      mount "/bar" =&gt; $app2;
      mount "http://example.com/" =&gt; builder { $app3 };
  };
  # using OO interface
  my $builder = Plack::Builder-&gt;new;
  $builder-&gt;add_middleware('Foo', opt =&gt; 1);
  $builder-&gt;add_middleware('Bar');
  $builder-&gt;wrap($app);</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Builder gives you a quick domain specific language (DSL) to wrap your application with Plack::Middleware subclasses. The middleware you're trying to use should use Plack::Middleware as a base class to use this DSL, inspired by Rack::Builder.</p>
<p>Whenever you call &quot;enable&quot; on any middleware, the middleware app is pushed to the stack inside the builder, and then reversed when it actually creates a wrapped application handler. &quot;Plack::Middleware::&quot; is added as a prefix by default. So:</p>

<pre>  builder {
      enable &quot;Foo&quot;;
      enable &quot;Bar&quot;, opt =&gt; &quot;val&quot;;
      $app;
  };
</pre>
<p>is syntactically equal to:</p>

<pre>  $app = Plack::Middleware::Bar-&gt;wrap($app, opt =&gt; &quot;val&quot;);
  $app = Plack::Middleware::Foo-&gt;wrap($app);
</pre>
<p>In other words, you're supposed to &quot;enable&quot; middleware from outer to inner.</p> <h2>INLINE MIDDLEWARE</h2>
<p>Plack::Builder allows you to code middleware inline using a nested code reference.</p>
<p>If the first argument to &quot;enable&quot; is a code reference, it will be passed an $app and should return another code reference which is a PSGI application that consumes $env at runtime. So:</p>

<pre>  builder {
      enable sub {
          my $app = shift;
          sub {
              my $env = shift;
              # do preprocessing
              my $res = $app-&gt;($env);
              # do postprocessing
              return $res;
          };
      };
      $app;
  };
</pre>
<p>is equal to:</p>

<pre>  my $mw = sub {
      my $app = shift;
      sub { my $env = shift; $app-&gt;($env) };
  };
  $app = $mw-&gt;($app);
</pre> <h2>URLMap support</h2>
<p>Plack::Builder has a native support for Plack::App::URLMap via the &quot;mount&quot; method.</p>

<pre>  use Plack::Builder;
  my $app = builder {
      mount &quot;/foo&quot; =&gt; $app1;
      mount &quot;/bar&quot; =&gt; builder {
          enable &quot;Foo&quot;;
          $app2;
      };
  };
</pre>
<p>See Plack::App::URLMap's &quot;map&quot; method to see what they mean. With &quot;builder&quot; you can't use &quot;map&quot; as a DSL, for the obvious reason :)</p>
<p><b>NOTE</b>: Once you use &quot;mount&quot; in your builder code, you have to use &quot;mount&quot; for all the paths, including the root path (&quot;/&quot;). You can't have the default app in the last line of &quot;builder&quot; like:</p>

<pre>  my $app = sub {
      my $env = shift;
      ...
  };
  builder {
      mount &quot;/foo&quot; =&gt; sub { ... };
      $app; # THIS DOESN'T WORK
  };
</pre>
<p>You'll get warnings saying that your mount configuration will be ignored. Instead you should use &quot;mount &quot;/&quot; =&gt; ...&quot; in the last line to set the default fallback app.</p>

<pre>  builder {
      mount &quot;/foo&quot; =&gt; sub { ... };
      mount &quot;/&quot; =&gt; $app;
  }
</pre>
<p>Note that the &quot;builder&quot; DSL returns a whole new PSGI application, which means</p>
<ul> <li>&quot;builder { ... }&quot; should normally be the last statement of a &quot;.psgi&quot; file, because the return value of &quot;builder&quot; is the application that is actually executed.</li> <li>You can nest your &quot;builder&quot; blocks, mixed with &quot;mount&quot; statements (see &quot;URLMap support&quot; above):  <pre>  builder {
      mount &quot;/foo&quot; =&gt; builder {
          mount &quot;/bar&quot; =&gt; $app;
      }
  }
    </pre> <p>will locate the $app under &quot;/foo/bar&quot;, since the inner &quot;builder&quot; block puts it under &quot;/bar&quot; and it results in a new PSGI application which is located under &quot;/foo&quot; because of the outer &quot;builder&quot; block.</p> </li>
</ul> <h2>CONDITIONAL MIDDLEWARE SUPPORT</h2>
<p>You can use &quot;enable_if&quot; to conditionally enable middleware based on the runtime environment.</p>

<pre>  builder {
      enable_if { $_[0]-&gt;{REMOTE_ADDR} eq '127.0.0.1' } 'StackTrace', force =&gt; 1;
      $app;
  };
</pre>
<p>See Plack::Middleware::Conditional for details.</p> <h2>OBJECT ORIENTED INTERFACE</h2>
<p>Object oriented interface supports the same functionality with the DSL version in a clearer interface, probably with more typing required.</p>

<pre>  # With mount
  my $builder = Plack::Builder-&gt;new;
  $builder-&gt;add_middleware('Foo', opt =&gt; 1);
  $builder-&gt;mount('/foo' =&gt; $foo_app);
  $builder-&gt;mount('/' =&gt; $root_app);
  $builder-&gt;to_app;
  # Nested builders. Equivalent to:
  # builder {
  #     mount '/foo' =&gt; builder {
  #         enable 'Foo';
  #         $app;
  #     };
  #     mount '/' =&gt; $app2;
  # };
  my $builder_out = Plack::Builder-&gt;new;
  my $builder_in  = Plack::Builder-&gt;new;
  $builder_in-&gt;add_middleware('Foo');
  $builder_out-&gt;mount(&quot;/foo&quot; =&gt; $builder_in-&gt;wrap($app));
  $builder_out-&gt;mount(&quot;/&quot; =&gt; $app2);
  $builder_out-&gt;to_app;
  # conditional. You can also directly use Plack::Middleware::Conditional
  my $builder = Plack::Builder-&gt;new;
  $builder-&gt;add_middleware_if(sub { $_[0]-&gt;{REMOTE_ADDR} eq '127.0.0.1' }, 'StackTrace');
  $builder-&gt;wrap($app);
</pre> <h2>SEE ALSO</h2>
<p>Plack::Middleware Plack::App::URLMap Plack::Middleware::Conditional</p>
