---
title: "Log::Log4perl::Config::BaseConfigurator(3)"
name: "log-log4perl-config-baseconfigurator"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-config-baseconfigurator/"
description: "Log::Log4perl::Config::BaseConfigurator – Configurator Base Class"
---

<p>Log::Log4perl::Config::BaseConfigurator – Configurator Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>This is a virtual base class, all configurators should be derived from it.</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Constructor, typically called like  <pre>    my $config_parser = SomeConfigParser-&gt;new(
        file =&gt; $file,
    );
    my $data = $config_parser-&gt;parse();
    </pre> <p>Instead of &quot;file&quot;, the derived class &quot;SomeConfigParser&quot; may define any type of configuration input medium (e.g. &quot;url =&gt; 'http://foobar'&quot;). It just has to make sure its &quot;parse()&quot; method will later pull the input data from the medium specified.</p> <p>The base class accepts a filename or a reference to an array of text lines:</p> </dd>
</dl> <dl> 
<dt>&quot;file&quot;</dt> 
<dd>Specifies a file which the &quot;parse()&quot; method later parses.</dd> 
<dt>&quot;text&quot;</dt> 
<dd>Specifies a reference to an array of scalars, representing configuration records (typically lines of a file). Also accepts a simple scalar, which it splits at its newlines and transforms it into an array:  <pre>    my $config_parser = MyYAMLParser-&gt;new(
        text =&gt; ['foo: bar',
                 'baz: bam',
                ],
    );
    my $data = $config_parser-&gt;parse();
    </pre> </dd>
</dl> <p>If either &quot;file&quot; or &quot;text&quot; parameters have been specified in the constructor call, a later call to the configurator's &quot;text()&quot; method will return a reference to an array of configuration text lines. This will typically be used by the &quot;parse()&quot; method to process the input.</p> <dl> 
<dt>&quot;parse&quot;</dt> 
<dd>Virtual method, needs to be defined by the derived class.</dd>
</dl> <h3>Parser requirements</h3>
<ul> <li>If the parser provides variable substitution functionality, it has to implement it.</li> <li>The parser's &quot;parse()&quot; method returns a reference to a hash of hashes (HoH). The top-most hash contains the top-level keywords (&quot;category&quot;, &quot;appender&quot;) as keys, associated with values which are references to more deeply nested hashes.</li> <li>The &quot;log4perl.&quot; prefix (e.g. as used in the PropertyConfigurator class) is stripped, it's not part in the HoH structure.</li> <li>Each Log4perl config value is indicated by the &quot;value&quot; key, as in  <pre>    $data-&gt;{category}-&gt;{Bar}-&gt;{Twix}-&gt;{value} = &quot;WARN, Logfile&quot;
    </pre> </li>
</ul> <h3>EXAMPLES</h3>
<p>The following Log::Log4perl configuration:</p>

<pre>    log4perl.category.Bar.Twix        = WARN, Screen
    log4perl.appender.Screen          = Log::Log4perl::Appender::File
    log4perl.appender.Screen.filename = test.log
    log4perl.appender.Screen.layout   = Log::Log4perl::Layout::SimpleLayout
</pre>
<p>needs to be transformed by the parser's &quot;parse()&quot; method into this data structure:</p>

<pre>    { appender =&gt; {
        Screen  =&gt; {
          layout =&gt; { 
            value  =&gt; &quot;Log::Log4perl::Layout::SimpleLayout&quot; },
            value  =&gt; &quot;Log::Log4perl::Appender::Screen&quot;,
        },
      },
      category =&gt; { 
        Bar =&gt; { 
          Twix =&gt; { 
            value =&gt; &quot;WARN, Screen&quot; } 
        } }
    }
</pre>
<p>For a full-fledged example, check out the sample YAML parser implementation in &quot;eg/yamlparser&quot;. It uses a simple YAML syntax to specify the Log4perl configuration to illustrate the concept.</p> <h2>SEE ALSO</h2>
<p>Log::Log4perl::Config::PropertyConfigurator</p>
<p>Log::Log4perl::Config::DOMConfigurator</p>
<p>Log::Log4perl::Config::LDAPConfigurator (tbd!)</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
