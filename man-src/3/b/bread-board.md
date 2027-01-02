---
title: "Bread::Board(3)"
name: "bread-board"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board/"
description: "Bread::Board – A solderless way to wire up your application components"
---

<p>Bread::Board – A solderless way to wire up your application components</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bread::Board;
  my $c = container 'MyApp' =&gt; as {
      service 'log_file_name' =&gt; "logfile.log";
      service 'logger' =&gt; (
          class        =&gt; 'FileLogger',
          lifecycle    =&gt; 'Singleton',
          dependencies =&gt; [ 'log_file_name' ],
      );
      container 'Database' =&gt; as {
          service 'dsn'      =&gt; "dbi:SQLite:dbname=my-app.db";
          service 'username' =&gt; "user234";
          service 'password' =&gt; "****";
          service 'dbh' =&gt; (
              block =&gt; sub {
                  my $s = shift;
                  require DBI;
                  DBI-&gt;connect(
                      $s-&gt;param('dsn'),
                      $s-&gt;param('username'),
                      $s-&gt;param('password'),
                  ) || die "Could not connect";
              },
              dependencies =&gt; [ 'dsn', 'username', 'password' ]
          );
      };
      service 'application' =&gt; (
          class        =&gt; 'MyApplication',
          dependencies =&gt; {
              logger =&gt; 'logger',
              dbh    =&gt; 'Database/dbh',
          }
      );
  };
  no Bread::Board; # removes keywords
  # get an instance of MyApplication
  # from the container
  my $app = $c-&gt;resolve( service =&gt; 'application' );
  # now user your MyApplication
  # as you normally would ...
  $app-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Bread::Board is an inversion of control framework with a focus on dependency injection and lifecycle management. It's goal is to help you write more decoupled objects and components by removing the need for you to manually wire those objects/components together.</p>
<p>Want to know more? See the Bread::Board::Manual.</p>

<pre>  +-----------------------------------------+
  |          A B C D E   F G H I J          |
  |-----------------------------------------|
  | o o |  1 o-o-o-o-o v o-o-o-o-o 1  | o o |
  | o o |  2 o-o-o-o-o   o-o-o-o-o 2  | o o |
  | o o |  3 o-o-o-o-o   o-o-o-o-o 3  | o o |
  | o o |  4 o-o-o-o-o   o-o-o-o-o 4  | o o |
  | o o |  5 o-o-o-o-o   o-o-o-o-o 5  | o o |
  |     |  6 o-o-o-o-o   o-o-o-o-o 6  |     |
  | o o |  7 o-o-o-o-o   o-o-o-o-o 7  | o o |
  | o o |  8 o-o-o-o-o   o-o-o-o-o 8  | o o |
  | o o |  9 o-o-o-o-o   o-o-o-o-o 9  | o o |
  | o o | 10 o-o-o-o-o   o-o-o-o-o 10 | o o |
  | o o | 11 o-o-o-o-o   o-o-o-o-o 11 | o o |
  |     | 12 o-o-o-o-o   o-o-o-o-o 12 |     |
  | o o | 13 o-o-o-o-o   o-o-o-o-o 13 | o o |
  | o o | 14 o-o-o-o-o   o-o-o-o-o 14 | o o |
  | o o | 15 o-o-o-o-o   o-o-o-o-o 15 | o o |
  | o o | 16 o-o-o-o-o   o-o-o-o-o 16 | o o |
  | o o | 17 o-o-o-o-o   o-o-o-o-o 17 | o o |
  |     | 18 o-o-o-o-o   o-o-o-o-o 18 |     |
  | o o | 19 o-o-o-o-o   o-o-o-o-o 19 | o o |
  | o o | 20 o-o-o-o-o   o-o-o-o-o 20 | o o |
  | o o | 21 o-o-o-o-o   o-o-o-o-o 21 | o o |
  | o o | 22 o-o-o-o-o   o-o-o-o-o 22 | o o |
  | o o | 22 o-o-o-o-o   o-o-o-o-o 22 | o o |
  |     | 23 o-o-o-o-o   o-o-o-o-o 23 |     |
  | o o | 24 o-o-o-o-o   o-o-o-o-o 24 | o o |
  | o o | 25 o-o-o-o-o   o-o-o-o-o 25 | o o |
  | o o | 26 o-o-o-o-o   o-o-o-o-o 26 | o o |
  | o o | 27 o-o-o-o-o   o-o-o-o-o 27 | o o |
  | o o | 28 o-o-o-o-o ^ o-o-o-o-o 28 | o o |
  +-----------------------------------------+
</pre>
<p>Loading this package will automatically load the rest of the packages needed by your Bread::Board configuration.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>The functions of this package provide syntactic sugar to help you build your Bread::Board configuration. You can build such a configuration by constructing the objects manually instead, but your code may be more difficult to understand.</p> <h3>&quot;container&quot;</h3>
<p><i>simple case</i></p>

<pre>  container $name, \&amp;body;
</pre>
<p>This function constructs and returns an instance of Bread::Board::Container. The (optional) &amp;body block may be used to add services or sub-containers within the newly constructed container. Usually, the block is not passed directly, but passed using the &quot;as&quot; function.</p>
<p>For example,</p>

<pre>  container 'MyWebApp' =&gt; as {
      service my_dispatcher =&gt; (
          class =&gt; 'MyWebApp::Dispatcher',
      );
  };
</pre>
<p>If $name starts with '+', and the container is being declared inside another container, then this declaration will instead extend an existing container with the name $name (without the '+').</p>
<p><i>from an instance</i></p>

<pre>  container $container_instance, \&amp;body
</pre>
<p>In many cases, subclassing Bread::Board::Container is the easiest route to getting access to this framework. You can do this and still get all the benefits of the syntactic sugar for configuring that class by passing an instance of your container subclass to &quot;container&quot;.</p>
<p>You could, for example, configure your container inside the &quot;BUILD&quot; method of your class:</p>

<pre>  package MyWebApp;
  use Moose;
  extends 'Bread::Board::Container';
  sub BUILD {
      my $self = shift;
      container $self =&gt; as {
          service dbh =&gt; ( ... );
      };
  }
</pre>
<p><i>with parameters</i></p>

<pre>  container $name, \@parameters, \&amp;body
</pre>
<p>A third way of using the &quot;container&quot; function is to build a parameterized container. These are useful as a way of providing a placeholder for parts of the configuration that may be provided later. You may not use an instance object in place of the $name in this case.</p>
<p>For more detail on how you might use parameterized containers, see &quot;Parameterized Containers&quot; in Bread::Board::Manual::Concepts::Advanced.</p> <h3>&quot;as&quot;</h3>
<pre>  as { some_code() };
</pre>
<p>This is just a replacement for the &quot;sub&quot; keyword that is easier to read when defining containers.</p> <h3>&quot;service&quot;</h3>
<pre>  service $name, $literal;
  service $name, %service_description;
</pre>
<p>Within the &quot;as&quot; blocks for your containers, you may construct services using the &quot;service&quot; function. This can construct several different kinds of services based upon how it is called.</p>
<p><i>literal services</i></p>
<p>To build a literal service (a Bread::Board::Literal object), just specify a scalar value or reference you want to use as the literal value:</p>

<pre>  # In case you need to adjust the gravitational constant of the Universe
  service gravitational_constant =&gt; 6.673E-11;
</pre>
<p><i>using injections</i></p>
<p>To build a service using one of the injection services, just fill in all the details required to use that sort of injection:</p>

<pre>  service search_service =&gt; (
      class =&gt; 'MyApp::Search',
      block =&gt; sub {
          my $s = shift;
          MyApp::Search-&gt;new($s-&gt;param('url'), $s-&gt;param('type'));
      },
      dependencies =&gt; {
          url =&gt; 'search_url',
      },
      parameters =&gt; {
          type =&gt; { isa =&gt; 'Str', default =&gt; 'text' },
      },
  );
</pre>
<p>The type of injection performed depends on the parameters used. You may use the &quot;service_class&quot; parameter to pick a specific injector class. For instance, this is useful if you need to use Bread::Board::SetterInjection or have defined a custom injection service. If you specify a &quot;block&quot;, block injection will be performed using Bread::Board::BlockInjection. If neither of these is present, constructor injection will be used with Bread::Board::ConstructorInjection (and you must provide the &quot;class&quot; option).</p>
<p><i>service dependencies</i></p>
<p>The &quot;dependencies&quot; parameter takes a hashref of dependency names mapped to Bread::Board::Dependency objects, but there are several coercions and sugar functions available to make specifying dependencies as easy as possible. The simplest case is when the names of the services you're depending on are the same as the names that the service you're defining will be accessing them with. In this case, you can just specify an arrayref of service names:</p>

<pre>  service foo =&gt; (
      dependencies =&gt; [ 'bar', 'baz' ],
      # ...
  );
</pre>
<p>If you need to use a different name, you can specify the dependencies as a hashref instead:</p>

<pre>  service foo =&gt; (
      dependencies =&gt; {
          dbh =&gt; 'foo_dbh',
      },
      # ...
  );
</pre>
<p>You can also specify parameters when depending on a parameterized service:</p>

<pre>  service foo =&gt; (
      dependencies =&gt; [
          { bar =&gt; { bar_param =&gt; 1 } },
          'baz',
      ],
      # ...
  );
</pre>
<p>Finally, services themselves can also be specified as dependencies, in which case they will just be resolved directly:</p>

<pre>  service foo =&gt; (
      dependencies =&gt; {
          dsn =&gt; Bread::Board::Literal-&gt;new(
              name  =&gt; 'dsn',
              value =&gt; 'dbi:mysql:mydb',
          ),
      },
      # ...
  );
</pre>
<p>As a special case, an arrayref of dependencies will be interpreted as a service which returns an arrayref containing the resolved values of those dependencies:</p>

<pre>  service foo =&gt; (
      dependencies =&gt; {
          # items will resolve to [ $bar_service-&gt;get, $baz_service-&gt;get ]
          items =&gt; [
              'bar',
              Bread::Board::Literal-&gt;new(name =&gt; 'baz', value =&gt; 'BAZ'),
          ],
      },
      # ...
  );
</pre>
<p><i>inheriting and extending services</i></p>
<p>If the $name starts with a '+', the service definition will instead extend an existing service with the given $name (without the '+'). This works similarly to the &quot;has '+foo'&quot; syntax in Moose. It is most useful when defining a container class where the container is built up in &quot;BUILD&quot; methods, as each class in the inheritance hierarchy can modify services defined in superclasses. The &quot;dependencies&quot; and &quot;parameters&quot; options will be merged with the existing values, rather than overridden. Note that literal services can't be extended, because there's nothing to extend. You can still override them entirely by declaring the service name without a leading '+'.</p> <h3>&quot;literal&quot;</h3>
<pre>  literal($value);
</pre>
<p>Creates an anonymous Bread::Board::Literal object with the given value.</p>

<pre>          service 'dbh' =&gt; (
              block =&gt; sub {
                  my $s = shift;
                  require DBI;
                  DBI-&gt;connect(
                      $s-&gt;param('dsn'),
                      $s-&gt;param('username'),
                      $s-&gt;param('password'),
                  ) || die &quot;Could not connect&quot;;
              },
              dependencies =&gt; {
                dsn      =&gt; literal 'dbi:SQLite:somedb',
                username =&gt; literal 'foo',
                password =&gt; literal 'password',
              },
          );
</pre> <h3>&quot;depends_on&quot;</h3>
<pre>  depends_on($service_path);
</pre>
<p>The &quot;depends_on&quot; function creates a Bread::Board::Dependency object for the named $service_path and returns it.</p> <h3>&quot;wire_names&quot;</h3>
<pre>  wire_names(@service_names);
</pre>
<p>This function is just a shortcut for passing a hash reference of dependencies into the service. It is not typically needed, since Bread::Board can usually understand what you mean - these declarations are all equivalent:</p>

<pre>  service foo =&gt; (
      class =&gt; 'Pity::TheFoo',
      dependencies =&gt; {
          foo =&gt; depends_on('foo'),
          bar =&gt; depends_on('bar'),
          baz =&gt; depends_on('baz'),
      },
  );
  service foo =&gt; (
      class =&gt; 'Pity::TheFoo',
      dependencies =&gt; wire_names(qw( foo bar baz )),
  );
  service foo =&gt; (
      class =&gt; 'Pity::TheFoo',
      dependencies =&gt; {
          foo =&gt; 'foo',
          bar =&gt; 'bar',
          baz =&gt; 'baz',
      },
  );
  service foo =&gt; (
      class =&gt; 'Pity::TheFoo',
      dependencies =&gt; [ qw(foo bar baz ) ],
  );
</pre> <h3>&quot;typemap&quot;</h3>
<pre>  typemap $type, $service;
  typemap $type, $service_path;
</pre>
<p>This creates a type mapping for the named type. Typically, it is paired with the &quot;infer&quot; call like so:</p>

<pre>  typemap 'MyApp::Model::UserAccount' =&gt; infer;
</pre>
<p>For more details on what type mapping is and how it works, see Bread::Board::Manual::Concepts::Typemap.</p> <h3>&quot;infer&quot;</h3>
<pre>  infer;
  infer(%hints);
</pre>
<p>This is used with &quot;typemap&quot; to help create the typemap inference. It can be used with no arguments to do everything automatically. However, in some cases, you may want to pass a service instance as the argument or a hash of service arguments to change how the type map works. For example, if your type needs to be constructed using a setter injection, you can use an inference similar to this:</p>

<pre>  typemap 'MyApp::Model::UserPassword' =&gt; infer(
      service_class =&gt; 'Bread::Board::SetterInjection',
  );
</pre>
<p>For more details on what type mapping is and how it works, see Bread::Board::Manual::Concepts::Typemap.</p> <h3>&quot;include&quot;</h3>
<pre>  include $file;
</pre>
<p>This is a shortcut for loading a Bread::Board configuration from another file.</p>

<pre>  include &quot;filename.pl&quot;;
</pre>
<p>The above is pretty much identical to running:</p>

<pre>  do &quot;filename.pl&quot;;
</pre>
<p>However, you might find it more readable to use &quot;include&quot;.</p> <h3>&quot;alias&quot;</h3>
<pre>  alias $service_name, $service_path, %service_description;
</pre>
<p>This helper allows for the creation of service aliases, which allows you to define a service in one place and then reuse that service with a different name somewhere else. This is sort of like a symbolic link for services. Aliases will be resolved recursively, so an alias can alias an alias.</p>
<p>For example,</p>

<pre>  service file_logger =&gt; (
      class =&gt; 'MyApp::Logger::File',
  );
  alias my_logger =&gt; 'file_logger';
</pre> <h2>OTHER FUNCTIONS</h2>
<p>These are not exported, but might be helpful to you.</p> <h3>&quot;set_root_container&quot;</h3>
<pre>  set_root_container $container;
</pre>
<p>You may use this to set a top-level root container for all container definitions.</p>
<p>For example,</p>

<pre>  my $app = container MyApp =&gt; as { ... };
  Bread::Board::set_root_container($app);
  my $config = container Config =&gt; as { ... };
</pre>
<p>Here the $config container would be created as a sub-container of $app.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Daisuke Maki for his contributions and for really pushing the development of this module along.</p>
<p>Chuck &quot;sprongie&quot; Adams, for testing/using early (pre-release) versions of this module, and some good suggestions for naming it.</p>
<p>Matt &quot;mst&quot; Trout, for finally coming up with the best name for this module.</p>
<p>Gianni &quot;dakkar&quot; Ceccarelli for writing lots of documentation, and Net-a-Porter.com for paying his salary while he was doing it.</p> <h2>ARTICLES</h2>
<p>Bread::Board is the right tool for this job &lt;http://domm.plix.at/perl/2013_04_bread_board_is_the_right_rool_for_this_job.html&gt; Thomas Klausner showing a use-case for Bread::Board.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Bread::Board::Declare</dt> 
<dd>This provides more powerful syntax for writing Bread::Board container classes.</dd> 
<dt>IOC</dt> 
<dd>Bread::Board is basically my re-write of IOC.</dd> 
<dt>&lt;http://en.wikipedia.org/wiki/Breadboard&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
