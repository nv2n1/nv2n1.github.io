---
title: "AppConfig::Args(3)"
name: "appconfig-args"
section: "3"
letter: "a"
url: "/docs/linux/man/3-appconfig-args/"
description: "AppConfig::Args – Perl5 module for reading command line arguments."
---

<p>AppConfig::Args – Perl5 module for reading command line arguments.</p> <h2>SYNOPSIS</h2>
<pre><code>    use AppConfig::Args;
    my $state   = AppConfig::State-&gt;new(\%cfg);
    my $cfgargs = AppConfig::Args-&gt;new($state);
    $cfgargs-&gt;parse(\@args);            # read args</code></pre><h2>OVERVIEW</h2>
<p>AppConfig::Args is a Perl5 module which reads command line arguments and uses the options therein to update variable values in an AppConfig::State object.</p>
<p>AppConfig::File is distributed as part of the AppConfig bundle.</p> <h2>DESCRIPTION</h2> <h3>USING THE AppConfig::Args MODULE</h3>
<p>To import and use the AppConfig::Args module the following line should appear in your Perl script:</p>

<pre>    use AppConfig::Args;
</pre>
<p>AppConfig::Args is used automatically if you use the AppConfig module and create an AppConfig::Args object through the <b>parse()</b> method.</p>
<p>AppConfig::File is implemented using object-oriented methods. A new AppConfig::Args object is created and initialised using the <b>new()</b> method. This returns a reference to a new AppConfig::File object. A reference to an AppConfig::State object should be passed in as the first parameter:</p>

<pre>    my $state   = AppConfig::State-&gt;new();
    my $cfgargs = AppConfig::Args-&gt;new($state);
</pre>
<p>This will create and return a reference to a new AppConfig::Args object.</p> <h3>PARSING COMMAND LINE ARGUMENTS</h3>
<p>The parse() method is used to read a list of command line arguments and update the STATE accordingly. A reference to the list of arguments should be passed in.</p>

<pre>    $cfgargs-&gt;parse(\@ARGV);
</pre>
<p>If the method is called without a reference to an argument list then it will examine and manipulate @ARGV.</p>
<p>If the PEDANTIC option is turned off in the AppConfig::State object, any parsing errors (invalid variables, unvalidated values, etc) will generate warnings, but not cause the method to return. Having processed all arguments, the method will return 1 if processed without warning or 0 if one or more warnings were raised. When the PEDANTIC option is turned on, the method generates a warning and immediately returns a value of 0 as soon as it encounters any parsing error.</p>
<p>The method continues parsing arguments until it detects the first one that does not start with a leading dash, '-'. Arguments that constitute values for other options are not examined in this way.</p> <h2>FUTURE DEVELOPMENT</h2>
<p>This module was developed to provide backwards compatibility (to some degree) with the preceeding App::Config module. The argument parsing it provides is basic but offers a quick and efficient solution for those times when simple option handling is all that is required.</p>
<p>If you require more flexibility in parsing command line arguments, then you should consider using the AppConfig::Getopt module. This is loaded and used automatically by calling the AppConfig <b>getopt()</b> method.</p>
<p>The AppConfig::Getopt module provides considerably extended functionality over the AppConfig::Args module by delegating out the task of argument parsing to Johan Vromans' Getopt::Long module. For advanced command-line parsing, this module (either Getopt::Long by itself, or in conjunction with AppConfig::Getopt) is highly recommended.</p> <h2>AUTHOR</h2>
<p>Andy Wardley, &lt;abw@wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2007 Andy Wardley. All Rights Reserved.</p>
<p>Copyright (C) 1997,1998 Canon Research Centre Europe Ltd.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>AppConfig, AppConfig::State, AppConfig::Getopt, Getopt::Long</p>
