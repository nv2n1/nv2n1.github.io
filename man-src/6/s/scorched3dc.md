---
title: "scorched3dc(6)"
name: "scorched3dc"
section: "6"
letter: "s"
url: "/docs/linux/man/6-scorched3dc/"
description: "scorched3dc – Scorched 3D game client"
---

<p>scorched3dc – Scorched 3D game client</p> <h2>SYNTAX</h2>
<p><b>scorched3dc [<i>options</i>]</b></p> <h2>DESCRIPTION</h2>
<p>This program is a free (GPL) 3D game based heavily on the classic DOS game Scorched Earth &quot;The Mother Of All Games&quot;. Scorched3D adds amongst other new features a 3D island environment and LAN and internet play.</p> <h2>OPTIONS</h2>
<p>The following options are supported.</p>
<dl> 
<dt><b>-allowexceptions</b></dt> 
<dd>Allows any program exceptions to be thrown (core dumps)</dd> 
<dt><b>-connect &lt;string&gt;</b></dt> 
<dd>The name of the server to connect to, starts a NET/LAN client</dd> 
<dt><b>-exittime &lt;int&gt;</b></dt> 
<dd>The time after a which the client will exit (Default: 0, that means off).</dd> 
<dt><b>-loadsave &lt;string&gt;</b></dt> 
<dd>Continues a scorched 3d client game, requires the name of the saved game.</dd> 
<dt><b>-password &lt;string&gt;</b></dt> 
<dd>The password of the NET/LAN server.</dd> 
<dt><b>-settingsdir &lt;string&gt;</b></dt> 
<dd>The directory in the user's home directory that the scorched3d settings are stored in (Default: .scorched3d).</dd> 
<dt><b>-startclient &lt;string&gt;</b></dt> 
<dd>Starts a scorched 3d client, requires the name of the client settings file, e.g. data/singlecustom.xml.</dd> 
<dt><b>-startcustom &lt;string&gt;</b></dt> 
<dd>Starts a scorched 3d client. Uses the last custom game made (Default: off).</dd>
</dl> <h2>AUTHORS</h2>
<p>Scorched3D has been written by Gavin Camp &lt;gcamp@scorched3d.co.uk&gt;. This man page was written by Bruno &quot;Fuddl&quot; Kleinert &lt;fuddl@debian.org&gt; for the Debian GNU/Linux distribution (but it may be used by others).</p>
