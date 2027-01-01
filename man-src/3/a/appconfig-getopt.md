---
title: "AppConfig::Getopt(3)"
name: "appconfig-getopt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-appconfig-getopt/"
description: "AppConfig::Getopt – Perl5 module for processing command line arguments via delegation to Getopt::Long."
---

<p>AppConfig::Getopt – Perl5 module for processing command line arguments via delegation to Getopt::Long.</p> <h2>SYNOPSIS</h2>
<pre><code>    use AppConfig::Getopt;
    my $state  = AppConfig::State-&gt;new(\%cfg);
    my $getopt = AppConfig::Getopt-&gt;new($state);
    $getopt-&gt;parse(\@args);            # read args</code></pre><h2>OVERVIEW</h2>
<p>AppConfig::Getopt is a Perl5 module which delegates to Johan Vroman's Getopt::Long module to parse command line arguments and update values in an AppConfig::State object accordingly.</p>
<p>AppConfig::Getopt is distributed as part of the AppConfig bundle.</p> <h2>DESCRIPTION</h2> <h3>USING THE AppConfig::Getopt MODULE</h3>
<p>To import and use the AppConfig::Getopt module the following line should appear in your Perl script:</p>

<pre>    use AppConfig::Getopt;
</pre>
<p>AppConfig::Getopt is used automatically if you use the AppConfig module and create an AppConfig::Getopt object through the <b>getopt()</b> method.</p>
<p>AppConfig::Getopt is implemented using object-oriented methods. A new AppConfig::Getopt object is created and initialised using the <b>new()</b> method. This returns a reference to a new AppConfig::Getopt object. A reference to an AppConfig::State object should be passed in as the first parameter:</p>

<pre>    my $state  = AppConfig::State-&gt;new();
    my $getopt = AppConfig::Getopt-&gt;new($state);
</pre>
<p>This will create and return a reference to a new AppConfig::Getopt object.</p> <h3>PARSING COMMAND LINE ARGUMENTS</h3>
<p>The parse() method is used to read a list of command line arguments and update the state accordingly.</p>
<p>The first (non-list reference) parameters may contain a number of configuration strings to pass to Getopt::Long::Configure. A reference to a list of arguments may additionally be passed or @ARGV is used by default.</p>

<pre>    $getopt-&gt;parse();                       # uses @ARGV
    $getopt-&gt;parse(\@myargs);
    $getopt-&gt;parse(qw(auto_abbrev debug));  # uses @ARGV
    $getopt-&gt;parse(qw(debug), \@myargs);
</pre>
<p>See Getopt::Long for details of the configuartion options available.</p>
<p>A Getopt::Long specification string is constructed for each variable defined in the AppConfig::State. This consists of the name, any aliases and the ARGS value for the variable.</p>
<p>These specification string are then passed to Getopt::Long, the arguments are parsed and the values in the AppConfig::State updated.</p>
<p>See AppConfig for information about using the AppConfig::Getopt module via the <b>getopt()</b> method.</p> <h2>AUTHOR</h2>
<p>Andy Wardley, &lt;abw@wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2007 Andy Wardley. All Rights Reserved.</p>
<p>Copyright (C) 1997,1998 Canon Research Centre Europe Ltd.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Many thanks are due to Johan Vromans for the Getopt::Long module. He was kind enough to offer assistance and access to early releases of his code to enable this module to be written.</p> <h2>SEE ALSO</h2>
<p>AppConfig, AppConfig::State, AppConfig::Args, Getopt::Long</p>
