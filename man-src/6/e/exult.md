---
title: "exult(6)"
name: "exult"
section: "6"
letter: "e"
url: "/docs/linux/man/6-exult/"
description: "exult – an engine for running Ultima VII"
---

<p>exult – an engine for running Ultima VII</p>
 <h2>SYNOPSIS</h2>
<pre><code>exult [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Exult</b> is an engine built for running Ultima VII. It started its life as a map-browser for Ultima VII and has evolved from there, thanks to the open source-model and contributions of time and code from many people.</p>
<p>You cannot use <b>Exult</b> without game data files. At present, the only finished games are Origin's Ultima VII: The Black Gate and Ultima VII, Part 2: The Serpent Isle. In any case, both Ultima VII's are some of the best computer Role-Playing-Games made to date. Check your local computer dealer's bargain bin or an online auction site. Ultima VII can still be purchased for only a few dollars. Run out and buy it!</p>
<p>There is a world editor available to create your own games: Exult Studio. Check the <b>exult</b> homepage (URL below) for more information.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show the available command-line options</dd> 
<dt>-v, --version</dt> 
<dd>Display (detailed) <b>Exult</b> version information</dd> 
<dt>-c <i>configfile</i></dt> 
<dd>Specify an alternate configuration file to load</dd> 
<dt>--bg</dt> 
<dd>Skip the main <b>Exult</b> menu and run Black Gate</dd> 
<dt>--si</dt> 
<dd>Skip the main <b>Exult</b> menu and run Serpent Isle</dd> 
<dt>--nomenu</dt> 
<dd>Skip the game menu for BG/SI</dd> 
<dt>--buildmap <i>type</i></dt> 
<dd>Create a fullsize map of the current gameworld. If <i>type</i> = 0, paint all roofs. If <i>type</i> = 0, skip second-floor roofs. If <i>type</i> = 2, don't paint any roofs. You also need to specify --bg or --si.</dd> 
<dt>--nocrc</dt> 
<dd>Skip the CRC check of the .flx datafiles. Only use this if you modified them yourself without recompiling <b>exult</b>  </dd>
</dl> <h2>FILES</h2>
<p>See the README supplied with <b>exult</b> for information on this (Note: you NEED this configuration file to set up and run the game).</p>
 <h2>NOTES</h2>
<p>For more help and information with <b>exult</b> go to:</p>
<dl> 
<dt>https://exult.info/</dt> 
 
<dt>https://sourceforge.net/projects/exult/</dt> 

</dl>
<p>Ultima itself remains the property of Origin Systems, Inc. Ultima VII (The Black Gate) is copyright Origin Systems, Inc. Ultima VII (The Serpent Isle) is copyright Origin Systems, Inc. The Exult Team is in no way affiliated with Origin Systems, Inc., Electronic Arts, and those companies probably neither know nor care about <b>Exult</b>. Don't go bugging them if you have problems. Bug the Exult Team instead.</p>
 <h2>BUGS</h2>
<p>There are always bugs. Please report them at:</p>
<dl> 
<dt>https://github.com/exult/exult/issues</dt> 
<dd>(be sure to mention information about your operating system, and which version of <b>exult</b> you are running)  </dd>
</dl> <h2>AUTHOR</h2>
<p>The Exult Team</p>
