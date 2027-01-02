---
title: "OpenGuides::Test(3)"
name: "openguides-test"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-test/"
description: "OpenGuides::Test – Methods to help test OpenGuides applications."
---

<p>OpenGuides::Test – Methods to help test OpenGuides applications.</p> <h2>DESCRIPTION</h2>
<p>Provides methods to help when writing tests for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpenGuides;
  use OpenGuides::Test;
  OpenGuides::Test::refresh_db();
  my $config = OpenGuides::Test-&gt;make_basic_config;
  $config-&gt;default_language( "nl" );
  my $guide = OpenGuides-&gt;new( config =&gt; $config );
  OpenGuides::Test-&gt;write_data(
                                guide      =&gt; $guide,
                                node       =&gt; "Crabtree Tavern",
                                os_x       =&gt; 523465,
                                os_y       =&gt; 177490,
                                categories =&gt; "Pubs",
                              );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>make_basic_config</b></dt> 
<dd> <pre>  my $config = OpenGuides::Test-&gt;make_basic_config;
  $config-&gt;default_language( &quot;nl&quot; );
    </pre> <p>Makes an OpenGuides::Config object with needed fields pre-filled. You can mess with it as you like then.</p> </dd> 
<dt><b>write_data</b></dt> 
<dd> <pre>  my $config = OpenGuides::Test-&gt;make_basic_config;
  my $guide = OpenGuides-&gt;new( config =&gt; $config );
  OpenGuides::Test-&gt;write_data(
                                guide      =&gt; $guide,
                                node       =&gt; &quot;Crabtree Tavern&quot;,
                                os_x       =&gt; 523465,
                                os_y       =&gt; 177490,
                                categories =&gt; &quot;Pubs\r\nPub Food&quot;,
                              );
    </pre> <p>This method calls the &quot;make_cgi_object&quot; method to make its CGI object; you can supply values for any key mentioned there. You should supply them exactly as they would come from a CGI form, eg lines in a textarea are separated by &quot;\r\n&quot;.</p> <p>This method will automatically grab the checksum from the database, so even if the node already exists your data will still be written. If you don't want this behaviour (for example, if you're testing edit conflicts) then pass in a true value to the &quot;omit_checksum&quot; parameter:</p>  <pre>  OpenGuides::Test-&gt;write_data(
                                guide         =&gt; $guide,
                                node          =&gt; &quot;Crabtree Tavern&quot;,
                                omit_checksum =&gt; 1,
                              );
    </pre> <p>If you want to grab the output, pass a true value to &quot;return_output&quot;:</p>  <pre>  my $output = OpenGuides::Test-&gt;write_data(
                                             guide        =&gt; $guide,
                                             node         =&gt; &quot;Crabtree Tavern&quot;,
                                             return_output =&gt; 1,
                                           );
    </pre> <p>Similarly, if you pass a true value to &quot;return_tt_vars&quot;, the return value will be the variables which would have been passed to the template for output:</p>  <pre>  my %vars = OpenGuides::Test-&gt;write_data(
                                             guide        =&gt; $guide,
                                             node         =&gt; &quot;Crabtree Tavern&quot;,
                                             return_tt_vars =&gt; 1,
                                           );
    </pre> </dd> 
<dt><b>make_cgi_object</b></dt> 
<dd> <pre>  my $q = OpenGuides::Test-&gt;make_cgi_object;
    </pre> <p>You can supply values for the following keys: &quot;content&quot;, &quot;categories&quot;, &quot;locales&quot;, &quot;node_image&quot;, &quot;node_image_licence&quot;, &quot;node_image_copyright&quot;, &quot;node_image_url&quot;, &quot;phone&quot;, &quot;fax&quot;, &quot;website&quot;, &quot;hours_text&quot;, &quot;address&quot;, &quot;postcode&quot;, &quot;map_link&quot;, &quot;os_x&quot;, &quot;os_y&quot;, &quot;osie_x&quot;, &quot;osie_y&quot;, &quot;latitude&quot;, &quot;longitude&quot;, &quot;summary&quot;, &quot;username&quot;, &quot;comment&quot;, &quot;edit_type&quot;. You should supply them exactly as they would come from a CGI form, eg lines in a textarea are separated by &quot;\r\n&quot;.</p> </dd> 
<dt><b>refresh_db</b></dt> 
<dd> <pre>  Openguides::Test::refresh_db();
    </pre> <p>Unlink the existing SQLite database t/node.db and Plucene/Lucy indexes. Then create a new SQLite database t/node.db</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (C) 2004-2013 The OpenGuides Project.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
