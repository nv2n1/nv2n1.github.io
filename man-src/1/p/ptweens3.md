---
title: "ptweens3(1)"
name: "ptweens3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptweens3/"
description: "ptweens3 – Python 3 Pyramid command"
---

<p>ptweens3 – Python 3 Pyramid command</p> <h2>DESCRIPTION</h2>
<p>usage: ptweens3 [-h] [config_uri] [config_vars ...]</p>
<p>Print all implicit and explicit tween objects used by a Pyramid application. The handler output includes whether the system is using an explicit tweens ordering (will be true when the &quot;pyramid.tweens&quot; deployment setting is used) or an implicit tweens ordering (will be true when the &quot;pyramid.tweens&quot; deployment setting is *not* used).</p>
<p>This command accepts one positional argument named &quot;config_uri&quot; which specifies the PasteDeploy config file to use for the interactive shell. The format is &quot;inifile#name&quot;. If the name is left off, &quot;main&quot; will be assumed. Example: &quot;ptweens myapp.ini#main&quot;.</p> <h3>positional arguments:</h3>
<dl> 
<dt>config_uri</dt> 
<dd>The URI to the configuration file.</dd> 
<dt>config_vars</dt> 
<dd>Variables required by the config file. For example, `http_port=%(http_port)s` would expect `http_port=8080` to be passed here.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
