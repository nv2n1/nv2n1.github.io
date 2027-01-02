---
title: "Apache2::Status(3)"
name: "apache2-status"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-status/"
description: "Apache2::Status – Embedded interpreter status information"
---

<p>Apache2::Status – Embedded interpreter status information</p> <h2>Synopsis</h2>
<pre><code>  &lt;Location /perl-status&gt;
      # disallow public access
      Order Deny, Allow
      Deny from all
      Allow from 127.0.0.1
      SetHandler modperl
      PerlOptions +GlobalRequest
      PerlResponseHandler Apache2::Status
  &lt;/Location&gt;
  or
  &lt;Location /perl-status&gt;
      # disallow public access
      Order Deny, Allow
      Deny from all
      Allow from 127.0.0.1
      SetHandler perl-script
      PerlResponseHandler Apache2::Status
  &lt;/Location&gt;</code></pre><h2>Description</h2>
<p>The &quot;Apache2::Status&quot; module provides some information about the status of the Perl interpreter embedded in the server.</p>
<p>Configure like so:</p>

<pre>  &lt;Location /perl-status&gt;
      # disallow public access
      Order Deny, Allow
      Deny from all
      Allow from 127.0.0.1
      SetHandler modperl
      PerlOptions +GlobalRequest
      PerlResponseHandler Apache2::Status
  &lt;/Location&gt;
</pre>
<p>Notice that under the &quot;modperl&quot; core handler the <i>Environment</i> menu option will show only the environment under that handler. To see the environment seen by handlers running under the &quot;perl-script&quot; core handler, configure &quot;Apache2::Status&quot; as:</p>

<pre>  &lt;Location /perl-status&gt;
      # disallow public access
      Order Deny, Allow
      Deny from all
      Allow from 127.0.0.1
      SetHandler perl-script
      PerlResponseHandler Apache2::Status
  &lt;/Location&gt;
</pre>
<p>Other modules can &quot;plugin&quot; a menu item like so:</p>

<pre>  require Apache2::Module;
  Apache2::Status-&gt;menu_item(
      'DBI' =&gt; &quot;DBI connections&quot;, #item for Apache::DBI module
      sub {
          my ($r, $q) = @_; #request and CGI objects
          my (@strings);
          push @strings,  &quot;blobs of html&quot;;
          return \@strings;     #return an array ref
      }
  ) if Apache2::Module::loaded('Apache2::Status');
</pre>
<p><b>WARNING</b>: &quot;Apache2::Status&quot; must be loaded before these modules via the &quot;PerlModule&quot; or &quot;PerlRequire&quot; directives (or from <i>startup.pl</i>).</p>
<p>A very common setup might be: <br/> Perl Module B::TerseSize</p>

<pre>  &lt;Location /perl-status&gt;
      SetHandler perl-script
      PerlResponseHandler Apache2::Status
      PerlSetVar StatusOptionsAll On
      PerlSetVar StatusDeparseOptions &quot;-p -sC&quot;
  &lt;/Location&gt;
</pre>
<p>due to the implementation of Apache2::Status::noh_fileline in B::TerseSize, you must load B::TerseSize first.</p> <h2>Options</h2> <h3>&quot;StatusOptionsAll&quot;</h3>
<p>This single directive will enable all of the options described below.</p>

<pre>  PerlSetVar StatusOptionsAll On
</pre> <h3>&quot;StatusDumper&quot;</h3>
<p>When browsing symbol tables, the values of arrays, hashes and scalars can be viewed via &quot;Data::Dumper&quot; if this configuration variable is set to &quot;On&quot;:</p>

<pre>  PerlSetVar StatusDumper On
</pre> <h3>&quot;StatusPeek&quot;</h3>
<p>With this option &quot;On&quot; and the &quot;Apache::Peek&quot; module installed, functions and variables can be viewed ala &quot;Devel::Peek&quot; style:</p>

<pre>  PerlSetVar StatusPeek On
</pre> <h3>&quot;StatusLexInfo&quot;</h3>
<p>With this option &quot;On&quot; and the &quot;B::LexInfo&quot; module installed, subroutine lexical variable information can be viewed.</p>

<pre>  PerlSetVar StatusLexInfo On
</pre> <h3>&quot;StatusDeparse&quot;</h3>
<p>With this option &quot;On&quot; subroutines can be &quot;deparsed&quot;.</p>

<pre>  PerlSetVar StatusDeparse On
</pre>
<p>Options can be passed to &quot;B::Deparse::new&quot; like so:</p>

<pre>  PerlSetVar StatusDeparseOptions &quot;-p -sC&quot;
</pre>
<p>See the &quot;B::Deparse&quot; manpage for details.</p> <h3>&quot;StatusTerse&quot;</h3>
<p>With this option &quot;On&quot;, text-based op tree graphs of subroutines can be displayed, thanks to &quot;B::Terse&quot;.</p>

<pre>  PerlSetVar StatusTerse On
</pre> <h3>&quot;StatusTerseSize&quot;</h3>
<p>With this option &quot;On&quot; and the &quot;B::TerseSize&quot; module installed, text-based op tree graphs of subroutines and their size can be displayed. See the &quot;B::TerseSize&quot; docs for more info.</p>

<pre>  PerlSetVar StatusTerseSize On
</pre> <h3>&quot;StatusTerseSizeMainSummary&quot;</h3>
<p>With this option &quot;On&quot; and the &quot;B::TerseSize&quot; module installed, a <i>&quot;Memory Usage&quot;</i> will be added to the &quot;Apache2::Status&quot; main menu. This option is disabled by default, as it can be rather cpu intensive to summarize memory usage for the entire server. It is strongly suggested that this option only be used with a development server running in &quot;-X&quot; mode, as the results will be cached.</p>

<pre>  PerlSetVar StatusTerseSizeMainSummary On
</pre> <h3>&quot;StatusGraph&quot;</h3>
<p>When &quot;StatusDumper&quot; is enabled, another link <i>&quot;OP Tree Graph&quot;</i> will be present with the dump if this configuration variable is set to &quot;On&quot;:</p>

<pre>  PerlSetVar StatusGraph
</pre>
<p>This requires the B module (part of the Perl compiler kit) and &quot;B::Graph&quot; (version 0.03 or higher) module to be installed along with the &quot;dot&quot; program.</p>
<p>Dot is part of the graph visualization toolkit from AT&amp;T: http://www.graphviz.org/.</p>
<p><b>WARNING</b>: Some graphs may produce very large images, some graphs may produce no image if &quot;B::Graph&quot;'s output is incorrect.</p> <h3>&quot;Dot&quot;</h3>
<p>Location of the dot program for &quot;StatusGraph&quot;, if other than <i>/usr/bin</i> or <i>/usr/local/bin</i></p> <h3>&quot;GraphDir&quot;</h3>
<p>Directory where &quot;StatusGraph&quot; should write it's temporary image files. Default is &quot;$ServerRoot/logs/b_graphs&quot;.</p> <h2>Prerequisites</h2>
<p>The &quot;Devel::Symdump&quot; module, version 2.00 or higher.</p>
<p>Other optional functionality requirements: &quot;B::Deparse&quot; - 0.59, &quot;B::Fathom&quot; - 0.05, &quot;&quot;B::Graph&quot;&quot; - 0.03.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>See Also</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Apache</b>(3), <b>Devel::Symdump</b>(3), <b>Data::Dumper</b>(3), <a href="/docs/linux/man/3-b/">B</a>(3), &quot;B::Graph&quot;(3), mod_perl 2.0 documentation.</p> <h2>Authors</h2>
<p>Doug MacEachern with contributions from Stas Bekman</p>
