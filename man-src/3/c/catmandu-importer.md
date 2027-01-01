---
title: "Catmandu::Importer(3)"
name: "catmandu-importer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer/"
description: "Catmandu::Importer – Namespace for packages that can import"
---

<p>Catmandu::Importer – Namespace for packages that can import</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # JSON is an importer and YAML an exporter
    $ catmandu convert JSON to YAML &lt; data.json
    # OAI is an importer and JSON an exporter
    $ catmandu convert OAI --url http://biblio.ugent.be/oai to JSON 
    # Fetch remote content
    $ catmandu convert JSON --file http://example.com/data.json to YAML
    
    # From Perl
    
    use Catmandu;
    use Data::Dumper;
    my $importer = Catmandu-&gt;importer('JSON', file =&gt; 'data.json');
    $importer-&gt;each(sub {
        my $item = shift;
        print Dumper($item);
    });
    my $num = $importer-&gt;count;
    my $first_item = $importer-&gt;first;
    # Convert OAI to JSON in Perl
    my $importer = Catmandu-&gt;importer('OAI', url =&gt; 'http://biblio.ugent.be/oai');
    my $exporter = Catmandu-&gt;exporter('JSON');
    $exporter-&gt;add_many($importer);</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Importer is a Perl package that can generate structured data from sources such as JSON, YAML, XML, RDF or network protocols such as Atom, OAI-PMH, SRU and even DBI databases. Given an Catmandu::Importer a programmer can read data from using one of the many Catmandu::Iterable methods:</p>

<pre>    $importer-&gt;to_array;
    $importer-&gt;count;
    $importer-&gt;each(\&amp;callback);
    $importer-&gt;first;
    $importer-&gt;rest;
    ...etc...
</pre>
<p>Every Catmandu::Importer is also Catmandu::Fixable and thus inherits a 'fix' parameter that can be set in the constructor. When given a 'fix' parameter, then each item returned by the generator will be automatically Fixed using one or more Catmandu::Fixes. E.g.</p>

<pre>    my $importer = Catmandu-&gt;importer('JSON',fix =&gt; ['upcase(title)']);
    $importer-&gt;each( sub {
        my $item = shift ; # Every $item-&gt;{title} is now upcased... 
    });
    # or via a Fix file
    my $importer = Catmandu-&gt;importer('JSON',fix =&gt; ['/my/fixes.txt']);
    $importer-&gt;each( sub {
        my $item = shift ; # Every $item-&gt;{title} is now upcased... 
    });
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. If the path looks like a url, the content will be fetched first and then passed to the importer. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more Fix-es or Fix scripts to be applied to imported items.</dd> 
<dt>data_path</dt> 
<dd>The data at &quot;data_path&quot; is imported instead of the original data.  <pre>   # given this imported item:
   {abc =&gt; [{a=&gt;1},{b=&gt;2},{c=&gt;3}]}
   # with data_path 'abc', this item gets imported instead:
   [{a=&gt;1},{b=&gt;2},{c=&gt;3}]
   # with data_path 'abc.*', 3 items get imported:
   {a=&gt;1}
   {b=&gt;2}
   {c=&gt;3}
    </pre> </dd> 
<dt>variables</dt> 
<dd>Variables given here will interpolate the &quot;file&quot; and &quot;http_body&quot; options. The syntax is the same as URI::Template.  <pre>    # named arguments
    my $importer = Catmandu-&gt;importer('JSON',
        file =&gt; 'http://{server}/{path}',
        variables =&gt; {server =&gt; 'biblio.ugent.be', path =&gt; 'file.json'},
    );
    # positional arguments
    my $importer = Catmandu-&gt;importer('JSON',
        file =&gt; 'http://{server}/{path}',
        variables =&gt; 'biblio.ugent.be,file.json',
    );
    # or
    my $importer = Catmandu-&gt;importer('JSON',
        url =&gt; 'http://{server}/{path}',
        variables =&gt; ['biblio.ugent.be','file.json'],
    );
    # or via the command line
    $ catmandu convert JSON --file 'http://{server}/{path}' --variables 'biblio.ugent.be,file.json'
    </pre> </dd>
</dl> <h2>HTTP CONFIGURATION</h2>
<p>These options are only relevant if &quot;file&quot; is a url. See LWP::UserAgent for details about these options.</p>
<dl> 
<dt>http_body</dt> 
<dd>Set the GET/POST message body.</dd> 
<dt>http_method</dt> 
<dd>Set the type of HTTP request 'GET', 'POST' , ...</dd> 
<dt>http_headers</dt> 
<dd>A reference to a HTTP::Headers objects.</dd>
</dl> <h3>Set an own HTTP client</h3>
<dl> 
<dt>user_agent(LWP::UserAgent-&gt;new(...))</dt> 
<dd>Set an own HTTP client</dd>
</dl> <h3>Alternative set the parameters of the default client</h3>
<dl> 
<dt>http_agent</dt> 
<dd>A string containing the name of the HTTP client.</dd> 
<dt>http_max_redirect</dt> 
<dd>Maximum number of HTTP redirects allowed.</dd> 
<dt>http_timeout</dt> 
<dd>Maximum execution time.</dd> 
<dt>http_verify_hostname</dt> 
<dd>Verify the SSL certificate.</dd> 
<dt>http_retry</dt> 
<dd>Maximum times to retry the HTTP request if it temporarily fails. Default is not to retry. See LWP::UserAgent::Determined for the HTTP status codes that initiate a retry.</dd> 
<dt>http_timing</dt> 
<dd>Maximum times and timeouts to retry the HTTP request if it temporarily fails. Default is not to retry. See LWP::UserAgent::Determined for the HTTP status codes that initiate a retry and the format of the timing value.</dd>
</dl> <h2>METHODS</h2> <h3>first, each, rest , ...</h3>
<p>See Catmandu::Iterable for all inherited methods.</p> <h2>CODING</h2>
<p>Create your own importer by creating a Perl package in the Catmandu::Importer namespace that implements &quot;Catmandu::Importer&quot;. Basically, you need to create a method 'generate' which returns a callback that creates one Perl hash for each call:</p>

<pre>    my $importer = Catmandu::Importer::Hello-&gt;new;
    $importer-&gt;generate(); # record
    $importer-&gt;generate(); # next record
    $importer-&gt;generate(); # undef = end of stream
</pre>
<p>Here is an example of a simple &quot;Hello&quot; importer:</p>

<pre>    package Catmandu::Importer::Hello;
    use Catmandu::Sane;
    use Moo;
    with 'Catmandu::Importer';
    sub generator {
        my ($self) = @_;
        state $fh = $self-&gt;fh;
        my $n = 0;
        return sub {
            $self-&gt;log-&gt;debug(&quot;generating record &quot; . ++$n);
            my $name = $self-&gt;fh-&gt;readline;
            return defined $name ? { &quot;hello&quot; =&gt; $name } : undef;
        };
    }
    1;
</pre>
<p>This importer can be called via the command line as:</p>

<pre>    $ catmandu convert Hello to JSON &lt; /tmp/names.txt
    $ catmandu convert Hello to YAML &lt; /tmp/names.txt
    $ catmandu import Hello to MongoDB --database_name test &lt; /tmp/names.txt
</pre>
<p>Or, via Perl</p>

<pre>    use Catmandu;
    my $importer = Catmandu-&gt;importer('Hello', file =&gt; '/tmp/names.txt');
    $importer-&gt;each(sub {
        my $items = shift;
    });
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable , Catmandu::Fix , Catmandu::Importer::CSV, Catmandu::Importer::JSON , Catmandu::Importer::YAML</p>
