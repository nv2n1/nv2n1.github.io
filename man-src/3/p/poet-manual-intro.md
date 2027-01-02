---
title: "Poet::Manual::Intro(3)"
name: "poet-manual-intro"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-manual-intro/"
description: "Poet::Manual::Intro – A gentle introduction to Poet"
---

<p>Poet::Manual::Intro – A gentle introduction to Poet</p> <h2>WHAT IS POET?</h2>
<p>Poet is a modern Perl web framework for Mason developers. It uses PSGI/Plack for server integration, Mason for request routing and templating, and a selection of best-of-breed CPAN modules for caching, logging and configuration.</p> <h2>INSTALLATION</h2>
<p>If you don't yet have cpanminus (&quot;cpanm&quot;), get it here &lt;http://search.cpan.org/perldoc?App::cpanminus#INSTALLATION&gt;. Then run</p>

<pre>    cpanm -S --notest Poet
</pre>
<p>Omit the &quot;-S&quot; if you don't have root, in which case cpanminus will install Poet and prereqs into &quot;~/perl5&quot;.</p>
<p>Omit the &quot;--notest&quot; if you want to run all the installation tests. Note that this will take about four times as long.</p> <h2>SETUP</h2>
<p>You should now have a &quot;poet&quot; app installed:</p>

<pre>    % which poet
    /usr/local/bin/poet
</pre>
<p>Run this to create your initial environment:</p>

<pre>    % poet new MyApp
    my_app/.poet_root
    my_app/bin/app.psgi
    my_app/bin/get.pl
    ...
    Now run 'my_app/bin/run.pl' to start your server.
</pre>
<p>The app name must be a valid Perl class name, generally either &quot;CamelCase&quot; (&quot;MyApp&quot;) or an all-uppercase acronym (&quot;TLA&quot;). The directory, if not specified with -d, will be formed from the app name, but lowercased and underscored.</p> <h2>ENVIRONMENT</h2>
<p>In Poet, your entire web site lives within a single directory hierarchy called the <i>environment</i>. It contains subdirectories for configuration, libraries, Mason components (templates), static files, etc.</p>
<p>Here are the subdirectories that are generated for you. If you don't need some of these directories, feel free to delete them. The only ones really required by Poet are &quot;conf&quot;, &quot;comps&quot; and &quot;lib&quot;.</p>
<ul> <li>&quot;bin&quot; - executable scripts</li> <li>&quot;comps&quot; - Mason components (templates)</li> <li>&quot;conf&quot; - configuration files</li> <li>&quot;data&quot; - data not checked into version control, such as cache and object files</li> <li>&quot;db&quot; - database related files such as your schema</li> <li>&quot;lib&quot; - app-specific libraries and Poet subclasses</li> <li>&quot;logs&quot; - logs from web server and from explicit logging statements</li> <li>&quot;static&quot; - static web files - css, images, js</li> <li>&quot;t&quot; - unit tests</li>
</ul> <h3>Initializing Poet</h3>
<p>Any web server or script must initialize Poet before it can use any of Poet's features. This is accomplished by with &quot;Poet::Script&quot;:</p>

<pre>    #!/usr/local/bin/perl
    use Poet::Script qw($conf $poet);
</pre>
<p>You'll see this in &quot;bin/run.pl&quot;, for example, the script you use to start your webserver. The &quot;use Poet::Script&quot; line does several things:</p>
<ul> <li>Searches upwards from the script for the environment root (as marked by the &quot;.poet_root&quot; file).</li> <li>Reads and parses your configuration.</li> <li>Unshifts onto @INC the lib/ subdirectory of your environment, so that you can &quot;use&quot; your application modules.</li> <li>Imports the specified <i>quick vars</i> - in this case $conf and $poet - as well as some default utilities into the script namespace. More information about these below.</li>
</ul> <h3>Relocatable environments</h3>
<p>Ideally your environment will be <i>relocatable</i> -- if you move your environment to a different root, or checkout a second copy of it in a different root, things should just work.</p>
<p>To achieve this you should never refer to exact environment directory paths in your code; instead you'll call Poet methods that return them. e.g. instead of this:</p>

<pre>    system(&quot;/path/to/environment/bin/myscript.pl&quot;);
</pre>
<p>you'll do this:</p>

<pre>    system($poet-&gt;bin_path(&quot;myscript.pl&quot;));
</pre>
<p>(More information about this $poet variable below.)</p> <h3>App name</h3>
<p>Your app name, e.g. &quot;MyApp&quot;, is where you are expected to put app-specific subclasses. For example if you have a DBIx::Class schema, you'd create it under &quot;MyApp::Schema&quot; in the file &quot;lib/MyApp/Schema.pm&quot;.</p>
<p>The app name is also where Poet will look for subclasses of its own classes.</p> <h2>CONFIGURATION AND LAYERS</h2>
<p>Poet configuration files are kept in the &quot;conf&quot; subdirectory. The files are in YAML &lt;http://www.yaml.org/&gt; form and are merged in a particular order to create a single configuration hash. (If you want to use something other than YAML you can customize this.)</p>
<p>Configuration files come in three varieties: &quot;global&quot;, &quot;layer&quot;, and &quot;local&quot;, in order from least to highest precedence.</p>
<dl> 
<dt>Global</dt> 
<dd><i>Global</i> configuration applies to all instances of your environment, and is typically checked into version control. <p>Your generated environment includes a &quot;conf/global.cfg&quot;. This is simplest to start out with, but as a site scales in size and number of developers, you can split out your global configuration into multiple files in &quot;conf/global/*.cfg&quot;.</p> </dd> 
<dt>Layer</dt> 
<dd><i>Layers</i> allow you to have different configuration for different contexts. With all but the simplest site you'll have at least two layers: <i>development</i> (the internal environment where you develop) and <i>production</i> (the live site). Later on, you might want a <i>staging</i> environment (which looks like production except for a different data source, etc.). <p>In general you can have as many layers as you like. Each layer has a corresponding configuration file in &quot;conf/layer/*.cfg&quot;; only one layer file will be loaded per environment. We recommend that these files all be checked into version control as well, so that changes to each layer are tracked.</p> <p>Note: <i>layer</i> is analagous to Plack's <i>environment</i> concept. And in fact, &quot;bin/run.pl&quot; passes the layer to plackup's &lt;-E&gt; option.</p> </dd> 
<dt>Local</dt> 
<dd>&quot;conf/local.cfg&quot; contains configuration local to this specific environment instance. This is where the current layer must be defined. It is also the only configuration file that must exist, and the only one that should <i>not</i> be checked into version control. <p>You can also specify an extra local file via $ENV{POET_EXTRA_CONF_FILE}.</p> </dd>
</dl>
<p>There are a variety of ways to access configuration:</p>

<pre>    my $value = $conf-&gt;get('key', 'default');
    my $value = $conf-&gt;get_or_die('key');
    my $listref = $conf-&gt;get_list('key', ['default']);
    my $hashref = $conf-&gt;get_hash('key', {'default' =&gt; 5});
    my $bool = $conf-&gt;get_boolean('key');
</pre>
<p>See below for more information about this $conf variable, and see Poet::Conf for more information on specifying and accessing configuration.</p> <h3>Development versus live mode</h3>
<p>Although you may have as many layers as you like, Poet also maintains a more limited binary notion of <i>development mode</i> versus <i>live mode</i>. By default, you're in development mode iff layer equals 'development', and in live mode otherwise.</p>
<p>You can use these boolean methods to determine which mode you're in at runtime:</p>

<pre>    $conf-&gt;is_development
    $conf-&gt;is_live
</pre>
<p>These are mutually exclusive (exactly one is always true).</p>
<p>Poet uses development/live mode to determine things like</p>
<ul> <li>whether to turn on automatic server restarting</li> <li>whether to display errors in the browser</li> <li>whether to enable debugging utilities</li>
</ul>
<p>You can customize how mode is determined by subclassing Poet::Conf.</p> <h2>SERVER RUNNER AND MIDDLEWARE</h2>
<p>&quot;poet new&quot; generates &quot;bin/run.pl&quot; and &quot;bin/app.psgi&quot; for you.</p>
<p>&quot;bin/run.pl&quot; is a wrapper around plackup, which starts your server. It has a few sensible defaults, such as setting up autorestart in development mode and using an access log in live mode. It will also take a few options from configuration, e.g.</p>

<pre>    server:
       host: 127.0.0.1
       port: 5000
</pre>
<p>If you are using something other than plackup (e.g. Server::Starter) then you'll have to adapt this into your own startup script.</p>
<p>&quot;bin/app.psgi&quot; defines your PSGI app. It's the place to add Plack middleware, or change the configuration of the default middleware. For example, to enable basic authentication with an &quot;conf/.htpasswd&quot; file, add this to app.psgi:</p>

<pre>    enable &quot;Auth::Htpasswd&quot;, file =&gt; $poet-&gt;conf_path('.htpasswd');
</pre> <h2>QUICK VARS AND UTILITIES</h2>
<p>Poet makes it easy to import certain variables (known as &quot;quick vars&quot;) and utility sets into any module or script in your environment. You've seen two examples of quick vars above: $conf, the global configuration variable, and $poet, the global environment object.</p>
<p>In a script, this looks like:</p>

<pre>    #!/usr/local/bin/perl
    use Poet::Script qw($conf :file);
</pre>
<p>In a module, this looks like:</p>

<pre>    package MyApp::Foo;
    use Poet qw($cache $poet);
</pre>
<p>And every Mason component automatically gets this on top:</p>

<pre>    use Poet qw($conf $poet :web);
</pre>
<p>Debug utilities are automatically imported without having to specify a tag.</p>
<p>See Poet::Import for a complete list of quick vars and utility sets.</p> <h2>HANDLING HTTP REQUESTS</h2>
<p>HTTP requests are handled with PSGI/Plack and Mason.</p>
<p>A persistent Mason interpreter is created at server startup, with component root set to the &quot;comps&quot; subdirectory. (See Poet::Mason for other default settings and how to configure them.)</p>
<p>When an HTTP request comes in, Poet</p>
<ul> <li>Constructs a Poet::Plack::Request object from the plack environment. This is a thin subclass of Plack::Request and provides information such as the URL and incoming HTTP headers. It is made available in Mason components as &quot;$m-&gt;req&quot;.</li> <li>Constructs an empty Poet::Plack::Response object. This is a thin subclass of Plack::Response, and you may use it to set things such as the HTTP status and headers. It is made available in Mason components as &quot;$m-&gt;res&quot;.</li> <li>Calls &quot;$interp-&gt;run&quot; with the URL and the GET/POST parameters. So for example, a URL like  <pre>    /foo/bar?a=5&amp;b=6
    </pre> <p>would result in</p>  <pre>    $interp-&gt;run(&quot;/foo/bar&quot;, a=&gt;5, b=&gt;6);
    </pre> <p>From there Mason will choose a component to dispatch to - see Mason::Manual::RequestDispatch and Mason::Plugin::RouterSimple.</p> </li>
</ul> <h3>Generating content with Mason</h3>
<p>Mason is a full-featured templating system and beyond our ability to summarize here. Recommended reading:</p>
<ul> <li>Poet::Manual::Tutorial, especially starting here</li> <li>Mason::Manual::Components</li> <li>Mason::Manual::Syntax</li>
</ul> <h3>Success and failure results</h3>
<p>If the Mason request finishes successfully, the Mason output becomes the plack response body, the status code is set to 200 if it hasn't already been set, and the content type is set to &quot;text/html&quot; (or the specified default content type) if it hasn't already been set.</p>
<p>If the top-level component path cannot be found, the status code is set to 404.</p>
<p>If any other kind of runtime error occurs in development mode, it will be nicely displayed in the browser via StackTrace middleware. Outside of development it will be logged and sent as a 500 error response.</p>
<p>You can call &quot;$m-&gt;redirect&quot; and &quot;$m-&gt;not_found&quot; to generate redirect and not_found results from a component. These are documented in Poet::Mason.</p> <h3>Multiple values for parameters</h3>
<p>If there are multiple values for a GET or POST parameter, generally only the last value will be kept, as per Hash::MultiValue. However, if the corresponding attribute in the page component is declared an &quot;ArrayRef&quot;, then all values will be kept and passed in as an arrayref. For example, if the page component &quot;/foo/bar.mc&quot; has these declarations:</p>

<pre>    &lt;%class&gt;
    has 'a';
    has 'b' =&gt; (isa =&gt; &quot;Int&quot;);
    has 'c' =&gt; (isa =&gt; &quot;ArrayRef&quot;);
    has 'd' =&gt; (isa =&gt; &quot;ArrayRef[Int]&quot;);
    &lt;/%class&gt;
</pre>
<p>then this URL</p>

<pre>    /foo/bar?a=1&amp;a=2&amp;b=3&amp;b=4&amp;c=5&amp;c=6&amp;d=7&amp;d=8
</pre>
<p>would result in</p>

<pre>    $interp-&gt;run(&quot;/foo/bar&quot;, a=&gt;2, b=&gt;4, c=&gt;[5,6], d =&gt; [7,8]);
</pre>
<p>You can always get the original Hash::MultiValue object from &quot;$m-&gt;request_args&quot;. e.g.</p>

<pre>    my $hmv = $m-&gt;request_args;
    # get all values for 'e'
    $hmv-&gt;get_all('e');
</pre> <h2>LOGGING</h2>
<p>Poet uses the Log::Log4perl engine for logging, but with a much simpler configuration for the common cases. (If you want to use something other than Log4perl you can customize this.)</p>
<p>Once you have a $log variable, logging looks like:</p>

<pre>    $log-&gt;error(&quot;an error occurred&quot;);
    $log-&gt;debugf(&quot;arguments are: %s&quot;, \@_)
        if $log-&gt;is_debug();
</pre>
<p>By default, all logs go to &quot;logs/poet.log&quot; with a reasonable set of metadata such as timestamp.</p>
<p>See Poet::Log for more information.</p> <h2>CACHING</h2>
<p>Poet uses CHI for caching, providing access to a wide variety of cache backends (memory, files, memcached, etc.) You can configure caching differently for different namespaces.</p>
<p>Once you have a $cache variable, caching looks like:</p>

<pre>    my $customer = $cache-&gt;get($name);
    if ( !defined $customer ) {
        $customer = get_customer_from_db($name);
        $cache-&gt;set( $name, $customer, &quot;10 minutes&quot; );
    }
</pre>
<p>or</p>

<pre>    my $customer2 = $cache-&gt;compute($name2, &quot;10 minutes&quot;, sub {
        get_customer_from_db($name2)
    });
</pre>
<p>By default, everything is cached in files under &quot;data/chi&quot;.</p>
<p>See Poet::Cache for more information.</p> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
