---
title: "jgmenu_run(1)"
name: "jgmenu_run"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jgmenu_run/"
description: "jgmenu_run – A wrapper for jgmenu"
---

<p>jgmenu_run – A wrapper for jgmenu</p> <h2>SYNOPSIS</h2>
<p>jgmenu_run</p><p>jgmenu_run &lt;command&gt;</p><p>jgmenu_run &lt;option&gt;</p><h2>DESCRIPTION</h2>
<p>Use without command<i> or option</i> to launch menu. If an instance of jgmenu is already running, this will be mapped (=made visible), otherwise a new instances will be started.</p>
<p>Use with command<i> to call any programe in $libexecdir/jgmenu</i> <i>which containis executable programs designed to be run by jgmenu rather</i> <i>than directly by users.</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help<i></i></b></dt> 
<dd>Print help message</dd>
</dl>

<dl> 
<dt><b>--exec-path<i></i></b></dt> 
<dd>Print path to $libexecdir/jgmenu which is where jgmenu commands are installed.</dd>
</dl>
 <h2>EXAMPLES</h2>
<p>Launch menu</p>
<dl> 
 
<dd> <pre>jgmenu_run
<i></i></pre> </dd>
</dl>
<p>Run the following to see all jgmenu_run<i> commands:</i></p>
<dl> 
 
<dd> <pre>ls $(jgmenu_run --exec-path)
<i></i></pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>jgmenu(1)<i></i></dd> 
<dt>•</dt> 
<dd>jgmenututorial(7)<i></i></dd>
</dl> <h2>AUTHORS</h2>
<p>Johan Malm.</p>
