---
title: "reminiscence(6)"
name: "reminiscence"
section: "6"
letter: "r"
url: "/docs/linux/man/6-reminiscence/"
description: "reminiscence – a wrapper around rs with changed defaults"
---

<p>reminiscence – a wrapper around rs with changed defaults</p> <h2>SYNOPSIS</h2>
<pre><code>    reminiscence
    reminiscence --datapath path
    reminiscence --savepath path
    reminiscence --levelnum num
    reminiscence --help</code></pre><h2>DESCRITION</h2>
<p><b>reminiscence</b> is a tiny wrapper for /usr/games/rs, the REminiscence engine. It supports the same options as <b>rs</b>(6). The wrapper bails out if the data directory does not exist. It will also create the save game directory if needed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--datapath</b> <i>path</i></dt> 
<dd>Use <i>path</i> for locating game data. Defaults to <i>.reminiscence/data</i> in user's home directory. <b>reminiscence</b> exits with an error if the directory does not exist.</dd> 
<dt><b>--savepath</b> <i>path</i></dt> 
<dd>Use <i>path</i> for game saves. Defaults to <i>.reminiscence/save</i> in user's home directory. The directory is created if needed.</dd> 
<dt><b>--levelnum</b> <i>num</i></dt> 
<dd>Start from level <i>num</i>. Default is 0.</dd> 
<dt><b>--help</b></dt> 
<dd>Display short usage info.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b>rs</b>(6)</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, 2011 Damyan Ivanov dmn@debian.org</p>
<p>Permission is granted to use this work, with or without modifications, provided that this notice is retained. If we meet some day, and you think this stuff is worth it, you can buy me a beer in return.</p>
