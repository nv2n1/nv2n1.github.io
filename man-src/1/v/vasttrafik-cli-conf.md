---
title: "vasttrafik-cli.conf(1)"
name: "vasttrafik-cli-conf"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vasttrafik-cli-conf/"
description: "vasttrafik-cli.conf – Configuration for trip-vgr and stops"
---

<p>vasttrafik-cli.conf – Configuration for trip-vgr and stops</p>
 <h2>DESCRIPTION</h2>
<p>The file contains the API key to access the Västtrafik API. <br/> key=xxxxxx <br/> Spaces are not allowed. <br/> If no configuration file is found, a key owned by myself is automatically used. <br/> Using your own key will make it keep working if this reaches many users and will let you access usage statistics. It is recommended to obtain one. You can obtain one here: https://developer.vasttrafik.se/apis</p> <h2>PATHS</h2>
<p>XDG_CONFIG_HOME is respected. <br/> In order, the following files will be attempted: ~/.vasttrafik-cli, ~/.config/vasttrafik-cli.conf, /etc/vasttrafik-cli.conf</p> <h2>SEE ALSO</h2>
<p><b>trip-vgr(1),stops(1)</b></p> <h2>WEB</h2>
<p><b>https://codeberg.org/ltworf/vasttrafik-cli</b></p>
 <h2>AUTHOR</h2>
<pre>Salvo &quot;LtWorf&quot; Tomaselli &lt;tiposchi@tiscali.it&gt;</pre>
