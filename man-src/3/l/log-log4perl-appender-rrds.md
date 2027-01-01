---
title: "Log::Log4perl::Appender::RRDs(3)"
name: "log-log4perl-appender-rrds"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-rrds/"
description: "Log::Log4perl::Appender::RRDs – Log to a RRDtool Archive"
---

<p>Log::Log4perl::Appender::RRDs – Log to a RRDtool Archive</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl qw(get_logger);
    use RRDs;
    
    my $DB = "myrrddb.dat";
    
    RRDs::create(
      $DB, "--step=1",
      "DS:myvalue:GAUGE:2:U:U",
      "RRA:MAX:0.5:1:120");
    
    print time(), "\n";
    
    Log::Log4perl-&gt;init(\qq{
      log4perl.category = INFO, RRDapp
      log4perl.appender.RRDapp = Log::Log4perl::Appender::RRDs
      log4perl.appender.RRDapp.dbname = $DB
      log4perl.appender.RRDapp.layout = Log::Log4perl::Layout::PatternLayout
      log4perl.appender.RRDapp.layout.ConversionPattern = N:%m
    });
    
    my $logger = get_logger();
    
    for(10, 15, 20, 25) {
        $logger-&gt;info($_);
        sleep 1;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Log::Log4perl::Appender::RRDs&quot; appenders facilitate writing data to RRDtool round-robin archives via Log4perl. For documentation on RRD and its Perl interface &quot;RRDs&quot; (which comes with the distribution), check out &lt;http://rrdtool.org&gt;.</p>
<p>Messages sent to Log4perl's RRDs appender are expected to be numerical values (ints or floats), which then are used to run a &quot;rrdtool update&quot; command on an existing round-robin database. The name of this database needs to be set in the appender's &quot;dbname&quot; configuration parameter.</p>
<p>If there's more parameters you wish to pass to the &quot;update&quot; method, use the &quot;rrdupd_params&quot; configuration parameter:</p>

<pre>    log4perl.appender.RRDapp.rrdupd_params = --template=in:out
</pre>
<p>To read out the round robin database later on, use &quot;rrdtool fetch&quot; or &quot;rrdtool graph&quot; for graphic displays.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
