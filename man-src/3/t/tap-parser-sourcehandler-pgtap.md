---
title: "TAP::Parser::SourceHandler::pgTAP(3)"
name: "tap-parser-sourcehandler-pgtap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-sourcehandler-pgtap/"
description: "TAP::Parser::SourceHandler::pgTAP – Stream TAP from pgTAP test scripts"
---

<p>TAP::Parser::SourceHandler::pgTAP - Stream TAP from pgTAP test scripts</p> <h2>Synopsis</h2>
<p>In Build.PL for your application with pgTAP tests in t/*.pg:</p><pre><code>  Module::Build-&gt;new(
      module_name        =&gt; 'MyApp',
      test_file_exts     =&gt; [qw(.t .pg)],
      use_tap_harness    =&gt; 1,
      tap_harness_args   =&gt; {
          sources =&gt; {
              Perl  =&gt; undef,
              pgTAP =&gt; {
                  dbname   =&gt; 'try',
                  username =&gt; 'postgres',
                  suffix   =&gt; '.pg',
              },
          }
      },
      build_requires     =&gt; {
          'Module::Build'                     =&gt; '0.30',
          'TAP::Parser::SourceHandler::pgTAP' =&gt; '3.19',
      },
  )-&gt;create_build_script;</code></pre><p>If you're using "prove":</p><pre><code>  prove --source Perl \
        --ext .t --ext .pg \
        --source pgTAP --pgtap-option dbname=try \
                       --pgtap-option username=postgres \
                       --pgtap-option suffix=.pg</code></pre><p>If you have only pgTAP tests, just use "pg_prove":</p><pre><code>  pg_prove --dbname try --username postgres</code></pre><p>Direct use:</p><pre><code>  use TAP::Parser::Source;
  use TAP::Parser::SourceHandler::pgTAP;
  my $source = TAP::Parser::Source-&gt;new-&gt;raw(\'mytest.pg');
  $source-&gt;config({ pgTAP =&gt; {
      dbname   =&gt; 'testing',
      username =&gt; 'postgres',
      suffix   =&gt; '.pg',
  }});
  $source-&gt;assemble_meta;
  my $class = 'TAP::Parser::SourceHandler::pgTAP';
  my $vote  = $class-&gt;can_handle( $source );
  my $iter  = $class-&gt;make_iterator( $source );</code></pre><h2>Description</h2>
<p>This source handler executes pgTAP tests. It does two things:</p>
<dl> 
<dt>1.</dt> 
<dd>Looks at the TAP::Parser::Source passed to it to determine whether or not the source in question is in fact a pgTAP test (&quot;can_handle&quot;).</dd> 
<dt>2.</dt> 
<dd>Creates an iterator that will call &quot;psql&quot; to run the pgTAP tests (&quot;make_iterator&quot;).</dd>
</dl>
<p>Unless you're writing a plugin or subclassing TAP::Parser, you probably won't need to use this module directly.</p> <h3>Testing with pgTAP</h3>
<p>If you just want to write tests with pgTAP &lt;https://pgtap.org/&gt;, here's how:</p>
<ul> <li>Build your test database, including pgTAP. It's best to install it in its own schema. To build it and install it in the schema &quot;tap&quot;, do this (assuming your database is named &quot;try&quot;):  <pre>  make TAPSCHEMA=tap
  make install
  psql -U postgres -d try -f pgtap.sql
    </pre> </li> <li>Write your tests in files ending in <i>.pg</i> in the <i>t</i> directory, right alongside your normal Perl <i>.t</i> tests. Here's a simple pgTAP test to get you started:  <pre>  BEGIN;
  SET search_path = public,tap,pg_catalog;
  SELECT plan(1);
  SELECT pass('This should pass!');
  SELECT * FROM finish();
  ROLLBACK;
    </pre> <p>Note how &quot;search_path&quot; has been set so that the pgTAP functions can be found in the &quot;tap&quot; schema. Consult the extensive pgTAP documentation &lt;https://pgtap.org/documentation.html&gt; for a comprehensive list of test functions.</p> </li> <li>Run your tests with &quot;prove&quot; like so:  <pre>  prove --source Perl \
        --ext .t --ext .pg \
        --source pgTAP --pgtap-option dbname=try \
                       --pgtap-option username=postgres \
                       --pgtap-option suffix=.pg
    </pre> <p>This will run both your Perl <i>.t</i> tests and your pgTAP <i>.pg</i> tests all together. You can also use pg_prove to run just the pgTAP tests like so:</p>  <pre>  pg_prove -d try -U postgres t/
    </pre> </li> <li>Once you're sure that you've got the pgTAP tests working, modify your <i>Build.PL</i> script to allow <i>./Build test</i> to run both the Perl and the pgTAP tests, like so:  <pre>  Module::Build-&gt;new(
      module_name        =&gt; 'MyApp',
      test_file_exts     =&gt; [qw(.t .pg)],
      use_tap_harness    =&gt; 1,
      configure_requires =&gt; { 'Module::Build' =&gt; '0.30', },
      tap_harness_args   =&gt; {
          sources =&gt; {
              Perl  =&gt; undef,
              pgTAP =&gt; {
                  dbname   =&gt; 'try',
                  username =&gt; 'postgres',
                  suffix   =&gt; '.pg',
              },
          }
      },
      build_requires     =&gt; {
          'Module::Build'                     =&gt; '0.30',
          'TAP::Parser::SourceHandler::pgTAP' =&gt; '3.19',
      },
  )-&gt;create_build_script;
    </pre> <p>The &quot;use_tap_harness&quot; parameter is optional, since it's implicitly set by the use of the &quot;tap_harness_args&quot; parameter. All the other parameters are required as you see here. See the documentation for make_iterator() for a complete list of options to the &quot;pgTAP&quot; key under &quot;sources&quot;.</p> <p>And that's it. Now get testing!</p> </li>
</ul> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;can_handle&quot;</i><i></i></p>

<pre>  my $vote = $class-&gt;can_handle( $source );
</pre>
<p>Looks at the source to determine whether or not it's a pgTAP test and returns a score for how likely it is in fact a pgTAP test file. The scores are as follows:</p>

<pre>  1    if it's not a file and starts with &quot;pgsql:&quot;.
  1    if it has a suffix equal to that in a &quot;suffix&quot; config
  0.9  if its suffix is &quot;.pg&quot;
  0.8  if its suffix is &quot;.sql&quot;
  0.75 if its suffix is &quot;.s&quot;
</pre>
<p>The latter two scores are subject to change, so try to name your pgTAP tests ending in &quot;.pg&quot; or specify a suffix in the configuration to be sure.</p>
<p><i>&quot;make_iterator&quot;</i><i></i></p>

<pre>  my $iterator = $class-&gt;make_iterator( $source );
</pre>
<p>Returns a new TAP::Parser::Iterator::Process for the source. &quot;$source-&gt;raw&quot; must be either a file name or a scalar reference to the file name -- or a string starting with &quot;pgsql:&quot;, in which case the remainder of the string is assumed to be SQL to be executed inside the database.</p>
<p>The pgTAP tests are run by executing &quot;psql&quot;, the PostgreSQL command-line utility. A number of arguments are passed to it, many of which you can affect by setting up the source source configuration. The configuration must be a hash reference, and supports the following keys:</p>
<dl> 
<dt>&quot;psql&quot;</dt> 
<dd>The path to the &quot;psql&quot; command. Defaults to simply &quot;psql&quot;, which should work well enough if it's in your path.</dd> 
<dt>&quot;dbname&quot;</dt> 
<dd>The database to which to connect to run the tests. Defaults to the value of the $PGDATABASE environment variable or, if not set, to the system username.</dd> 
<dt>&quot;username&quot;</dt> 
<dd>The PostgreSQL username to use to connect to PostgreSQL. If not specified, no username will be used, in which case &quot;psql&quot; will fall back on either the $PGUSER environment variable or, if not set, the system username.</dd> 
<dt>&quot;host&quot;</dt> 
<dd>Specifies the host name of the machine to which to connect to the PostgreSQL server. If the value begins with a slash, it is used as the directory for the Unix-domain socket. Defaults to the value of the $PGDATABASE environment variable or, if not set, the local host.</dd> 
<dt>&quot;port&quot;</dt> 
<dd>Specifies the TCP port or the local Unix-domain socket file extension on which the server is listening for connections. Defaults to the value of the $PGPORT environment variable or, if not set, to the port specified at the time &quot;psql&quot; was compiled, usually 5432.</dd> 
<dt>&quot;pset&quot;</dt> 
<dd>Specifies a hash of printing options in the style of &quot;\pset&quot; in the &quot;psql&quot; program. See the psql documentation &lt;https://www.postgresql.org/docs/current/static/app-psql.html&gt; for details on the supported options.</dd>
</dl> <h2>See Also</h2>
<ul> <li>TAP::Object</li> <li>TAP::Parser</li> <li>TAP::Parser::IteratorFactory</li> <li>TAP::Parser::SourceHandler</li> <li>TAP::Parser::SourceHandler::Executable</li> <li>TAP::Parser::SourceHandler::Perl</li> <li>TAP::Parser::SourceHandler::File</li> <li>TAP::Parser::SourceHandler::Handle</li> <li>TAP::Parser::SourceHandler::RawTAP</li> <li>pgTAP &lt;https://pgtap.org/&gt;</li>
</ul> <h2>Support</h2>
<p>This module is managed in an open GitHub repository &lt;https://github.com/theory/tap-parser-sourcehandler-pgtap/&gt;. Feel free to fork and contribute, or to clone &quot;git://github.com/theory/tap-parser-sourcehandler-pgtap.git&quot; and send patches!</p>
<p>Found a bug? Please post &lt;https://github.com/theory/tap-parser-sourcehandler-pgtap/issues&gt; or email &lt;mailto:bug-tap-parser-sourcehandler-pgtap@rt.cpan.org&gt; a report!</p> <h2>Author</h2>
<p>David E. Wheeler &lt;dwheeler@cpan.org&gt;</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2010-2025 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
