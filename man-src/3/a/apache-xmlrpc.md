---
title: "Apache::XMLRPC(3)"
name: "apache-xmlrpc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-xmlrpc/"
description: "Apache::XMLRPC – serve XML-RPC requests from Apache"
---

<p>Apache::XMLRPC – serve XML-RPC requests from Apache</p> <h2>SYNOPSIS</h2>
<pre><code>   ##
   ##  Directives for your Apache config file.
   ##
   &lt;Location /RPC2&gt;
      SetHandler perl-script
      PerlHandler Apache::XMLRPC
      PerlSetVar XMLRPC_Config /usr/local/apache/xml-rpc/services
   &lt;/Location&gt;
   ##
   ##  In the 'services' file referenced above by 'XMLRPC_Config'
   ##
   sub foo {
      ...
   }
   sub bar {
      ...
   }
   $map = {
      foo   =&gt; \&amp;foo,
      bar   =&gt; \&amp;bar,
   };
   1;</code></pre><h2>DESCRIPTION</h2>
<p><i>Apache::XMLRPC</i> serves Userland XML-RPC requests from Apache/mod_perl using the Frontier::RPC2 module.</p>
<p>Configuring Apache::XMLRPC to work under mod_perl is a two step process. First, you must declare a &quot;&lt;Location&gt;&quot; directive in your Apache configuration file which tells Apache to use the content handler found in the Apache::XMLRPC module and defines a variable which tells the module where to find your services. Then, you must define the services.</p> <h3>Apache Configuration</h3>
<p>Apache configuration is as simple as the &quot;&lt;Location&gt;&quot; directive shown in the synopsis above. Any directive allowed by Apache inside a &quot;&lt;Location&gt;&quot; block is allowed here, but the three lines shown above are required. Pay close attention to the 'PerlSetVar XMLRPC_Config ...' line as this is where you tell Apache where to find your services. This file may reside anywhere accessible by Apache.</p> <h3>Defining Services</h3>
<p>To actually define the XML-RPC routines that will be served, they <i>must</i> reside in the file referenced by the 'PerlSetVar XMLRPC_Config ...' directive in the Apache configuration file. In this file you may place as many Perl subroutines as you like, but only those which are explicitly published will be available to your XML-RPC clients.</p>
<p>To <i>publish</i> a subroutine, it must be included in the hash reference named $map (the hash reference <i>must</i> have this name as this is the variable that the <i>Apache::XMLRPC</i> passes to <i>Frontier::RPC2::serve</i> to actually service each request) The hash reference <i>must</i> be defined in this &quot;services&quot; file.</p>
<p>The keys of the hash are the service names visible to the XML-RPC clients while the hash values are references to the subroutines you wish to make public. There is no requirement that the published service names match those of their associated subroutines, but it does make administration a little easier.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Frontier::RPC2</b>(3)</p>
<p>&lt;http://www.scripting.com/frontier5/xml/code/rpc.html&gt;</p> <h2>AUTHOR</h2>
<p>Ed Hill &lt;ed-hill@uiowa.edu&gt; is the original author.</p>
<p>Tim Peoples &lt;tep@colltech.com&gt; added a few tweaks and all the documentation.</p>
