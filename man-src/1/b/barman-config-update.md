---
title: "barman-config-update(1)"
name: "barman-config-update"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-config-update/"
description: "barman-config-update – Barman Sub-Commands"
---

<p>barman-config-update – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>config-update
    [ { -h | --help } ]
    STRING</code></pre><h2>DESCRIPTION</h2>
<p>Create or update the configurations for servers and/or models in Barman. The parameter should be a JSON string containing an array of documents. Each document must include a <b>scope</b> key, which can be either server or model, and either a <b>server_name</b> or <b>model_name</b> key, depending on the scope value. Additionally, the document should include other keys representing Barman configuration options and their desired values.</p>
<p><b>Note:</b></p> <p>The barman <b>config-update</b> command writes configuration options to a file named <b>.barman.auto.conf</b>, located in the <b>barman_home</b> directory. This configuration file has higher precedence and will override values from the global Barman configuration file (usually <b>/etc/barman.conf</b>) and from any included files specified in <b>configuration_files_directory</b> (typically files in <b>/etc/barman.d</b>). Be aware of this if you decide to manually modify configuration options in those files later.</p><h2>PARAMETERS</h2> <dl> 
<dt><b><b>STRING</b></b></dt> 
<dd>List of JSON formatted string.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h2>EXAMPLE</h2>
<p><b>JSON_STRING='[{“scope”: “server”, “server_name”: “my_server”, “archiver”:</b> <b>“on”, “streaming_archiver”: “off”}]'</b></p> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
