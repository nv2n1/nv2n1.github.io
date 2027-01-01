---
title: "Perlbal::Plugin::FlvStreaming(3)"
name: "perlbal-plugin-flvstreaming"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-plugin-flvstreaming/"
description: "Perlbal::Plugin::FlvStreaming – Enable FLV streaming with reverse proxy"
---

<p>Perlbal::Plugin::FlvStreaming – Enable FLV streaming with reverse proxy</p> <h2>DESCRIPTION</h2>
<p>This plugin enable FLV streaming by modifying headers and prepending FLV header to the body.</p> <h2>SYNOPSIS</h2>
<pre><code>    LOAD FlvStreaming
    
    CREATE SERVICE flv_proxy
      SET role    = reverse_proxy
      SET plugins = FlvStreaming
    ENABLE flv_proxy</code></pre><h2>LICENSE</h2>
<p>This plugin is part of the Perlbal distribution, and as such can be distributed under the same licence terms as the rest of Perlbal.</p>
