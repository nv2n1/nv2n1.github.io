---
title: "pyro5-httpgateway(1)"
name: "pyro5-httpgateway"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyro5-httpgateway/"
description: "pyro5-httpgateway – Pyro http gateway command line launcher."
---

<p><b>pyro5-httpgateway </b>- Pyro http gateway command line launcher. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code> pyro5-httpgateway [-h] [-H HOST] [-c CORS] [-p PORT] [-e EXPOSE] [-g GATEWAYKEY] [-t TIMEOUT]</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple command line to easily get a http gateway server running.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b><b>-H</b> <i>HOST</i>, <b>--host</b> <i>HOST</i></b></dt> 
<dd>hostname to bind server on (default=localhost)</dd> 
<dt><b><b>-c</b> <i>CORS</i>, <b>--cors</b> <i>CORS</i></b></dt> 
<dd>Allow cross origin domain/url</dd> 
<dt><b><b>-p</b> <i>PORT</i>, <b>--port</b> <i>PORT</i></b></dt> 
<dd>port to bind server on (default=8080) <b>-e</b> <i>EXPOSE</i>, <b>--expose</b> <i>EXPOSE</i> a regex of object names to expose (default=http.) <b>-g</b> <i>GATEWAYKEY</i>, <b>--gatewaykey</b> <i>GATEWAYKEY</i> the api key to use to connect to the gateway itself <b>-t</b> <i>TIMEOUT</i>, <b>--timeout</b> <i>TIMEOUT</i> Pyro timeout value to use (COMMTIMEOUT setting, default=0.000000)</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Irmen de Jong &lt;irmen@razorvine.net&gt;</p>
<p>This manual page was written by Bo YU &lt;tsu.yubo@gmail.com&gt;</p>
