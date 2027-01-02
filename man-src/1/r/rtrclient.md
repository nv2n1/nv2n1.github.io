---
title: "rtrclient(1)"
name: "rtrclient"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtrclient/"
description: "rtrclient – rtr rpki client"
---

<p>rtrclient – rtr rpki client</p> <h2>SYNOPSIS</h2>
<pre><code>rtrclient [-kph] SOCKETS...</code></pre><h2>SOCKETS</h2>
<p><b>tcp</b> [<b>-kpb </b><i>bindaddr</i>] <i>HOST</i> <i>PORT</i> <br/> <b>ssh</b> [<b>-kpb </b><i>bindaddr</i>] <i>HOST</i> <i>PORT</i> <i>USERNAME</i> (<i>PRIVATE_KEY</i>|<i>PASSWORD</i>) [<i>HOST_KEY</i>]</p> <h2>DESCRIPTION</h2>
<p><b>rtrclient</b> connects to an RPKI/RTR cache server and prints prefix, origin AS, and router key updates. <b>rtrclient</b> can use plain tcp or ssh transport to connect to an RPKI/RTR cache server. The amount is not limited and different transport types can be mixed arbitrarily.</p>
<p>For <b>tcp</b> you must specify the <i>HOST</i> and <i>PORT</i>.</p>
<p>For <b>ssh</b> you must specify the <i>HOST</i>, <i>PORT</i>, <i>USERNAME</i> and a file containing the <i>PRIVATE_KEY</i> or a <i>PASSWORD</i>. By default the rtrclient will try to guess which of the two was entered. If you want to explicitly specify this see <b>-w</b> and <b>-s</b>. You may specify a file containing a list of <i>HOST_KEY</i>s, in the well known <b>SSH_KNOWN_HOSTS</b> file format. See <i><a href="/docs/linux/man/8-sshd/">sshd</a>(8)</i> for details.</p> <h2>OPTIONS</h2>
<p><b>-b </b><i>bindaddr</i></p>
<p>Set explicit bind address</p><p><b>-h</b></p><p>Print help message</p><p><b>-k</b></p><p>Print information about router key updates</p><p><b>-p</b></p><p>Print information about prefix and origin AS updates</p><p><b>-s</b></p><p>Print information about connection status updates</p><p><b>-e</b></p><p>Export ROAs after completing synchronisation and exit</p><p><b>-t</b></p><p>Select template for pfx export. May be a build in template (see <b>-l</b>) or a file path to a custom template (see <b>TEMPLATES</b>)</p><p><b>-l</b></p><p>Print available templates and exit. Prints specified templated, when used with -t.</p><p><b>-o</b></p><p>Output file for export</p><p><b>-w</b></p><p>force ssh authentication information to be interpreted as a password</p><p><b>-s</b></p><p>force ssh authentication information to be interpreted as a private key</p> <h2>TEMPLATES</h2>
<p>Templates can be used to export ROA information in a custom format. They are written in the <b>mustache</b>(<i>https://mustache.github.io/</i>) templating language.</p>
<p>A template should contain a section called <b>roas</b> which may contain the variables <b>prefix</b>, <b>length</b>, <b>maxlen</b> and <b>origin</b>. The content of this section is expanded for every entry in the ROA table. The special variable <b>last</b> is true for the last entry of the prefix table. See the json template for a usage example.</p> <h2>EXAMPLES</h2>
<p>Print prefix and origin AS updates from a tcp based server</p>
 <pre>rtrclient tcp -k rpki.example.com 323</pre> 
<p>Print prefix and router key updates from a ssh based server</p>
 <pre>rtrclient ssh -k -p rpki.example.com 22 rtr-ssh ~/.ssh/id_rsa ~/.ssh/known_hosts</pre> 
<p>Use multiple rtr server, print prefix updates for some</p>
 <pre>rtrclient tcp -p rpki.example.com 323 tcp rpki2.example.com 323 ssh -p rpki.example.com 22 rtr-ssh ~/.ssh/id_rsa</pre>
