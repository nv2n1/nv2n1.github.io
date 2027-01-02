---
title: "fai-do-scripts(1)"
name: "fai-do-scripts"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fai-do-scripts/"
description: "fai-do-scripts – call configuration scripts"
---

<p>fai-do-scripts – call configuration scripts</p> <h2>SYNOPSIS</h2>
<pre><code>fai-do-scripts [OPTION] DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p>This command is only called internally by FAI and not directly by the user.</p>
<p>fai-do-scripts executes all scripts in DIRECTORY which are also a defined class. If the name of the class is a directory, all scripts that match `&lt;CLASSNAME&gt;/^[0-9][0-9].*' (starting with two digits) in this directory are executed. It is possible to have several scripts of different types (shell, python, ruby, cfengine,...) be executed for one class.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show help, version and summary of options.</dd> 
<dt><b>-L DIR</b></dt> 
<dd>Write log files to DIR.</dd> 
<dt><b>-n</b></dt> 
<dd>Show type of scripts that would be executed, but do not execute them.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>In FAI, fai-do-scripts is used in the following way:</p>
<p> <br/> # fai-do-scripts /fai/scripts</p>
 <h2>NOTES</h2>
<p>The output of the scripts is also written to $LOGDIR/scripts.log. The file $LOGDIR/status.log lists all scripts executed and if they finished with success or failure.</p>
<p>If the variable $FAI_USE_OLD_SCRIPT_LOGS is set to 1, the old style log file names (different name for every type of script) are used. This may be removed in the future.</p> <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). The FAI homepage is http:///fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>Written by Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
