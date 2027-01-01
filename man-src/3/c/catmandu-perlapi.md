---
title: "Catmandu::PerlAPI(3)"
name: "catmandu-perlapi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-perlapi/"
description: "Catmandu::PerlAPI – A short overview of the current Catmandu Perl API"
---

<p>Catmandu::PerlAPI – A short overview of the current Catmandu Perl API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu;
    # If you have Catmandu::OAI and Catmandu::MongoDB installed
    my $importer = Catmandu-&gt;importer('OAI',url =&gt; 'https://biblio.ugent.be/oai')
    my $store    = Catmandu-&gt;store('MongoDB',database_name =&gt; 'test');
    # Import all the OAI records into MongoDB
    $store-&gt;add_many($importer);
    # Export all the MongoDB records to YAML and apply some fixes
    # myfixes.txt:
    #   upcase(title.*)
    #   remove_field(_metadata)
    #   join_field(creator,'; ')
    #   join_field(subject,'-- ')
    my $fixer    = Catmandu-&gt;fixer('myfixes.txt');
    my $exporter = Catmandu-&gt;exporter('YAML');
    $exporter-&gt;add_many( $fixer-&gt;fix($store) );
    $exporter-&gt;commit;</code></pre><h2>DESCRIPTION</h2>
<p>This document provides a short overview of the Perl API of the 1.X version of Catmandu. The Perl API is provided as-is and might change in the future. For a stable implementation of Catmandu we refer to the command line interface of our tool.</p> <h2>USE</h2>
<p>To include Catmandu in a Perl script it should be loaded with a &quot;use&quot; command:</p>

<pre>    use Catmandu;
</pre>
<p>By default no methods are imported into the Perl context. To import all or some Catmandu methods, provide them as a list to the &quot;use&quot; command:</p>

<pre>    use Catmandu -all;
    use Catmandu qw(config store exporter);
</pre>
<p>Catmandu can load configuration options for exports, importers, fixers via configuration files (see the CONFIG section below). When adding the --load option (optionally with a path) to the &quot;use&quot; command, these configuration files will be loaded at the start of your script.</p>

<pre>    use Catmandu -load;
    use Catmandu -load =&gt; ['/my/config/directory'];
    # or use all the options
    use Catmandu -all, -load =&gt; [qw(/config/path' '/another/config/path)];
</pre> <h2>CLASS METHODS</h2> <h3>log</h3>
<p>Return the current Log::Any logger.</p>

<pre>    use Catmandu;
    use Log::Any::Adapter;
    use Log::Log4perl;
    Log::Any::Adapter-&gt;set('Log4perl'); # requires Log::Any::Adapter::Log4perl
    Log::Log4perl::init('./log4perl.conf');
    my $logger = Catmandu-&gt;log;
    $logger-&gt;info(&quot;Starting main program&quot;);
</pre>
<p>with log4perl.conf like:</p>

<pre>    # Send a copy of all logging messages to STDERR
    log4perl.rootLogger=DEBUG,STDERR
    # Logging specific for your main program
    log4perl.category.myprog=INFO,STDERR
    # Logging specific for on part of Catmandu
    log4perl.category.Catmandu::Fix=DEBUG,STDERR
    # Where to send the STDERR output
    log4perl.appender.STDERR=Log::Log4perl::Appender::Screen
    log4perl.appender.STDERR.stderr=1
    log4perl.appender.STDERR.utf8=1
    log4perl.appender.STDERR.layout=PatternLayout
    log4perl.appender.STDERR.layout.ConversionPattern=%d [%P] - %p %l time=%r : %m%n
</pre> <h3>default_load_path(['/default/path'])</h3>
<p>Returns the default location where Catmandu looks for configuration and lib when called with no argument. Sets the default location if a path is given. The default load path is the script directory or it's parent if the script directory is &quot;bin&quot;.</p> <h3>load</h3>
<p>Load all the configuration options in the catmandu.yml configuration file. See CONFIG below for extended examples of configuration options.</p> <h3>load('/path', '/another/path')</h3>
<p>Load all the configuration options stored at alternative paths.</p>
<p>A load path ':up' will search upwards from your program for configuration.</p>
<p>See CONFIG below for extended examples of configuration options.</p> <h3>roots</h3>
<p>Returns an ARRAYREF of paths where configuration was found. Note that this list is empty before &quot;load&quot;.</p> <h3>root</h3>
<p>Returns the first path where configuration was found. Note that this is &quot;undef&quot; before &quot;load&quot;.</p> <h3>config</h3>
<p>Returns the current configuration as a HASHREF.</p> <h3>config($config)</h3>
<p>Set a new configuration and reload the environment.</p> <h3>default_store</h3>
<p>Return the name of the default store.</p> <h3>store([NAME])</h3>
<p>Return an instance of Catmandu::Store. The NAME is a name of a Catmandu::Store or the name of a store configured in a catmandu.yml configuration file. When no NAME is given, the 'default' store in the configuration file will be used.</p>
<p>E.g. if the configuration file 'catmandu.yml' contains:</p>

<pre> store:
  default:
   package: ElasticSearch
   options:
     index_name: blog
  test:
   package: Mock
</pre>
<p>then in your program:</p>

<pre>    # This will use ElasticSearch
    my $store = Catmandu-&gt;store('ElasticSearch', index_name =&gt; 'blog');
    # or because we have a 'default' set in the configuration file
    my $store = Catmandu-&gt;store('default');
    # or because 'default' will be used when no name was provided
    my $store = Catmandu-&gt;store;
    # This will use Mock
    my $store = Catmandu-&gt;store('test');
</pre>
<p>Configuration settings can be overwritten by the store command:</p>

<pre>  my $store2 = Catmandu-&gt;store('default', index_name =&gt; 'test2');
</pre> <h3>default_fixer</h3>
<p>Return the name of the default fixer.</p> <h3>fixer(NAME)</h3> <h3>fixer(FIX,FIX)</h3> <h3>fixer([FIX])</h3>
<p>Return an instance of Catmandu::Fix. NAME can be the name of a fixer section in a catmandu.yml file. Or, one or more Catmandu::Fix-es can be provided inline.</p>
<p>E.g. if the configuration file 'catmandu.yml' contains:</p>

<pre> fixer:
  default:
    - do_this()
    - do_that()
</pre>
<p>then in your program al these lines below will create the same fixer:</p>

<pre>    my $fixer = Catmandu-&gt;fixer('do_this()', 'do_that()');
    my $fixer = Catmandu-&gt;fixer(['do_this()', 'do_that()']);
    my $fixer = Catmandu-&gt;fixer('default');
    my $fixer = Catmandu-&gt;fixer(); # The default name is 'default'
</pre>
<p>FIX-es can be also written to a Fix script. E.g. if myfixes.txt contains:</p>

<pre> do_this()
 do_that()
</pre>
<p>then the above code will even be equivalent to:</p>

<pre>   my $fixer = Catmandu-&gt;fixer('myfixes.txt');
</pre> <h3>default_importer</h3>
<p>Return the name of the default importer.</p> <h3>default_importer_package</h3>
<p>Return the name of the default importer package if no package name is given in the config or as a param.</p> <h3>importer(NAME)</h3>
<p>Return an instance of Catmandu::Importer. The NAME is a name of a Catmandu::Importer or the name of a importer configured in a catmandu.yml configuration file. When no NAME is given, the 'default' importer in the configuration file will be used.</p>
<p>E.g. if the configuration file 'catmandu.yml' contains:</p>

<pre>  importer:
    default:
      package: OAI
      options:
        url: http://www.instute.org/oai/
</pre>
<p>then in your program all these lines will be equivalent:</p>

<pre>  my $importer = Catmandu-&gt;importer('OAI', url =&gt; 'http://www.instute.org/oai/');
  my $importer = Catmandu-&gt;importer('default');
  my $importer = Catmandu-&gt;importer(); # The default name is 'default'
</pre>
<p>Configuration settings can be overwritten by the importer command:</p>

<pre>  my $importer2 = Catmandu-&gt;importer('default', url =&gt; 'http://other.institute.org');
</pre> <h3>default_exporter</h3>
<p>Return the name of the default exporter.</p> <h3>default_exporter_package</h3>
<p>Return the name of the default exporter package if no package name is given in the config or as a param.</p> <h3>exporter([NAME])</h3>
<p>Return an instance of Catmandu::Exporter with name NAME (or the default when no name is given). The NAME can be in a configuration file (see 'importer').</p> <h3>validator([NAME])</h3>
<p>Return an instance of Catmandu::Validator with name NAME (or the default when no name is given). The NAME can be in a configuration file (see 'importer').</p> <h3>export($data,[NAME])</h3>
<p>Export data using a default or named exporter or exporter instance.</p>

<pre>    Catmandu-&gt;export({ foo=&gt;'bar'});
    my $importer = Catmandu::Importer::Mock-&gt;new;
    Catmandu-&gt;export($importer, 'YAML', file =&gt; '/my/file');
    Catmandu-&gt;export($importer, 'my_exporter');
    Catmandu-&gt;export($importer, 'my_exporter', exporter_option =&gt; '...' , ...);
    Catmantu-&gt;export($importer, Catmandu::Exporter::YAML-&gt;new);
</pre> <h3>export_to_string</h3>
<p>Export data using a default or named exporter to a string.</p>

<pre>    my $importer = Catmandu::Importer::Mock-&gt;new;
    my $yaml = Catmandu-&gt;export_to_string($importer, 'YAML');
    # is the same as
    my $yaml = &quot;&quot;;
    Catmandu-&gt;export($importer, 'YAML', file =&gt; \$yaml);
</pre> <h3>import_from_string</h3>
<p>Import data from a string using a default or named importer. Return value should be an array of hashes.</p>

<pre>    my $json = qq([{&quot;name&quot;:&quot;Nicolas&quot;}]);
    {
        my $record = Catmandu-&gt;import_from_string( $json, &quot;JSON&quot; );
    }
    # is the same as
    {
        my $record = Catmandu-&gt;importer('JSON', file =&gt; \$json)-&gt;to_array()
    }
</pre> <h3>define_importer</h3>
<p>Configure a new named importer.</p>

<pre>    Catmandu-&gt;define_importer(books =&gt; CSV =&gt; (fields =&gt; 'title,author,publisher'));
    Catmandu-&gt;importer(books =&gt; (file =&gt; 'mybooks.csv'))-&gt;each(sub {
        my $book = shift;
        say $book-&gt;{title};
    });
    # this is equivalent to
    Catmandu-&gt;config-&gt;{importer}{books} = {
        package =&gt; 'CSV',
        options =&gt; {
            fields =&gt; 'title,author,publisher',
        },
    }
</pre> <h3>define_exporter</h3>
<p>Configure a new named exporter.</p>

<pre>    Catmandu-&gt;define_exporter('books', 'CSV', fix =&gt; 'capitalize(title)');
    my $csv = Catmandu-&gt;export_to_string({title =&gt; 'nexus'}, 'books');
    # this is equivalent to
    Catmandu-&gt;config-&gt;{exporter}{books} = {
        package =&gt; 'CSV',
        options =&gt; {
            fix =&gt; 'capitalize(title)',
        },
    }
</pre> <h3>define_store</h3>
<p>Configure a new named store.</p>

<pre>    Catmandu-&gt;define_store(mydb =&gt; MongoDB =&gt; (database_name =&gt; 'mydb'));
    Catmandu-&gt;store-&gt;bag('books')-&gt;get(1234);
    # this is equivalent to
    Catmandu-&gt;config-&gt;{store}{mydb} = {
        package =&gt; 'MongoDB',
        options =&gt; {
            database_name =&gt; 'mydb',
        },
    }
</pre> <h3>define_fixer</h3>
<p>Configure a new named fixer.</p>

<pre>    Catmandu-&gt;define_fixer('cleanup', [
        'trim(title)',
        'capitalize(title)',
        'remove_field(junk)',
        # ...
    ]);
    Catmandu-&gt;fixer('cleanup')-&gt;fix($record);
</pre> <h2>EXPORTS</h2>
<dl> 
<dt>config</dt> 
<dd>Same as &quot;Catmandu-&gt;config&quot;.</dd> 
<dt>store</dt> 
<dd>Same as &quot;Catmandu-&gt;store&quot;.</dd> 
<dt>importer</dt> 
<dd>Same as &quot;Catmandu-&gt;importer&quot;.</dd> 
<dt>exporter</dt> 
<dd>Same as &quot;Catmandu-&gt;exporter&quot;.</dd> 
<dt>validator</dt> 
<dd>Same as &quot;Catmandu-&gt;validator&quot;.</dd> 
<dt>export</dt> 
<dd>Same as &quot;Catmandu-&gt;export&quot;.</dd> 
<dt>export_to_string</dt> 
<dd>Same as &quot;Catmandu-&gt;export_to_string&quot;.</dd> 
<dt>import_from_string</dt> 
<dd>Same as &quot;Catmandu-&gt;import_from_string&quot;.</dd> 
<dt>fixer</dt> 
<dd>Same as &quot;Catmandu-&gt;fixer&quot;.</dd> 
<dt>log</dt> 
<dd>Same as &quot;Catmandu-&gt;log&quot;.</dd> 
<dt>-all/:all</dt> 
<dd>Import everything.</dd> 
<dt>-load/:load</dt> 
<dd> <pre>    use Catmandu -load;
    use Catmandu -load =&gt; [];
    # is the same as
    Catmandu-&gt;load;
    use Catmandu -load =&gt; ['/config/path'];
    # is the same as
    Catmandu-&gt;load('/config/path');
    </pre> </dd>
</dl>
