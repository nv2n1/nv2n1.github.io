---
title: "Env::Sanctify(3)"
name: "env-sanctify"
section: "3"
letter: "e"
url: "/docs/linux/man/3-env-sanctify/"
description: "Env::Sanctify – Lexically scoped sanctification of %ENV"
---

<p>Env::Sanctify – Lexically scoped sanctification of %ENV</p> <h2>VERSION</h2>
<p>version 1.12</p> <h2>SYNOPSIS</h2>
<pre><code>  my $sanctify = Env::Sanctify-&gt;sanctify( sanctify =&gt; [ '^POE' ] );
  # do some stuff, fork some processes etc.
  $sanctify-&gt;restore
  {
    my $sanctify = Env::Sanctify-&gt;sanctify( env =&gt; { POE_TRACE_DEFAULT =&gt; 1 } );
    # do some stuff, fork some processes etc.
  }
  # out of scope, %ENV is back to normal</code></pre><h2>DESCRIPTION</h2>
<p>Env::Sanctify is a module that provides lexically scoped manipulation and sanctification of %ENV.</p>
<p>You can specify that it alter or add additional environment variables or remove existing ones according to a list of matching regexen.</p>
<p>You can then either &quot;restore&quot; the environment back manually or let the object fall out of scope, which automagically restores.</p>
<p>Useful for manipulating the environment that forked processes and sub-processes will inherit.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;sanctify&quot;</dt> 
<dd>Creates an Env::Sanctify object. Takes two optional arguments:  <pre>  'env', a hashref of env vars to add to %ENV;
  'sanctify', an arrayref of regex pattern strings to match against current %ENV vars;
    </pre> <p>Any %ENV var that matches a &quot;sanctify&quot; regex is removed from the resultant %ENV.</p> </dd>
</dl> <h2>METHODs</h2>
<dl> 
<dt>&quot;restore&quot;</dt> 
<dd>Explicitly restore the previous %ENV. This is called automagically when the object is &quot;DESTROY&quot;ed, for instance, when it goes out of scope.</dd>
</dl> <h2>CAVEATS</h2>
<p>It has been reported that redefining the Env::Sanctify object causes unexpected behaviour.</p>

<pre>  use strict;
  use warnings;
  use Env::Sanctify;
  $ENV{TEST} = 'Test thing';
  my $sanctify = Env::Sanctify-&gt;sanctify( sanctify =&gt; [ 'TEST' ] );
  printf &quot;My ENV{TEST}: %s\n&quot;, $ENV{TEST};
  $sanctify = Env::Sanctify-&gt;sanctify( env =&gt; { TEST =&gt; 'Other answer' } );
  printf &quot;My ENV{TEST}: %s\n&quot;, $ENV{TEST};
</pre>
<p>This script outputs:</p>

<pre>  My ENV{TEST}:
  My ENV{TEST}: Test thing
</pre> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Chris Williams.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
