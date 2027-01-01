---

title: "devilspie2(1)"
name: "devilspie2"
section: "1"
letter: "d"
url: "/docs/linux/man/1-devilspie2/"
description: "Devilspie2 – perform scripted actions on windows as they are created"
---

<p>Devilspie2 – perform scripted actions on windows as they are created</p> <h2>Description</h2>
<p><b>Devilspie2</b> is a program that detects windows as they are created, and performs scripted actions on them. The scripts are written in Lua, allowing a great deal of customisation.</p>
<p>More details in /usr/share/doc/devilspie2.</p>
 <h2>Options</h2>
<dl> 
<dt>--version</dt> 
<dd>Displays the version of Devilspie2.</dd> 
<dt>--folder folder</dt> 
<dd>Sets the folder where the Lua scripts are loaded from.</dd> 
<dt>--debug</dt> 
<dd>Shows debug information from the Lua scripts. If debug_print is used in the Lua scripts, that output will only be printed to stdout if this option is used.</dd> 
<dt>--emulate</dt> 
<dd>Emulate script behaviour. Using this option only emulates a scripts behaviour, and doesn't affect the windows that the scripts otherwise would modify.</dd> 
<dt>--wnck-version</dt> 
<dd>Show version of the libwnck used. (Only available on GTK3 or later)</dd>
</dl> <h2>Script Commands</h2>
<dl> 
<dt>See the README or the manual linked from the homepage for a detailed description</dt> 
<dd>of the commands recognized by the Lua script.  </dd>
</dl> <h2>Author</h2>
<p><b>Devilspie2</b> was written by Andreas Rönnquist &lt;gusnan@openmailbox.org&gt;, and is based on Devilspie by Ross Burton.</p>
