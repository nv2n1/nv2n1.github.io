---
title: "parsl-visualize(1)"
name: "parsl-visualize"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parsl-visualize/"
description: "parsl-visualize – run parsl web dashboard"
---

<p>parsl-visualize – run parsl web dashboard</p> <h2>DESCRIPTION</h2>
<p>usage: parsl-visualize [-h] [-p PORT] [-d] [-l ADDRESS] [db_path]</p>
<p>Parsl visualization tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>db_path</dt> 
<dd>Database path in the format sqlite:///&lt;absolute_path_to_db&gt;</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-p</b>, <b>--port</b> PORT</dt> 
<dd>Port at which the monitoring Viz Server is hosted. Default: 8080</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debug logging</dd> 
<dt><b>-l</b>, <b>--listen</b> ADDRESS</dt> 
<dd>Choose address to listen for connections on. Default: 127.0.0.1. Choose 0.0.0.0 to listen on all addresses.</dd>
</dl>
