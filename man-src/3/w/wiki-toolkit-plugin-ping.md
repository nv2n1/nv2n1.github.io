---
title: "Wiki::Toolkit::Plugin::Ping(3)"
name: "wiki-toolkit-plugin-ping"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-plugin-ping/"
description: "Wiki::Toolkit::Plugin::Ping – \"ping\" various services when nodes are written"
---

<p>Wiki::Toolkit::Plugin::Ping – &quot;ping&quot; various services when nodes are written</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit::Plugin::Ping;
  my $ping = Wiki::Toolkit::Plugin::Ping-&gt;new( 
            node_to_url =&gt; 'http://mywiki/$node',
            services =&gt; {
                    "geourl" =&gt; 'http://geourl.org/ping?p=$url'
            },
            agent    =&gt; "My Wiki ping agent",
  );
  $wiki-&gt;register_pugin( plugin =&gt; $ping );</code></pre><h2>DESCRIPTION</h2>
<p>A plug-in for Wiki::Toolkit sites, which will &quot;ping&quot; various external services when a node is written. A list of the services to ping, and where in their URLs to add the URL of the node, are supplied when the plugin is created.</p>
<p>You need to tell it how to turn a node into a URL (node_to_url), and what services to ping (services). You can optionally pass a custom user-agent string</p> <h2>AUTHOR</h2>
<p>The Wiki::Toolkit team (http://www.wiki-toolkit.org/)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2004 I. P. Williams (ivorw_openguides [at] xemaps {dot} com). Copyright (C) 2006-2009 the Wiki::Toolkit team (http://www.wiki-toolkit.org/) All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Plugin, OpenGuides</p>
