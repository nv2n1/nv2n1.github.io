---
title: "CGI::Struct::XS(3)"
name: "cgi-struct-xs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-struct-xs/"
description: "CGI::Struct::XS – Build structures from CGI data. Fast."
---

<p>CGI::Struct::XS – Build structures from CGI data. Fast.</p> <h2>DESCRIPTION</h2>
<p>This module is XS implementation of CGI::Struct. It's fully compatible with CGI::Struct, except for error messages. &quot;CGI::Struct::XS&quot; is 3-15 (5-25 with dclone disabled) times faster than original module.</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI;
  use CGI::Struct::XS;
  my $cgi = CGI-&gt;new;
  my %params = $cgi-&gt;Vars;
  my $struct = build_cgi_struct \%params;
  ...</code></pre><p>Or</p><pre><code>  use Plack::Request;
  use CGI::Struct::XS;
  my $app_or_middleware = sub {
      my $env = shift; # PSGI env
      my $req = Plack::Request-&gt;new($env);
      my $errs = [];
      my $struct = build_cgi_struct $req-&gt;parameters, $errs, { dclone =&gt; 0 };
      ...
  }</code></pre><h2>FUNCTIONS</h2> <h3>build_cgi_struct</h3>
<pre>  $struct = build_cgi_struct \%params;
  
  $struct = build_cgi_struct \%params, \@errs;
   
  $struct = build_cgi_struct \%params, \@errs, \%conf;
</pre>
<p>The only exported function is &quot;build_cgi_struct&quot;. It has three arguments:</p>
<dl> 
<dt>&quot;\%params&quot;</dt> 
<dd>HashRef with input values. Typicaly this is CGI or Plack params hashref</dd> 
<dt>&quot;\@errs&quot;</dt> 
<dd>ArrayRef to store error messages. If it's not defined all parsing errors will be sielently discarded.</dd> 
<dt>&quot;\%conf&quot;</dt> 
<dd>HashRef with parsing optiosn</dd>
</dl>
<p>Following options are supported:</p>
<dl> 
<dt>&quot;nodot&quot;</dt> 
<dd>Treat dot as ordinary character, not hash delimeter</dd> 
<dt>&quot;nullsplit&quot;</dt> 
<dd>Split input values by &quot;\\0&quot; character, useful for old CGI libraries</dd> 
<dt>&quot;dclone&quot;</dt> 
<dd>Store deep clone of value, instead of original value. This opion increase memory consumsion and slows parsing. It's recomended to disable dclone, because in most cases CGI params are used as read-only variables.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CGI::Struct</p>
