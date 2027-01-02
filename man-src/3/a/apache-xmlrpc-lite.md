---
title: "Apache::XMLRPC::Lite(3)"
name: "apache-xmlrpc-lite"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-xmlrpc-lite/"
description: "Apache::XMLRPC::Lite – mod_perl-based XML-RPC server with minimum configuration"
---

<p>Apache::XMLRPC::Lite – mod_perl-based XML-RPC server with minimum configuration</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>httpd.conf (Location), directory-based access</dt> 
<dd> <pre>  &lt;Location /mod_xmlrpc&gt;
    SetHandler perl-script
    PerlHandler Apache::XMLRPC::Lite
    PerlSetVar dispatch_to &quot;/Your/Path/To/Deployed/Modules, Module::Name, Module::method&quot;
    PerlSetVar options &quot;compress_threshold =&gt; 10000&quot;
  &lt;/Location&gt;
    </pre> </dd> 
<dt>httpd.conf (Files), file-based access</dt> 
<dd> <pre>  &lt;FilesMatch &quot;\.xmlrpc$&quot;&gt;
    SetHandler perl-script
    PerlHandler Apache::XMLRPC::Lite
    PerlSetVar dispatch_to &quot;/Your/Path/To/Deployed/Modules, Module::Name, Module::method&quot;
    PerlSetVar options &quot;compress_threshold =&gt; 10000&quot;
  &lt;/FilesMatch&gt;
    </pre> </dd> 
<dt>.htaccess, directory-based access</dt> 
<dd> <pre>  SetHandler perl-script
  PerlHandler Apache::XMLRPC::Lite
  PerlSetVar dispatch_to &quot;/Your/Path/To/Deployed/Modules, Module::Name, Module::method&quot;
  PerlSetVar options &quot;compress_threshold =&gt; 10000&quot;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This Apache Perl module provides the ability to add support for XML-RPC protocol with easy configuration (either in .conf or in .htaccess file). This functionality should give you lightweight option for hosting SOAP services and greatly simplify configuration aspects. This module inherites functionality from XMLRPC::Transport::HTTP::Apache component of XMLRPC::Lite module.</p> <h2>CONFIGURATION</h2>
<p>The module can be placed in &lt;Location&gt;, &lt;Directory&gt;, &lt;Files&gt;, &lt;FilesMatch&gt; directives in main server configuration areas or directly in .htaccess file.</p>
<p>All parameters should be quoted and can be separated with commas or spaces for lists (&quot;a, b, c&quot;) and with 'wide arrows' and commas for hash parameters (&quot;key1 =&gt; value1, key2 =&gt; value2&quot;).</p>
<p>All options that you can find in XMLRPC::Transport::HTTP::Apache component are available for configuration. Here is the description of most important ones.</p>
<dl> 
<dt>dispatch_to (LIST)</dt> 
<dd>Specifies path to directory that contains Perl modules you'd like to give access to, or just list of modules (for preloaded modules).  <pre>  PerlSetVar dispatch_to &quot;/Your/Path/To/Deployed/Modules, Module::Name, Module::method&quot;
    </pre> </dd> 
<dt>options (HASH)</dt> 
<dd>Specifies list of options for your module, for example threshold for compression. Future versions will support more options. See XMLRPC::Transport::HTTP documentation for other options.  <pre>  PerlSetVar options &quot;compress_threshold =&gt; 10000&quot;
    </pre> </dd>
</dl> <h2>METHODS/SUBROUTINES</h2> <h3>server</h3>
<pre> my $server = Apache::XMLRPC::Lite-&gt;server();
</pre>
<p>Returns the server object.</p>
<p>Useful if you need to manipulate the server object from your code.</p> <h3>handle</h3>
<p>Request handler. Called by apache.</p> <h2>DEPENDENCIES</h2>
<pre> XMLRPC::Lite
 mod_perl
</pre> <h2>SEE ALSO</h2>
<pre> XMLRPC::Transport::HTTP::Apache for implementation details,
 XMLRPC::Lite for general information, and
 F&lt;examples/server/mod_xmlrpc.htaccess&gt; for .htaccess example
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
