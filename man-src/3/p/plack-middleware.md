---
title: "Plack::Middleware(3)"
name: "plack-middleware"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware/"
description: "Plack::Middleware – Base class for easy-to-use PSGI middleware"
---

<p>Plack::Middleware – Base class for easy-to-use PSGI middleware</p> <h2>SYNOPSIS</h2>
<pre><code>  package Plack::Middleware::Foo;
  use parent qw( Plack::Middleware );
  sub call {
      my($self, $env) = @_;
      # Do something with $env
      # $self-&gt;app is the original app
      my $res = $self-&gt;app-&gt;($env);
      # Do something with $res
      return $res;
  }
  # then in app.psgi
  use Plack::Builder;
  my $app = sub { ... } # as usual
  builder {
      enable "Plack::Middleware::Foo";
      enable "Plack::Middleware::Bar", %options;
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware is a utility base class to write PSGI middleware. All you have to do is to inherit from Plack::Middleware and then implement the callback &quot;call&quot; method (or the &quot;to_app&quot; method that would return the PSGI code reference) to do the actual work. You can use &quot;$self-&gt;app&quot; to call the original (wrapped) application.</p>
<p>Your middleware object is created at the PSGI application compile time and is persistent during the web server life cycle (unless it is a non-persistent environment such as CGI), so you should never set or cache per-request data like $env in your middleware object. See also &quot;OBJECT LIFECYCLE&quot; in Plack::Component.</p>
<p>See Plack::Builder how to actually enable middleware in your <i>.psgi</i> application file using the DSL. If you do not like our builder DSL, you can also use the &quot;wrap&quot; method to wrap your application with a middleware:</p>

<pre>  use Plack::Middleware::Foo;
  my $app = sub { ... };
  $app = Plack::Middleware::Foo-&gt;wrap($app, %options);
  $app = Plack::Middleware::Bar-&gt;wrap($app, %options);
</pre> <h2>RESPONSE CALLBACK</h2>
<p>The typical middleware is written like this:</p>

<pre>  package Plack::Middleware::Something;
  use parent qw(Plack::Middleware);
  sub call {
      my($self, $env) = @_;
      # pre-processing $env
      my $res = $self-&gt;app-&gt;($env);
      # post-processing $res
      return $res;
  }
</pre>
<p>The tricky thing about post-processing the response is that it could either be an immediate 3 element array ref, or a code reference that implements the delayed (streaming) interface.</p>
<p>Dealing with these two types of response in each piece of middleware is pointless, so you're recommended to use the &quot;response_cb&quot; wrapper function in Plack::Util when implementing a post processing middleware.</p>

<pre>  sub call {
      my($self, $env) = @_;
      # pre-processing $env
      my $res = $self-&gt;app-&gt;($env);
      return Plack::Util::response_cb($res, sub {
          my $res = shift;
          # do something with $res;
      });
  }
</pre>
<p>The callback function gets a response as an array reference, and you can update the reference to implement the post-processing. In the normal case, this arrayref will have three elements (as described by the PSGI spec), but will have only two elements when using a $writer as described below.</p>

<pre>  package Plack::Middleware::Always500;
  use parent qw(Plack::Middleware);
  use Plack::Util;
  sub call {
      my($self, $env) = @_;
      my $res  = $self-&gt;app-&gt;($env);
      return Plack::Util::response_cb($res, sub {
          my $res = shift;
          $res-&gt;[0] = 500;
          return;
      });
  }
</pre>
<p>In this example, the callback gets the $res and updates its first element (status code) to 500. Using &quot;response_cb&quot; makes sure that this works with the delayed response too.</p>
<p>You're not required (and not recommended either) to return a new array reference - they will be simply ignored. You're suggested to explicitly return, unless you fiddle with the content filter callback (see below).</p>
<p>Similarly, note that you have to keep the $res reference when you swap the entire response.</p>

<pre>  Plack::Util::response_cb($res, sub {
      my $res = shift;
      $res = [ $new_status, $new_headers, $new_body ]; # THIS DOES NOT WORK
      return;
  });
</pre>
<p>This does not work, since assigning a new anonymous array to $res doesn't update the original PSGI response value. You should instead do:</p>

<pre>  Plack::Util::response_cb($res, sub {
      my $res = shift;
      @$res = ($new_status, $new_headers, $new_body); # THIS WORKS
      return;
  });
</pre>
<p>The third element of the response array ref is a body, and it could be either an arrayref or IO::Handle-ish object. The application could also make use of the $writer object if &quot;psgi.streaming&quot; is in effect, and in this case, the third element will not exist (&quot;@$res == 2&quot;). Dealing with these variants is again really painful, and &quot;response_cb&quot; can take care of that too, by allowing you to return a content filter as a code reference.</p>

<pre>  # replace all &quot;Foo&quot; in content body with &quot;Bar&quot;
  Plack::Util::response_cb($res, sub {
      my $res = shift;
      return sub {
          my $chunk = shift;
          return unless defined $chunk;
          $chunk =~ s/Foo/Bar/g;
          return $chunk;
      }
  });
</pre>
<p>The callback takes one argument $chunk and your callback is expected to return the updated chunk. If the given $chunk is undef, it means the stream has reached the end, so your callback should also return undef, or return the final chunk and return undef when called next time.</p> <h2>SEE ALSO</h2>
<p>Plack Plack::Builder Plack::Component</p>
