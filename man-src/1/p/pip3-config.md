---
title: "pip3-config(1)"
name: "pip3-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-config/"
description: "pip3-config – description of pip3 config command"
---

<p>pip3-config – description of pip3 config command</p> <h2>DESCRIPTION</h2>
<p>Manage local and global configuration.</p>
<p>Subcommands:</p> <ul> <li>list: List the active configuration (or from the file specified)</li> <li>edit: Edit the configuration file in an editor</li> <li>get: Get the value associated with command.option</li> <li>set: Set the command.option=value</li> <li>unset: Unset the value associated with command.option</li> <li>debug: List the configuration files and values defined under them</li>
</ul><p>Configuration keys should be dot separated command and option name, with the special prefix &quot;global&quot; affecting any command. For example, &quot;pip config set global.index-url &lt;https://example.org/&gt;&quot; would configure the index url for all commands, but &quot;pip config set download.timeout 10&quot; would configure a 10 second timeout only for &quot;pip download&quot; commands.</p>
<p>If none of --user, --global and --site are passed, a virtual environment configuration file is used if one is active and the file exists. Otherwise, all modifications happen to the user file by default.</p>
 <h2>USAGE</h2> 
<pre>python -m pip config [&lt;file-option&gt;] list
python -m pip config [&lt;file-option&gt;] [--editor &lt;editor-path&gt;] edit
python -m pip config [&lt;file-option&gt;] get command.option
python -m pip config [&lt;file-option&gt;] set command.option value
python -m pip config [&lt;file-option&gt;] unset command.option
python -m pip config [&lt;file-option&gt;] debug
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>--editor &lt;editor&gt;</b></dt> 
<dd>Editor to use to edit the file. Uses VISUAL or EDITOR environment variables if not provided. <p>(environment variable: <b>PIP_EDITOR</b>)</p> </dd>
</dl><dl> 
<dt><b>--global</b></dt> 
<dd>Use the system-wide configuration file only <p>(environment variable: <b>PIP_GLOBAL</b>)</p> </dd>
</dl><dl> 
<dt><b>--user</b></dt> 
<dd>Use the user configuration file only <p>(environment variable: <b>PIP_USER</b>)</p> </dd>
</dl><dl> 
<dt><b>--site</b></dt> 
<dd>Use the current environment configuration file only <p>(environment variable: <b>PIP_SITE</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
