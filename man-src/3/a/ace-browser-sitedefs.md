---
title: "Ace::Browser::SiteDefs(3)"
name: "ace-browser-sitedefs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-browser-sitedefs/"
description: "Ace::Browser::SiteDefs – Access to AceBrowser configuration files"
---

<p>Ace::Browser::SiteDefs – Access to AceBrowser configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Ace;
  use Ace::Browser::AceSubs;
  use CGI qw(:standard);
  my $configuration = Configuration;
  my $docroot  = $configuration-&gt;Docroot;
  my @pictures = @{$configuration-&gt;Pictures};
  my %displays = %{$configuration-&gt;Displays};
  my $coderef  = $configuration-&gt;Url_mapper;
  $coderef-&gt;($param1,$param2);</code></pre><h2>DESCRIPTION</h2>
<p>Ace::Browser::SiteDefs evaluates an AceBrowser configuration file and returns a configuration object (&quot;config object&quot; for short). A config object is a bag of dynamically-generated methods, derived from the scalar variables, arrays, hashes and subroutines in the configuration file.</p>
<p>The config object methods are a canonicalized form of the configuration file variables, in which the first character of the method is uppercase, and subsequent characters are lower case. For example, if the configuration variable was $ROOT, the method will be $config_object-&gt;Root.</p> <h3>Working with Configuration Objects</h3>
<p>To fetch a configuration object, use the Ace::Browser::AceSubs <b>Configuration()</b> function. This will return a configuration object for the current database:</p>

<pre>  $config_object = Configuration();
</pre>
<p>Thereafter, it's just a matter of making the proper method calls.</p>

<pre>   If the Configuration file is a....    The method call returns a...
   ----------------------------------    ----------------------------
   Scalar variable                       Scalar
   Array variable                        Array reference
   Hash variable                         Hash reference
   Subroutine                            Code reference
</pre>
<p>If a variable is not defined, the corresponding method will return undef.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Object, Ace::Browser::AceSubs, Ace::Browsr::SearchSubs, the README.ACEBROWSER file.</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
