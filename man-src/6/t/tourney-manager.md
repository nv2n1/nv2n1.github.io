---
title: "tourney-manager(6)"
name: "tourney-manager"
section: "6"
letter: "t"
url: "/docs/linux/man/6-tourney-manager/"
description: "tourney-manager – perl interface to run chess engine tourneys"
---

<p>tourney-manager – perl interface to run chess engine tourneys</p> <h2>SYNOPSIS</h2>
<pre><code>tourney-manager configfiles</code></pre><h2>DESCRIPTION</h2>
<p><b>tourney-manager</b> helps you to run chess engine tournaments easyly.</p>
<p>Running Tournaments:</p>
<p>1. Create a directory in which the tourneymanager can put all his temporary files, configuration and results.</p>
<p>2. Then create the configuration files. Look at /usr/share/doc/tourney-manager/example.conf which is supplied along with the tourney manager. Copy this to the tourney directory,it is rather well commented.</p>
<p>More tuning has to be done to specify non standard chess engines. The example-engine.conf has some standard engines set. The settings have to be tuned according your system.</p>
<p>Example for an UCI engine:</p>
<p><b>example-engines.conf:</b></p>
<p>engine = Glaurung2 bin = /home/username/chess/tourney/glau.sh</p>
<p><b>glau.sh:</b></p>
<p>#!/bin/bash /usr/games/polyglot /home/username/chess/tourney/glaurung.ini</p>
<p><b>glaurung.ini:</b></p>
<p>[PolyGlot]</p>
<p>EngineDir = . EngineCommand = /usr/games/glaurung</p>
<p>Log = false LogFile = glaurung.log</p>
<p>Resign = true ResignScore = 600</p>
<p>[Engine]</p>
<p>Hash = 64 OwnBook = false Threads = 1</p>

<p>3. Start the tourney manager <b>tourney-manager</b> The tourney manager uses an interactive command shell. To start up quickly,the following sequence of commands should be enough:</p>
<p> <br/> create <br/> print <br/> start</p>
<p> <br/> Help about commands is available by 'help' and 'help &lt;command&gt;'.</p>

 <h2>OPTIONS</h2>
<p>This program just takes the configfile as an option.</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/tourney-manager/example.conf,</b> and <b>/usr/share/doc/tourney-manager/example-engines.conf.</b></p> <h2>AUTHOR</h2>
<p>tourney-manager was written by Holger Ruckdeschel &lt;holger@hoicher.de&gt;.</p>
<p>This manual page was written by Oliver Korff &lt;ok@xynyx.de&gt;, for the Debian project (but may be used by others).</p>
