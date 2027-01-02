---
title: "proutes3(1)"
name: "proutes3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-proutes3/"
description: "proutes3 – Python 3 Pyramid command"
---

<p>proutes3 – Python 3 Pyramid command</p> <h2>DESCRIPTION</h2>
<p>usage: proutes3 [-h] [-g GLOB] [-f FORMAT] [config_uri] [config_vars ...]</p>
<p>Print all URL dispatch routes used by a Pyramid application in the order in which they are evaluated. Each route includes the name of the route, the pattern of the route, and the view callable which will be invoked when the route is matched.</p>
<p>This command accepts one positional argument named 'config_uri'. It specifies the PasteDeploy config file to use for the interactive shell. The format is 'inifile#name'. If the name is left off, 'main' will be assumed. Example: 'proutes myapp.ini'.</p> <h3>positional arguments:</h3>
<dl> 
<dt>config_uri</dt> 
<dd>The URI to the configuration file.</dd> 
<dt>config_vars</dt> 
<dd>Variables required by the config file. For example, `http_port=%(http_port)s` would expect `http_port=8080` to be passed here.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-g</b>, <b>--glob</b> GLOB</dt> 
<dd>Display routes matching glob pattern</dd> 
<dt><b>-f</b>, <b>--format</b> FORMAT</dt> 
<dd>Choose which columns to display, this will override the format key in the [proutes] ini section</dd>
</dl>
