---
title: "AppConfig::CGI(3)"
name: "appconfig-cgi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-appconfig-cgi/"
description: "AppConfig::CGI – Perl5 module for processing CGI script parameters."
---

<p>AppConfig::CGI – Perl5 module for processing CGI script parameters.</p> <h2>SYNOPSIS</h2>
<pre><code>    use AppConfig::CGI;
    my $state = AppConfig::State-&gt;new(\%cfg);
    my $cgi   = AppConfig::CGI-&gt;new($state);
    $cgi-&gt;parse($cgi_query);
    $cgi-&gt;parse();               # looks for CGI query in environment</code></pre><h2>OVERVIEW</h2>
<p>AppConfig::CGI is a Perl5 module which implements a CGI interface to AppConfig. It examines the QUERY_STRING environment variable, or a string passed explicitly by parameter, which represents the additional parameters passed to a CGI query. This is then used to update variable values in an AppConfig::State object accordingly.</p>
<p>AppConfig::CGI is distributed as part of the AppConfig bundle.</p> <h2>DESCRIPTION</h2> <h3>USING THE AppConfig::CGI MODULE</h3>
<p>To import and use the AppConfig::CGI module the following line should appear in your Perl script:</p>

<pre>    use AppConfig::CGI;
</pre>
<p>AppConfig::CGI is used automatically if you use the AppConfig module and create an AppConfig::CGI object through the <b>cgi()</b> method. AppConfig::CGI is implemented using object-oriented methods. A new AppConfig::CGI object is created and initialised using the <b>new()</b> method. This returns a reference to a new AppConfig::CGI object. A reference to an AppConfig::State object should be passed in as the first parameter:</p>

<pre>    my $state = AppConfig::State-&gt;new(); 
    my $cgi   = AppConfig::CGI-&gt;new($state);
</pre>
<p>This will create and return a reference to a new AppConfig::CGI object.</p> <h3>PARSING CGI QUERIES</h3>
<p>The parse() method is used to parse a CGI query which can be specified explicitly, or is automatically extracted from the &quot;QUERY_STRING&quot; CGI environment variable. This currently limits the module to only supporting the GET method.</p>
<p>See AppConfig for information about using the AppConfig::CGI module via the <b>cgi()</b> method.</p> <h2>AUTHOR</h2>
<p>Andy Wardley, &quot;&lt;abw@wardley.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2007 Andy Wardley. All Rights Reserved.</p>
<p>Copyright (C) 1997,1998 Canon Research Centre Europe Ltd.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>AppConfig, AppConfig::State</p>
