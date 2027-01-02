---
title: "alfred-gpsd(8)"
name: "alfred-gpsd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-alfred-gpsd/"
description: "alfred-gpsd – Alfred GPS distribution server"
---

<p>alfred-gpsd – Alfred GPS distribution server</p> <h2>SYNOPSIS</h2>
<pre><code>alfred-gpsd [options]</code></pre><h2>DESCRIPTION</h2>
<p>alfred-gpsd can be used to distribute GPS location information over your batman-adv mesh network. It reads the current location from gpsd, or a fixed location from the command line, and distributes this information via alfred. By gathering this local information, any alfred-gpsd node can get location information about other nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a brief help message.</dd> 
<dt><b>-u</b>, <b>--unix-path</b> <i>path</i></dt> 
<dd>path to unix socket used for alfred server communication.</dd> 
<dt><b>-s</b>, <b>--server</b></dt> 
<dd>Start up in server mode. This server will read the current location from gpsd and set it in alfred via unix socket. The alfred server must run too to get this information set.</dd> 
<dt><b>-l</b>, <b>--location &lt;lat&gt;,&lt;lon&gt;,&lt;alt&gt;</b></dt> 
<dd>Rather than read the current location from gpsd, use a fixed location.</dd> 
<dt><b>-g</b>, <b>--gpsd server[:port[:device]]</b></dt> 
<dd>Specify the server hostname and optional port of where gpsd is listening. Additionally, a specific device connected to gpsd can be specified.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start an alfred-gpsd server which is fetching GPS data from the local gpsd. <br/> <b> alfred-gpsd -s</b></p>
<p>Start an alfred-gpsd server with a fixed location <br/> <b> alfred-gpsd -s -l 48.858222,2.2945,358</b></p>
<p>To get a list of GPS locations, in JSON format: <br/> <b> alfred-gpsd</b></p>
<pre>[
  { &quot;source&quot; : &quot;f6:00:48:13:d3:1e&quot;, &quot;tpv&quot; : {&quot;class&quot;:&quot;TPV&quot;,&quot;tag&quot;:&quot;RMC&quot;,
    &quot;device&quot;:&quot;/dev/ttyACM0&quot;,&quot;mode&quot;:3,&quot;time&quot;:&quot;2013-10-01T10:43:20.000Z&quot;,
    &quot;ept&quot;:0.005,&quot;lat&quot;:52.575485000,&quot;lon&quot;:-1.339716667,&quot;alt&quot;:122.500,
    &quot;epx&quot;:10.199,&quot;epy&quot;:15.720,&quot;epv&quot;:31.050,&quot;track&quot;:0.0000,&quot;speed&quot;:0.010,
    &quot;climb&quot;:0.000,&quot;eps&quot;:31.44} },
  { &quot;source&quot; : &quot;8e:4c:77:b3:65:b4&quot;, &quot;tpv&quot; : {&quot;class&quot;:&quot;TPV&quot;,
    &quot;device&quot;:&quot;command line&quot;,&quot;time&quot;:&quot;2013-10-01T10:43:05.129Z&quot;,
    &quot;lat&quot;:48.858222,&quot;lon&quot;:2.2945,&quot;alt&quot;:358.000000,&quot;mode&quot;:3}
  }
]</pre> <h2>SEE ALSO</h2>
<p><b>alfred</b>(8), <b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8) <b><a href="/docs/linux/man/5-gpsd_json/">gpsd_json</a>(5)</b></p> <h2>AUTHOR</h2>
<p>alfred-gpsd and this Manual page was written by Andrew Lunn &lt;andrew@lunn.ch&gt;</p>
