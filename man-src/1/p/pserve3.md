---
title: "pserve3(1)"
name: "pserve3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pserve3/"
description: "pserve3 – Python 3 Pyramid command"
---

<p>pserve3 – Python 3 Pyramid command</p> <h2>DESCRIPTION</h2>
<p>usage: pserve3 [-h] [-n NAME] [-s SERVER_TYPE] [--server-name SECTION_NAME]</p>
<dl> 
 
<dd>[--reload] [--reload-interval RELOAD_INTERVAL] [-b] [-v] [-q] [config_uri] [config_vars ...]</dd>
</dl>
<p>This command serves a web application that uses a PasteDeploy configuration file for the server and application.</p>
<p>You can also include variable assignments like 'http_port=8080' and then use %(http_port)s in your config files.</p> <h3>positional arguments:</h3>
<dl> 
<dt>config_uri</dt> 
<dd>The URI to the configuration file.</dd> 
<dt>config_vars</dt> 
<dd>Variables required by the config file. For example, `http_port=%(http_port)s` would expect `http_port=8080` to be passed here.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-n</b>, <b>--app-name</b> NAME</dt> 
<dd>Load the named application (default main)</dd> 
<dt><b>-s</b>, <b>--server</b> SERVER_TYPE</dt> 
<dd>Use the named server.</dd> 
<dt><b>--server-name</b> SECTION_NAME</dt> 
<dd>Use the named server as defined in the configuration file (default: main)</dd> 
<dt><b>--reload</b></dt> 
<dd>Use auto-restart file monitor</dd> 
<dt><b>--reload-interval</b> RELOAD_INTERVAL</dt> 
<dd>Seconds between checking files (low number can cause significant CPU usage)</dd> 
<dt><b>-b</b>, <b>--browser</b></dt> 
<dd>Open a web browser to the server url. The server url is determined from the 'open_url' setting in the 'pserve' section of the configuration file.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set verbose level (default 1)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress verbose output</dd>
</dl>
