---
title: "Log::Report::Minimal::Domain(3)"
name: "log-report-minimal-domain"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-minimal-domain/"
description: "Log::Report::Minimal::Domain – administer one text-domain"
---

<p>Log::Report::Minimal::Domain – administer one text-domain</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Report::Minimal::Domain;
  my $domain = Log::Report::Minimal::Domain-&gt;new(name =&gt; $name);
  # normal usage
  use Log::Report::Optional;       # or Log::Report itself
  my $domain = textdomain $name;   # find config
  textdomain $name, %configure;    # set config, only once.</code></pre><h2>DESCRIPTION</h2>
<p>Read Log::Report::Domain.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>   <pre> -Option--Default
  name    &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>name =&gt; STRING</dt> 
<dd>The name of the textdomain is used in its invocation, but also as (part of) the translation file names, hence please keep it simple and short.</dd>
</dl> <p>example: textdomain name choice</p>
<p>A good choice is to use Perl's distribution name for the domain name. For instance, the domain name for this module would be set this way:</p>

<pre>  use Log::Report 'log-report-optional';
  use Log::Report 'log-report-opt';
</pre> <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>configure</b>(%options)</dt> 
<dd>   <pre> -Option--Default
  where   &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>where =&gt; ARRAY</dt> 
<dd>Specifies the location of the configuration. It is not allowed to configure a domain on more than one location.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>isConfigured</b>()</dt> 
 
<dt>$obj-&gt;<b>name</b>()</dt> 

</dl> <h3>Translating</h3>
<dl> 
<dt>$obj-&gt;<b>interpolate</b>( $msgid, [$args] )</dt> 
<dd>Interpolate the keys used in $msgid from the values in $args. This is handled by the formatter, by default a String::Print instance.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: illegal formatter `$name' at $fn line $line</dt> 
<dd>Cast by <b>configure()</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Optional version 1.08, built on September 08, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2013-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
