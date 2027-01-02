---
title: "Plack::Middleware::Debug(3)"
name: "plack-middleware-debug"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-debug/"
description: "Plack::Middleware::Debug – display information about the current request/response"
---

<p>Plack::Middleware::Debug – display information about the current request/response</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "Debug";</code></pre><h2>DESCRIPTION</h2>
<p>The debug middleware offers a configurable set of panels that displays information about the current request and response. The information is generated only for responses with a status of 200 (&quot;OK&quot;) and a &quot;Content-Type&quot; that contains &quot;text/html&quot; or &quot;application/xhtml+xml&quot; and is embedded in the HTML that is sent back to the browser.</p>
<p>Note that the code is injected <b>directly before the closing tag</b> (&quot;&lt;/body&gt;&quot;) so if there is no such tag, the debug panel will not be injected at all.</p>
<p>To enable the middleware, just use Plack::Builder as usual in your &quot;.psgi&quot; file:</p>

<pre>    use Plack::Builder;
    builder {
        enable 'Debug', panels =&gt; [ qw(DBITrace Memory Timer) ];
        $app;
    };
</pre>
<p>The &quot;Debug&quot; middleware takes an optional &quot;panels&quot; argument whose value is expected to be a reference to an array of panel specifications. If given, only those panels will be enabled. If you don't pass a &quot;panels&quot; argument, the default list of panels - &quot;Environment&quot;, &quot;Response&quot;, &quot;Timer&quot;, &quot;Memory&quot;, &quot;Session&quot; and &quot;DBITrace&quot; - will be enabled, each with their default settings, and automatically disabled if their target modules or middleware components are not loaded.</p>
<p>Each panel specification can take one of three forms:</p>
<dl> 
<dt>A string</dt> 
<dd>This is interpreted as the base name of a panel in the &quot;Plack::Middeware::Debug::&quot; namespace, unless preceded by &quot;+&quot;, in which case it's interpreted as an absolute name similar to how Plack::Builder handles such names, e.g. &quot;+My::Plack::Middleware::Debug::Something&quot;. <p>The panel class is loaded and a panel object is created with its default settings.</p> </dd> 
<dt>An array reference</dt> 
<dd>If you need to pass arguments to the panel object as it is created, you may use this form (But see below). <p>The first element of the array reference has to be the panel base name. The remaining elements are key/value pairs to be passed to the panel.</p> <p>For example:</p>  <pre>    builder {
        enable 'Debug', panels =&gt;
          [ qw(Environment Response Timer Memory),
            [ 'DBITrace', level =&gt; 2 ]
          ];
        $app;
    };
    </pre> <p>Because each panel is a middleware component, you can write this way as well:</p>  <pre>    builder {
        enable 'Debug'; # load defaults
        enable 'Debug::DBITrace', level =&gt; 2;
        $app;
    };
    </pre> <p>Note that the &quot;&lt;enable 'Debug'&quot;&gt; line should come before other Debug panels because of the order middleware components are executed.</p> </dd> 
<dt>Custom middleware</dt> 
<dd>You can also pass a Panel middleware component. This might be useful if you have custom debug panels in your framework or web application.</dd>
</dl> <h2>HOW TO WRITE YOUR OWN DEBUG PANEL</h2>
<p>The &quot;Debug&quot; middleware is designed to be easily extensible. You might want to write a custom debug panel for your framework or for your web application. Each debug panel is also a Plack middleware component and is easy to write one.</p>
<p>Let's look at the anatomy of the &quot;Timer&quot; debug panel. Here is the code from that panel:</p>

<pre>  package Plack::Middleware::Debug::Timer;
  use Time::HiRes;
  use parent qw(Plack::Middleware::Debug::Base);
  sub run {
      my($self, $env, $panel) = @_;
      my $start = [ Time::HiRes::gettimeofday ];
      return sub {
          my $res = shift;
          my $end = [ Time::HiRes::gettimeofday ];
          my $elapsed = sprintf '%.6f s', Time::HiRes::tv_interval $start, $end;
          $panel-&gt;nav_subtitle($elapsed);
          $panel-&gt;content(
              $self-&gt;render_list_pairs(
                  [ Start  =&gt; $self-&gt;format_time($start),
                    End    =&gt; $self-&gt;format_time($end),
                    Elapsed =&gt; $elapsed ],
              ),
          );
      };
  }
  sub format_time { ... }
</pre>
<p>To write a new debug panel, place it in the &quot;Plack::Middleware::Debug::&quot; namespace. In our example, the &quot;Timer&quot; panel lives in the &quot;Plack::Middleware::Debug::Timer&quot; package.</p>
<p>The only thing your panel should do is to subclass Plack::Middleware::Debug::Base. This does most of the things a middleware component should do as a Plack middleware, so you only need to override &quot;run&quot; method to profile and create the panel content.</p>

<pre>  sub run {
      my($self, $env, $panel) = @_;
      # Do something before the application runs
      return sub {
          my $res = shift;
          # Do something after the application returns
      };
  }
</pre>
<p>You can create as many lexical variables as you need and reference that in the returned callback as a closure, and update the content of of the $panel which is Plack::Middleware::Debug::Panel object.</p>
<p>In our &quot;Timer&quot; example we want to list three key/value pairs: the start time, the end time and the elapsed time. We use the &quot;render_list_pairs()&quot; method to place the pairs in the order we want. There is also a &quot;render_hash()&quot; and &quot;render_lines()&quot; method, to render a hash keys and values, as well as just text lines (e.g. log messages).</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>INSTALLATION</h2>
<p>See perlmodinstall for information and options on installing Perl modules.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this module is available from the Comprehensive Perl Archive Network (CPAN). Visit &lt;http://www.perl.com/CPAN/&gt; to find a CPAN site near you. Or see &lt;http://search.cpan.org/dist/Plack-Middleware-Debug/&gt;.</p>
<p>The development version lives at &lt;http://github.com/miyagawa/plack-middleware-debug/&gt;. Instead of sending patches, please fork this project using the standard git and github infrastructure.</p> <h2>AUTHORS</h2>
<p>Marcel Grunauer, &quot;&lt;marcel@cpan.org&gt;&quot;</p>
<p>Tatsuhiko Miyagawa, &quot;&lt;miyagawa@bulknews.net&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 by Marcel Gruenauer</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>The debug middleware is heavily influenced (that is, adapted from) the Django Debug Toolbar - see &lt;http://github.com/robhudson/django-debug-toolbar&gt;.</p>
