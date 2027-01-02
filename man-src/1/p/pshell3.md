---
title: "pshell3(1)"
name: "pshell3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pshell3/"
description: "pshell3 – Python 3 Pyramid command"
---

<p>pshell3 – Python 3 Pyramid command</p> <h2>DESCRIPTION</h2>
<p>usage: pshell3 [-h] [-p PYTHON_SHELL] [-l] [--setup SETUP]</p>
<dl> 
 
<dd>[config_uri] [config_vars ...]</dd>
</dl>
<p>Open an interactive shell with a Pyramid app loaded. This command accepts one positional argument named &quot;config_uri&quot; which specifies the PasteDeploy config file to use for the interactive shell. The format is &quot;inifile#name&quot;. If the name is left off, the Pyramid default application will be assumed. Example: &quot;pshell myapp.ini#main&quot;.</p>
<p>If you do not point the loader directly at the section of the ini file containing your Pyramid application, the command will attempt to find the app for you. If you are loading a pipeline that contains more than one Pyramid application within it, the loader will use the last one.</p> <h3>positional arguments:</h3>
<dl> 
<dt>config_uri</dt> 
<dd>The URI to the configuration file.</dd> 
<dt>config_vars</dt> 
<dd>Variables required by the config file. For example, `http_port=%(http_port)s` would expect `http_port=8080` to be passed here.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-p</b>, <b>--python-shell</b> PYTHON_SHELL</dt> 
<dd>Select the shell to use. A list of possible shells is available using the <b>--list-shells</b> option.</dd> 
<dt><b>-l</b>, <b>--list-shells</b></dt> 
<dd>List all available shells.</dd> 
<dt><b>--setup</b> SETUP</dt> 
<dd>A callable that will be passed the environment before it is made available to the shell. This option will override the 'setup' key in the [pshell] ini section.</dd>
</dl>
