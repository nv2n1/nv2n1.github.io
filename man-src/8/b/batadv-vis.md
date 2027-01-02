---
title: "batadv-vis(8)"
name: "batadv-vis"
section: "8"
letter: "b"
url: "/docs/linux/man/8-batadv-vis/"
description: "batadv-vis – batman-adv visualization server"
---

<p>batadv-vis – batman-adv visualization server</p> <h2>SYNOPSIS</h2>
<pre><code>batadv-vis [options]</code></pre><h2>DESCRIPTION</h2>
<p>batadv-vis can be used to visualize your batman-adv mesh network. It read the neighbor information and local client table and distributes this information via alfred in the network. By gathering this local information, any vis node can get the whole picture of the network.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a brief help message.</dd> 
<dt><b>-u</b>, <b>--unix-path</b> <i>path</i></dt> 
<dd>path to unix socket used for alfred server communication.</dd> 
<dt><b>-i</b>, <b>--interface</b> <i>iface</i></dt> 
<dd>Specify the batman-adv interface configured on the system (default: bat0)</dd> 
<dt><b>-s</b>, <b>--server</b></dt> 
<dd>Start up in server mode. This server will read the neighbor and client information from batman-adv every 10 seconds and set it in alfred via unix socket. The alfred server must run too to get this information set.</dd> 
<dt><b>-f</b>, <b>--format</b> <i>format</i></dt> 
<dd>Specify the output format for client mode (either &quot;json&quot;, &quot;jsondoc&quot; or &quot;dot&quot;)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start an batadv-vis server which is fetching the information for bat0: <br/> <b> batadv-vis -i bat0 -s</b></p>
<p>To get a graphviz-compatible vis output: <br/> <b> batadv-vis</b></p>
<pre>     digraph {
             subgraph &quot;cluster_fe:f0:00:00:04:01&quot; {
                     &quot;fe:f0:00:00:04:01&quot;
             }
             &quot;fe:f0:00:00:04:01&quot; -&gt; &quot;fe:f0:00:00:05:01&quot; [label=&quot;1.000&quot;]
             &quot;fe:f0:00:00:04:01&quot; -&gt; &quot;fe:f0:00:00:03:01&quot; [label=&quot;1.004&quot;]
             &quot;fe:f0:00:00:04:01&quot; -&gt; &quot;00:00:43:05:00:04&quot; [label=&quot;TT&quot;]
             &quot;fe:f0:00:00:04:01&quot; -&gt; &quot;fe:f1:00:00:04:01&quot; [label=&quot;TT&quot;]
             subgraph &quot;cluster_fe:f0:00:00:02:01&quot; {
                     &quot;fe:f0:00:00:02:01&quot;
             }
             &quot;fe:f0:00:00:02:01&quot; -&gt; &quot;fe:f0:00:00:03:01&quot; [label=&quot;1.000&quot;]
             &quot;fe:f0:00:00:02:01&quot; -&gt; &quot;fe:f0:00:00:01:01&quot; [label=&quot;1.008&quot;]
             &quot;fe:f0:00:00:02:01&quot; -&gt; &quot;fe:f0:00:00:08:01&quot; [label=&quot;1.000&quot;]
             &quot;fe:f0:00:00:02:01&quot; -&gt; &quot;fe:f1:00:00:02:01&quot; [label=&quot;TT&quot;]
             &quot;fe:f0:00:00:02:01&quot; -&gt; &quot;00:00:43:05:00:02&quot; [label=&quot;TT&quot;]
             subgraph &quot;cluster_fe:f0:00:00:08:01&quot; {
                     &quot;fe:f0:00:00:08:01&quot;
             }
     [...]
     }</pre>
<p>To get a json vis output: <br/> <b> batadv-vis -f json</b></p>
<pre>     { &quot;primary&quot; : &quot;fe:f0:00:00:04:01&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:04:01&quot;, &quot;neighbor&quot; : &quot;fe:f0:00:00:05:01&quot;, &quot;label&quot; : &quot;1.000&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:04:01&quot;, &quot;neighbor&quot; : &quot;fe:f0:00:00:03:01&quot;, &quot;label&quot; : &quot;1.008&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:04:01&quot;, &quot;gateway&quot; : &quot;00:00:43:05:00:04&quot;, &quot;label&quot; : &quot;TT&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:04:01&quot;, &quot;gateway&quot; : &quot;fe:f1:00:00:04:01&quot;, &quot;label&quot; : &quot;TT&quot; }
     { &quot;primary&quot; : &quot;fe:f0:00:00:02:01&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:02:01&quot;, &quot;neighbor&quot; : &quot;fe:f0:00:00:03:01&quot;, &quot;label&quot; : &quot;1.000&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:02:01&quot;, &quot;neighbor&quot; : &quot;fe:f0:00:00:01:01&quot;, &quot;label&quot; : &quot;1.016&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:02:01&quot;, &quot;neighbor&quot; : &quot;fe:f0:00:00:08:01&quot;, &quot;label&quot; : &quot;1.000&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:02:01&quot;, &quot;gateway&quot; : &quot;fe:f1:00:00:02:01&quot;, &quot;label&quot; : &quot;TT&quot; }
     { &quot;router&quot; : &quot;fe:f0:00:00:02:01&quot;, &quot;gateway&quot; : &quot;00:00:43:05:00:02&quot;, &quot;label&quot; : &quot;TT&quot; }
     { &quot;primary&quot; : &quot;fe:f0:00:00:08:01&quot; }
     [...]</pre>
<p>To get output where the complete document is json: <br/> <b> batadv-vis -f jsondoc</b></p>
<pre>     {
       &quot;source_version&quot; : &quot;2013.3.0-14-gcd34783&quot;,
       &quot;algorithm&quot; : 4,
       &quot;vis&quot; : [
         { &quot;primary&quot; : &quot;fe:f0:00:00:04:01&quot;,
           &quot;neighbors&quot; : [
              { &quot;router&quot; : &quot;fe:f0:00:00:04:01&quot;,
                &quot;neighbor&quot; : &quot;fe:f0:00:00:05:01&quot;,
                &quot;metric&quot; : &quot;1.000&quot; },
              { &quot;router&quot; : &quot;fe:f0:00:00:04:01&quot;,
                &quot;neighbor&quot; : &quot;fe:f0:00:00:03:01&quot;,
                &quot;metric&quot; : &quot;1.008&quot; }
           ],
           &quot;clients&quot; : [
              &quot;00:00:43:05:00:04&quot;,
              &quot;fe:f1:00:00:04:01&quot;
           ]
         },
         { &quot;primary&quot; : &quot;fe:f0:00:00:02:01&quot;,
           &quot;neighbors&quot; : [
              { &quot;router&quot; : &quot;fe:f0:00:00:02:01&quot;,
                &quot;neighbor&quot; : &quot;fe:f0:00:00:03:01&quot;,
       	 &quot;metric&quot; : &quot;1.000&quot; },
              { &quot;router&quot; : &quot;fe:f0:00:00:02:01&quot;,
                &quot;neighbor&quot; : &quot;fe:f0:00:00:01:01&quot;,
                &quot;metric&quot; : &quot;1.016&quot; },
              { &quot;router&quot; : &quot;fe:f0:00:00:02:01&quot;,
                &quot;neighbor&quot; : &quot;fe:f0:00:00:08:01&quot;,
                &quot;metric&quot; : &quot;1.000&quot; }
           ],
           &quot;clients&quot; : [
             &quot;fe:f1:00:00:02:01&quot;,
             &quot;00:00:43:05:00:02&quot;
           ]
         },
         { &quot;primary&quot; : &quot;fe:f0:00:00:08:01&quot;,
     [...]
</pre> <h2>SEE ALSO</h2>
<p><b>alfred</b>(8), <b><a href="/docs/linux/man/8-batctl/">batctl</a></b>(8)</p> <h2>AUTHOR</h2>
<p>batadv-vis was written by Simon Wunderlich &lt;sw@simonwunderlich.de&gt;.</p>
<p>This manual page was written by Simon Wunderlich &lt;sw@simonwunderlich.de&gt; and Sven Eckelmann &lt;sven@open-mesh.com&gt;.</p>
