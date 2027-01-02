---
title: "Flickr::API::Reflection(3)"
name: "flickr-api-reflection"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flickr-api-reflection/"
description: "Flickr::API::Reflection – An interface to the flickr.reflection.* methods."
---

<p>Flickr::API::Reflection – An interface to the flickr.reflection.* methods.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Flickr::API::Reflection;
  my $api = Flickr::API::Reflection-&gt;new({'consumer_key' =&gt; 'your_api_key'});</code></pre><p>or</p><pre><code>  my $api = Flickr::API::Reflection-&gt;import_storable_config($config_file);
  my @methods = $api-&gt;methods_list();
  my %methods = $api-&gt;methods_hash();
  my $method = $api-&gt;get_method('flickr.reflection.getMethodInfo');</code></pre><h2>DESCRIPTION</h2>
<p>This object encapsulates the flickr reflection methods.</p>
<p>&quot;Flickr::API::Reflection&quot; is a subclass of Flickr::API, so you can access all of Flickr's reflection goodness while ignoring the nitty-gritty of setting up the conversation.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>&quot;methods_list&quot;</dt> 
<dd>Returns an array of Flickr's API methods.</dd> 
<dt>&quot;methods_hash&quot;</dt> 
<dd>Returns a hash of Flickr's API methods.</dd> 
<dt>&quot;get_method&quot;</dt> 
<dd>Returns a hash reference to a description of the method from Flickr.</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2015, Louis B. Moore</p>
<p>This program is released under the Artistic License 2.0 by The Perl Foundation.</p> <h2>SEE ALSO</h2>
<p>Flickr::API. Flickr &lt;http://www.flickr.com/&gt;, &lt;http://www.flickr.com/services/api/&gt; &lt;https://github.com/iamcal/perl-Flickr-API&gt;</p>
