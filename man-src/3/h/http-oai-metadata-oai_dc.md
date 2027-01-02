---
title: "HTTP::OAI::Metadata::OAI_DC(3)"
name: "http-oai-metadata-oai_dc"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-metadata-oai_dc/"
description: "HTTP::OAI::Metadata::OAI_DC – Easy access to OAI Dublin Core"
---

<p>HTTP::OAI::Metadata::OAI_DC – Easy access to OAI Dublin Core</p> <h2>DESCRIPTION</h2>
<p>HTTP::OAI::Metadata::OAI_DC provides a simple interface to parsing and generating OAI Dublin Core (&quot;oai_dc&quot;).</p> <h2>SYNOPSIS</h2>
<pre><code>        use HTTP::OAI::Metadata::OAI_DC;
        my $md = new HTTP::OAI::Metadata(
                dc=&gt;{title=&gt;['Hello, World!','Hi, World!']},
        );
        # Prints "Hello, World!"
        print $md-&gt;dc-&gt;{title}-&gt;[0], "\n";
        my $xml = $md-&gt;metadata();
        $md-&gt;metadata($xml);</code></pre><h2>NOTE</h2>
<p>HTTP::OAI::Metadata::OAI_DC will automatically (and silently) convert OAI version 1.x oai_dc records into OAI version 2.0 oai_dc records.</p>
