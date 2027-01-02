---
title: "Dancer::Plugin::DBIC(3)"
name: "dancer-plugin-dbic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugin-dbic/"
description: "Dancer::Plugin::DBIC – DBIx::Class interface for Dancer applications"
---

<p>Dancer::Plugin::DBIC – DBIx::Class interface for Dancer applications</p> <h2>VERSION</h2>
<p>version 0.2104</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer;
    use Dancer::Plugin::DBIC qw(schema resultset rset);
    get '/users/:user_id' =&gt; sub {
        my $user_id = param 'user_id';
        my $user;
        # all of the following are equivalent:
        $user = schema('default')-&gt;resultset('User')-&gt;find($user_id);
        $user = schema-&gt;resultset('User')-&gt;find($user_id);
        $user = resultset('User')-&gt;find($user_id);
        $user = rset('User')-&gt;find($user_id);
        template user_profile =&gt; {
            user =&gt; $user
        };
    };
    dance;</code></pre><h2>DESCRIPTION</h2>
<p>This plugin makes it very easy to create Dancer applications that interface with databases. It automatically exports the keyword &quot;schema&quot; which returns a DBIx::Class::Schema object. You just need to configure your database connection information. For performance, schema objects are cached in memory and are lazy loaded the first time they are accessed.</p>
<p>This plugin is now just a thin wrapper around DBICx::Sugar.</p> <h2>CONFIGURATION</h2>
<p>Configuration can be done in your Dancer config file.</p> <h3>simple example</h3>
<p>Here is a simple example. It defines one database named &quot;default&quot;:</p>

<pre>    plugins:
      DBIC:
        default:
          dsn: dbi:SQLite:dbname=myapp.db
          schema_class: MyApp::Schema
</pre> <h3>multiple schemas</h3>
<p>In this example, there are 2 databases configured named &quot;default&quot; and &quot;foo&quot;:</p>

<pre>    plugins:
      DBIC:
        default:
          dsn: dbi:SQLite:dbname=myapp.db
          schema_class: MyApp::Schema
        foo:
          dsn: dbi:Pg:dbname=foo
          schema_class: Foo::Schema
          user: bob
          password: secret
          options:
            RaiseError: 1
            PrintError: 1
</pre>
<p>Each database configured must at least have a dsn option. The dsn option should be the DBI driver connection string. All other options are optional.</p>
<p>If you only have one schema configured, or one of them is named &quot;default&quot;, you can call &quot;schema&quot; without an argument to get the only or &quot;default&quot; schema, respectively.</p>
<p>If a schema_class option is not provided, then DBIx::Class::Schema::Loader will be used to dynamically load the schema by introspecting the database corresponding to the dsn value. You need DBIx::Class::Schema::Loader installed for this to work.</p>
<p>WARNING: Dynamic loading is not recommended for production environments. It is almost always better to provide a schema_class option.</p>
<p>The schema_class option should be the name of your DBIx::Class::Schema class. See &quot;SCHEMA GENERATION&quot; Optionally, a database configuration may have user, password, and options parameters as described in the documentation for connect() in DBI.</p> <h3>connect_info</h3>
<p>Alternatively, you may also declare your connection information inside an array named &quot;connect_info&quot;:</p>

<pre>    plugins:
      DBIC:
        default:
          schema_class: MyApp::Schema
          connect_info:
            - dbi:Pg:dbname=foo
            - bob
            - secret
            -
              RaiseError: 1
              PrintError: 1
</pre> <h3>replicated</h3>
<p>You can also add database read slaves to your configuration with the &quot;replicated&quot; config option. This will automatically make your read queries go to a slave and your write queries go to the master. Keep in mind that this will require additional dependencies: DBIx::Class::Optional::Dependencies#Storage::Replicated See DBIx::Class::Storage::DBI::Replicated for more details. Here is an example configuration that adds two read slaves:</p>

<pre>    plugins:
      DBIC:
        default:
          schema_class: MyApp::Schema
          dsn: dbi:Pg:dbname=master
          replicated:
            balancer_type: ::Random     # optional
            balancer_args:              # optional
                auto_validate_every: 5  # optional
                master_read_weight:1    # optional
            # pool_type and pool_args are also allowed and are also optional
            replicants:
              -
                - dbi:Pg:dbname=slave1
                - user1
                - password1
                -
                  quote_names: 1
                  pg_enable_utf8: 1
              -
                - dbi:Pg:dbname=slave2
                - user2
                - password2
                -
                  quote_names: 1
                  pg_enable_utf8: 1
</pre> <h3>alias</h3>
<p>Schema aliases allow you to reference the same underlying database by multiple names. For example:</p>

<pre>    plugins:
      DBIC:
        default:
          dsn: dbi:Pg:dbname=master
          schema_class: MyApp::Schema
        slave1:
          alias: default
</pre>
<p>Now you can access the default schema with schema(), schema('default'), or schema('slave1'). This can come in handy if, for example, you have master/slave replication in your production environment but only a single database in your development environment. You can continue to reference schema('slave1') in your code in both environments by simply creating a schema alias in your development.yml config file, as shown above.</p> <h2>FUNCTIONS</h2> <h3>schema</h3>
<pre>    my $user = schema-&gt;resultset('User')-&gt;find('bob');
</pre>
<p>The &quot;schema&quot; keyword returns a DBIx::Class::Schema object ready for you to use. If you have configured only one database, then you can simply call &quot;schema&quot; with no arguments. If you have configured multiple databases, you can still call &quot;schema&quot; with no arguments if there is a database named &quot;default&quot; in the configuration. With no argument, the &quot;default&quot; schema is returned. Otherwise, you <b>must</b> provide schema() with the name of the database:</p>

<pre>    my $user = schema('foo')-&gt;resultset('User')-&gt;find('bob');
</pre> <h3>resultset</h3>
<p>This is a convenience method that will save you some typing. Use this <b>only</b> when accessing the &quot;default&quot; schema.</p>

<pre>    my $user = resultset('User')-&gt;find('bob');
</pre>
<p>is equivalent to:</p>

<pre>    my $user = schema-&gt;resultset('User')-&gt;find('bob');
</pre> <h3>rset</h3>
<pre>    my $user = rset('User')-&gt;find('bob');
</pre>
<p>This is simply an alias for &quot;resultset&quot;.</p> <h2>SCHEMA GENERATION</h2>
<p>Setting the schema_class option and having proper DBIx::Class classes is the recommended approach for performance and stability. You can use the dbicdump command line tool provided by DBIx::Class::Schema::Loader to help you. For example, if your app were named Foo, then you could run the following from the root of your project directory:</p>

<pre>    dbicdump -o dump_directory=./lib Foo::Schema dbi:SQLite:/path/to/foo.db
</pre>
<p>For this example, your &quot;schema_class&quot; setting would be 'Foo::Schema'.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>DBICx::Sugar</dd>
</dl> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexis Sukrieh &lt;sukria@sukria.net&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;&lt;https://github.com/ilmari&gt;&gt;</li> <li>David Precious &lt;davidp@preshweb.co.uk&gt;</li> <li>Fabrice Gabolde &lt;&lt;https://github.com/fgabolde&gt;&gt;</li> <li>Franck Cuny &lt;franck@lumberjaph.net&gt;</li> <li>Steven Humphrey &lt;&lt;https://github.com/shumphrey&gt;&gt;</li> <li>Yanick Champoux &lt;&lt;https://github.com/yanick&gt;&gt;</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Al Newkirk &lt;awncorp@cpan.org&gt;</li> <li>Naveed Massjouni &lt;naveed@vt.edu&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by awncorp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
