---
title: "dbicdump(1)"
name: "dbicdump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbicdump/"
description: "dbicdump – Dump a schema using DBIx::Class::Schema::Loader"
---

<p>dbicdump – Dump a schema using DBIx::Class::Schema::Loader</p> <h2>SYNOPSIS</h2>
<pre><code>    dbicdump &lt;configuration_file&gt;
    dbicdump [-I &lt;lib-path&gt;] [-o &lt;loader_option&gt;=&lt;value&gt; ] \
             &lt;schema_class&gt; &lt;connect_info&gt;</code></pre><p>Examples:</p><pre><code>    $ dbicdump schema.conf
    $ dbicdump -o dump_directory=./lib \
      -o components='["InflateColumn::DateTime"]' \
      MyApp::Schema dbi:SQLite:./foo.db
    $ dbicdump -o dump_directory=./lib \
      -o components='["InflateColumn::DateTime"]' \
      MyApp::Schema dbi:SQLite:./foo.db '{ quote_char =&gt; "\"" }'
    $ dbicdump -Ilib -o dump_directory=./lib \
      -o components='["InflateColumn::DateTime"]' \
      -o preserve_case=1 \
      MyApp::Schema dbi:mysql:database=foo user pass \
      '{ quote_char =&gt; "`" }'
    $ dbicdump -o dump_directory=./lib \
      -o components='["InflateColumn::DateTime"]' \
      MyApp::Schema 'dbi:mysql:database=foo;host=domain.tld;port=3306' \
      user pass</code></pre><p>On Windows that would be:</p><pre><code>    $ dbicdump -o dump_directory=.\lib ^
      -o components="[q{InflateColumn::DateTime}]" ^
      -o preserve_case=1 ^
      MyApp::Schema dbi:mysql:database=foo user pass ^
      "{ quote_char =&gt; q{`} }"</code></pre><p>Configuration files must have schema_class and connect_info sections, an example of a general config file is as follows:</p><pre><code>    schema_class MyApp::Schema
    lib /extra/perl/libs
    # connection string
    &lt;connect_info&gt;
        dsn     dbi:mysql:example
        user    root
        pass    secret
    &lt;/connect_info&gt;
    # dbic loader options
    &lt;loader_options&gt;
        dump_directory ./lib
        components     InflateColumn::DateTime
        components     TimeStamp
    &lt;/loader_options&gt;</code></pre><p>Using a config file requires Config::Any installed.</p><p>The optional "lib" key is equivalent to the "-I" option.</p><h2>DESCRIPTION</h2>
<p>Dbicdump generates a DBIx::Class schema using &quot;make_schema_at&quot; in DBIx::Class::Schema::Loader and dumps it to disk.</p>
<p>You can pass any DBIx::Class::Schema::Loader::Base constructor option using &quot;-o &lt;option&gt;=&lt;value&gt;&quot;. For convenience, option names will have &quot;-&quot; replaced with &quot;_&quot; and values that look like references or quote-like operators will be &quot;eval&quot;-ed before being passed to the constructor.</p>
<p>The &quot;dump_directory&quot; option defaults to the current directory if not specified.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader, DBIx::Class.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
