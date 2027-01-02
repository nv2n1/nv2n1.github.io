---
title: "mapserv(1)"
name: "mapserv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapserv/"
description: "mapserv – mapserver CGI interface"
---

<p>mapserv – mapserver CGI interface</p> <h2>SYNOPSIS</h2>
<pre><code>mapserv
[-v | [-nh] QUERY_STRING=" QUERY_STRING" ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mapserv</b> provides commandline access to the MapServer CGI interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Display mapserver version and build options.</dd> 
<dt><b>-nh</b></dt> 
<dd>Suppress HTTP headers.</dd> 
<dt><b>QUERY_STRING</b>=&quot;<i>QUERY_STRING</i>&quot;</dt> 
<dd>CGI QUERY_STRING parameter, e.g. QUERY_STRING=&quot;MAP=/home/user/wfs.map&amp;SERVICE=WFS&amp;REQUEST=GetCapabilities&quot;</dd>
</dl> <h2>EXAMPLE</h2>
<p>The CGI interface can be tested at the commandline by using the &quot;QUERY_STRING&quot; switch, such as:</p>

<pre>       mapserv &quot;QUERY_STRING=map=/home/user/wms.map&amp;mode=map&quot;
      </pre>
<p>To suppress the HTTP headers, you can use the &quot;<b>-nh</b>&quot; switch, such as:</p>

<pre>       mapserv -nh &quot;QUERY_STRING=map=/home/user/wms.map&amp;mode=map&quot;
      </pre>
<p>To save the output into an image file, use the pipe command such as:</p>

<pre>       mapserv -nh &quot;QUERY_STRING=map=/home/user/wms.map&amp;mode=map&quot; &gt; test.png
      </pre> <h2>SEE ALSO</h2><p> MapServer CGI Documentation ⟨http://mapserver.org/cgi/index.html⟩</p>
