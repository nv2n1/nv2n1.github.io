---
title: "Bread::Board::Manual::Concepts::Advanced(3)"
name: "bread-board-manual-concepts-advanced"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-manual-concepts-advanced/"
description: "Bread::Board::Manual::Concepts::Advanced – An overview of some of the more advanced Bread::Board concepts"
---

<p>Bread::Board::Manual::Concepts::Advanced – An overview of some of the more advanced Bread::Board concepts</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>INTRODUCTION</h2>
<p>In the Bread::Board::Manual::Concepts document we attempted to explain the conceptual foundations of Bread::Board. In that we exposed you to the idea of a container and a service and showed how they could be used. In that document we built a hierarchical container which organized different sets of services into what could be seen as subsystems within an overall application. While this alone has plenty of value, you might be asking yourself, what about re-use? Bread::Board already encourages decoupled object design by removing the need to manually wire your application components together, but what about re-using Bread::Board components themselves?</p>
<p>This document will illustrate some of the more advanced concepts in Bread::Board with the specific focus on re-use and extension.</p> <h2>ADVANCED CONCEPTS</h2>
<p>NOTE: This is just a quick sketch of these docs, more to come in the next few releases, for now I need to get this one out the door.</p> <h3>Subclassing</h3>
<p>Bread::Board was built from the very start to be an open system and to allow for the subclassing of all its internal components.</p>
<p>Here is a simple example of extending Bread::Board::Container to build a container specific to your application.</p>

<pre>  package My::Application::Container;
  use Moose;
  use Bread::Board;
  extends 'Bread::Board::Container';
  has 'log_file_name' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'Str',
      default =&gt; 'logfile.log',
  );
  sub BUILD {
      my $self = shift;
      container $self =&gt; as {
          service 'log_file' =&gt; $self-&gt;log_file_name;
          service 'logger' =&gt; (
              class        =&gt; 'My::FileLogger',
              lifecycle    =&gt; 'Singleton',
              dependencies =&gt; {
                  log_file =&gt; depends_on('log_file'),
              }
          );
          service 'application' =&gt; (
              class        =&gt; 'My::Application',
              dependencies =&gt; {
                  logger =&gt; depends_on('logger'),
              }
          );
      };
  }
</pre>
<p>Then you can simply create an instance of the container and instantiate an instance of the application.</p>

<pre>  my $c = My::Application::Container-&gt;new(
      name          =&gt; 'MyLoggingContainer',
      log_file_name =&gt; 'other_logfile.log'
  );
  my $app = $c-&gt;resolve( service =&gt; 'application');
</pre>
<p>It should be noted that when calling the constructor of a subclass of Bread::Board::Container, you must pass the &quot;name&quot; attribute as a parameter. Additionally you could use the &quot;+name&quot; syntax in the subclass itself like so:</p>

<pre>  has '+name' =&gt; ( default =&gt; 'MyLoggingContainer' );
</pre>
<p>which will remove the requirement in the constructor unless you choose to override it.</p>
<p>It is also possible to extend/specialize a Bread::Board::Service type to customize it for your needs.</p>
<p>More to come later.</p> <h3>Parameterized Containers</h3>
<p>Extending containers is just one form of re-use, just like extending a class in plain old OOP. But Bread::Board also provides another means of re-use, and that is parameterized containers.</p>
<p>If you are familiar with functors in Standard ML or O'Caml then this might look familiar to you. A parameterized container is basically a container which expects another container (or containers) as an argument and produces a third container as the result.</p>
<p>Lets take a simple example here of a Logger object which logs to a database.</p>

<pre>  my $db_logger = container 'DatabaseLogger' =&gt; [ 'DBConnInfo' ] =&gt; as {
      service 'handle' =&gt; (
          class        =&gt; 'My::Database::Logger',
          dependencies =&gt; {
              dsn      =&gt; depends_on('DBConnInfo/dsn'),
              username =&gt; depends_on('DBConnInfo/username'),
              password =&gt; depends_on('DBConnInfo/password'),
          }
      );
  };
</pre>
<p>It is parameterized with a &quot;DBConnInfo&quot; container which has three services, a &quot;dsn&quot;, a &quot;username&quot; and a &quot;password&quot;. Now let's create a simple container which fulfills these requirements.</p>

<pre>  my $db_conn_info = container 'DatabaseConnection' =&gt; as {
      service 'dsn'      =&gt; 'dbi:mysql:foo';
      service 'username' =&gt; 'bar';
      service 'password' =&gt; '***';
  };
</pre>
<p>The above container fulfills the bare minimum, but this could have just as easily have been a much more complex container which also had a service for a DBIx::Class schema, or a KiokuDB directory object. As long as the container provided the three required services, that was all that the &quot;DatabaseLogger&quot; parameterized container required.</p>
<p>Now, a parameterized container is not a usable container, you must create an instance of it. That is as simple as calling the &quot;create&quot; method, like so.</p>

<pre>  my $my_db_logger = $db_logger-&gt;create(
      DBConnInfo =&gt; $db_conn_info
  );
</pre>
<p>After which you can use it just like any other Bread::Board container would be used.</p>

<pre>  my $log_handle = $my_db_logger-&gt;resolve(
      service =&gt; 'handle'
  );
</pre>
<p>Parameterized containers can also be nested, here is an example of an Application container that expects a Logger.</p>

<pre>  my $app = container 'Application' =&gt; [ 'Logger' ] =&gt; as {
      service 'app' =&gt; (
          class        =&gt; 'My::Application',
          dependencies =&gt; {
              log_handle =&gt; depends_on('Logger/handle')
          }
      );
  };
</pre>
<p>And here we instantiate an instance of our Application container using the DatabaseLogger.</p>

<pre>  my $db_app = $app-&gt;create(
      Logger =&gt; $db_logger-&gt;create(
          DBConnInfo =&gt; $db_conn_info
      )
  );
</pre>
<p>And of course, since the Logger is a parameter we could just as easily pass in a simpler screen logger for a test environment or something. Here is what that would look like.</p>

<pre>  my $simple_logger = container 'SimpleLogger' =&gt; as {
      service 'handle' =&gt; (
          class =&gt; 'My::Simple::Logger'
      );
  };
  my $simple_app = $app-&gt;create(
      Logger =&gt; $simple_logger
  );
</pre>
<p>Parameterized containers provide a useful and powerful means of re-use and abstraction, making it easy to create flexible containers to model your applications subsystems.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
