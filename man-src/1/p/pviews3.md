---
title: "pviews3(1)"
name: "pviews3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pviews3/"
description: "pviews3 – Python 3 Pyramid command"
---

<p>pviews3 – Python 3 Pyramid command</p> <h2>DESCRIPTION</h2>
<p>usage: pviews3 [-h] [config_uri] [url] [config_vars ...]</p>
<p>Print, for a given URL, the views that might match. Underneath each potentially matching route, list the predicates required. Underneath each route+predicate set, print each view that might match and its predicates.</p>
<p>This command accepts two positional arguments: 'config_uri' specifies the PasteDeploy config file to use for the interactive shell. The format is 'inifile#name'. If the name is left off, 'main' will be assumed. 'url' specifies the path info portion of a URL that will be used to find matching views. Example: 'proutes myapp.ini#main /url'</p> <h3>positional arguments:</h3>
<dl> 
<dt>config_uri</dt> 
<dd>The URI to the configuration file.</dd> 
<dt>url</dt> 
<dd>The path info portion of the URL.</dd> 
<dt>config_vars</dt> 
<dd>Variables required by the config file. For example, `http_port=%(http_port)s` would expect `http_port=8080` to be passed here.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
