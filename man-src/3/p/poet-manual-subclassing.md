---
title: "Poet::Manual::Subclassing(3)"
name: "poet-manual-subclassing"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-manual-subclassing/"
description: "Poet::Manual::Subclassing – Customizing Poet with subclasses"
---

<p>Poet::Manual::Subclassing – Customizing Poet with subclasses</p> <h2>DESCRIPTION</h2>
<p>You can subclass the following Poet classes for your application:</p>

<pre>    Poet::Cache
    Poet::Conf
    Poet::Log
    Poet::Mason
    Poet::Import
    Poet::Plack::Request
    Poet::Plack::Response
</pre>
<p>and arrange things so that Poet always uses your subclass instead of its default class.</p>
<p>Place Poet subclasses under &quot;lib/MyApp/Class.pm&quot; in your environment, where &quot;MyApp&quot; is your app name and &quot;Class&quot; is the class you are subclassing minus the &quot;Poet&quot; prefix. A few of these subclasses are generated for you by &quot;poet new&quot;.</p>
<p>For example, to subclass &quot;Poet::Cache&quot;:</p>

<pre>    package MyApp::Cache;
    use Poet::Moose;
    extends 'Poet::Cache';
    # put your modifications here
    1;
</pre>
<p>(Note: Poet::Moose is Moose plus a few Poet standards. You could also use plain &quot;Moose&quot; here.)</p>
<p>Poet will automatically detect, load and use any such subclasses. Internally it uses the app_class environment method whenever it needs a classname, e.g.</p>

<pre>    # Do something with MyApp::Cache or Poet::Cache
    $poet-&gt;app_class('Cache')-&gt;...
</pre> <h3>Subclassing Mason</h3>
<p>As long as you have even a bare-bones &quot;Poet::Mason&quot; subclass, e.g.</p>

<pre>    package MyApp::Mason;
    use Poet::Moose;
    extends 'Poet::Mason';
    1;
</pre>
<p>then your Mason subclasses will be autodetected as well, e.g.</p>

<pre>    package MyApp::Mason::Interp;
    use Moose;
    extends 'Mason::Interp';
    # put your modifications here
    1;
</pre>
<p>&quot;poet new&quot; will create the bare-bones subclass for you; it is otherwise harmless.</p>
<p>See Mason::Manual::Subclasses for more information.</p> <h2>EXAMPLES</h2> <h3>Use INI instead of YAML for config files</h3>
<pre>    package MyApp::Conf;
    use Config::INI;
    use Moose;
    extends 'Poet::Conf';
    override 'read_conf_file' =&gt; sub {
        my ($self, $file) = @_;
        return Config::INI::Reader-&gt;read_file($file);
    };
</pre> <h3>Perform tasks before and after each Mason request</h3>
<pre>    package MyApp::Mason::Request;
    use Moose;
    extends 'Mason::Request';
    override 'run' =&gt; sub {
        my $self = shift;
        # Perform tasks before request
        my $result = super();
        # Perform tasks after request
        return $result;
    };
</pre> <h3>Add Perl code to the top of every compiled component</h3>
<pre>    package MyApp::Mason::Compilation;
    use Moose;
    extends 'Mason::Compilation';
    override 'output_class_header' =&gt; sub {
         return join(&quot;\n&quot;, super(), 'use Foo;', 'use Bar qw(baz);');
    };
</pre> <h3>Use Log::Dispatch instead of Log4perl for logging</h3>
<pre>    package MyApp::Log;
    use Log::Any::Adapter;
    use Log::Dispatch;
    use Moose;
    extends 'Poet::Log';
    override 'initialize_logging' =&gt; sub {
        my $log = Log::Dispatch-&gt;new( ... );
        Log::Any::Adapter-&gt;set('Dispatch', dispatcher =&gt; $log);
    };
</pre> <h3>Add your own $dbh quick var</h3>
<pre>    package MyApp::Import
    use DBI;
    use Poet::Moose;
    extends 'Poet::Import';
    
    method provide_dbh ($caller, $poet) {
        $dbh = DBI-&gt;connect(...);
    }
</pre> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
