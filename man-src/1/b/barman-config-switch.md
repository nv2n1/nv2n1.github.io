---
title: "barman-config-switch(1)"
name: "barman-config-switch"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-config-switch/"
description: "barman-config-switch – Barman Sub-Commands"
---

<p>barman-config-switch – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>config-switch
    [ { -h | --help } ]
    SERVER_NAME { --reset | MODEL_NAME }</code></pre><h2>DESCRIPTION</h2>
<p>Apply a set of configuration overrides from the model to a server in Barman. The final configuration will combine or override the server's existing settings with the ones specified in the model. You can reset the server configurations with the <b>--reset</b> argument.</p>
<p><b>Note:</b></p> <p>Only one model can be active at a time for a given server.</p><h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>MODEL_NAME</b></b></dt> 
<dd>Name of the model.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--reset</b></b></dt> 
<dd>Reset the server's configurations.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
