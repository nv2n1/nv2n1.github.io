---
title: "prequest3(1)"
name: "prequest3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prequest3/"
description: "prequest3 – Python 3 Pyramid command"
---

<p>prequest3 – Python 3 Pyramid command</p> <h2>DESCRIPTION</h2>
<p>usage: prequest3 [-h] [-n NAME] [--header NAME:VALUE] [-d]</p>
<dl> 
 
<dd>[-m {GET,HEAD,POST,PUT,PATCH,DELETE,PROPFIND,OPTIONS}] [-l LOGIN] [config_uri] [path_info] [config_vars ...]</dd>
</dl>
<p>Submit a HTTP request to a web application.</p>
<p>This command makes an artificial request to a web application that uses a PasteDeploy (.ini) configuration file for the server and application.</p>
<p>Use &quot;prequest config.ini /path&quot; to request &quot;/path&quot;.</p>
<p>Use &quot;prequest <b>--method</b>=<i>POST</i> config.ini <i>/path</i> &lt; data&quot; to do a POST with the given request body.</p>
<p>Use &quot;prequest <b>--method</b>=<i>PUT</i> config.ini <i>/path</i> &lt; data&quot; to do a PUT with the given request body.</p>
<p>Use &quot;prequest <b>--method</b>=<i>PATCH</i> config.ini <i>/path</i> &lt; data&quot; to do a PATCH with the given request body.</p>
<p>Use &quot;prequest <b>--method</b>=<i>OPTIONS</i> config.ini /path&quot; to do an OPTIONS request.</p>
<p>Use &quot;prequest <b>--method</b>=<i>PROPFIND</i> config.ini /path&quot; to do a PROPFIND request.</p>
<p>If the path is relative (doesn't begin with &quot;/&quot;) it is interpreted as relative to &quot;/&quot;. The path passed to this script should be URL-quoted. The path can be succeeded with a query string (e.g. '/path?a=1&amp;=b2').</p>
<p>The variable &quot;environ['paste.command_request']&quot; will be set to &quot;True&quot; in the request's WSGI environment, so your application can distinguish these calls from normal requests.</p> <h3>positional arguments:</h3>
<dl> 
<dt>config_uri</dt> 
<dd>The URI to the configuration file.</dd> 
<dt>path_info</dt> 
<dd>The path of the request.</dd> 
<dt>config_vars</dt> 
<dd>Variables required by the config file. For example, `http_port=%(http_port)s` would expect `http_port=8080` to be passed here.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-n</b>, <b>--app-name</b> NAME</dt> 
<dd>Load the named application from the config file (default 'main')</dd> 
<dt><b>--header</b> NAME:VALUE</dt> 
<dd>Header to add to request (you can use this option multiple times)</dd> 
<dt><b>-d</b>, <b>--display-headers</b></dt> 
<dd>Display status and headers before the response body</dd> 
<dt><b>-m</b>, <b>--method</b> {GET,HEAD,POST,PUT,PATCH,DELETE,PROPFIND,OPTIONS}</dt> 
<dd>Request method type (GET, POST, PUT, PATCH, DELETE, PROPFIND, OPTIONS)</dd> 
<dt><b>-l</b>, <b>--login</b> LOGIN</dt> 
<dd>HTTP basic auth username:password pair</dd>
</dl>
