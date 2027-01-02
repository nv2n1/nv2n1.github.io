---
title: "Bread::Board::Manual::Example::LogDispatch(3)"
name: "bread-board-manual-example-logdispatch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-manual-example-logdispatch/"
description: "Bread::Board::Manual::Example::LogDispatch – An example of composing a dynamic Log::Dispatch object."
---

<p>Bread::Board::Manual::Example::LogDispatch – An example of composing a dynamic Log::Dispatch object.</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  my $c = container 'Logging' =&gt; as {
      service 'Logger' =&gt; (
          block =&gt; sub {
              my $s       = shift;
              my $c       = $s-&gt;parent;
              my $outputs = $c-&gt;get_sub_container('Outputs');
              my $log     = Log::Dispatch-&gt;new;
              foreach my $name ( $outputs-&gt;get_service_list ) {
                  $log-&gt;add(
                      $outputs-&gt;get_service( $name )-&gt;get
                  );
              }
              $log;
          }
      );
      container 'Outputs' =&gt; as {
          service 'File' =&gt; (
              block =&gt; sub {
                  Log::Dispatch::File-&gt;new(
                      name      =&gt; 'file',
                      min_level =&gt; 'debug',
                      filename  =&gt; 'logfile'
                  )
              }
          );
          service 'Screen' =&gt; (
              block =&gt; sub {
                  Log::Dispatch::Screen-&gt;new(
                      name      =&gt; 'screen',
                      min_level =&gt; 'warning',
                  )
              }
          );
      };
  };
  my $logger = $c-&gt;resolve( service =&gt; 'Logging/Logger' );</code></pre><h2>DESCRIPTION</h2>
<p>This example was inspired by a discussion I had with Jay Shirley. He wanted to know an easy way to have a dynamic list of output types for his Log::Dispatch object.</p>
<p>Often with Bread::Board you will be wiring up components that are of a fixed type and set, but this is not always the case. It is in these cases when you can simply use the Bread::Board objects themselves to fetch your dependencies.</p>
<p>The value passed into the block of a BlockInjection service is the service itself. Calling the &quot;parent&quot; method on that service will give you the container that service is in. From there you can introspect the other containers and services any which way you want to.</p>
<p>This example can be made even more dynamic if you build the 'Logging' component as a parameterized container whose parameter is the 'Outputs' container. Here is what that would look like.</p>

<pre>  my $logging = container 'Logging' =&gt; [ 'Outputs' ] =&gt; as {
      service 'Logger' =&gt; (
          block =&gt; sub {
              my $s       = shift;
              my $c       = $s-&gt;parent;
              my $outputs = $c-&gt;get_sub_container('Outputs');
              my $log     = Log::Dispatch-&gt;new;
              foreach my $name ( $outputs-&gt;get_service_list ) {
                  $log-&gt;add(
                      $outputs-&gt;get_service( $name )-&gt;get
                  );
              }
              $log;
          }
      );
  };
  my $outputs = container 'Outputs' =&gt; as {
      service 'File' =&gt; (
          block =&gt; sub {
              Log::Dispatch::File-&gt;new(
                  name      =&gt; 'file',
                  min_level =&gt; 'debug',
                  filename  =&gt; 'logfile'
              )
          }
      );
      service 'Screen' =&gt; (
          block =&gt; sub {
              Log::Dispatch::Screen-&gt;new(
                  name      =&gt; 'screen',
                  min_level =&gt; 'warning',
              )
          }
      );
  };
  my $c  = $logging-&gt;create( Outputs =&gt; $outputs );
  my $ld = $c-&gt;resolve( service =&gt; 'Logging/Logger' );
</pre>
<p>This example illustrates how when a parameterized container is instantiated, the parameters become sub-containers of the resulting container. This makes it just as easy to fetch the 'Outputs' container and use it inside the 'Logger' service.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
