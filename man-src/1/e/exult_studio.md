---
title: "exult_studio(1)"
name: "exult_studio"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exult_studio/"
description: "exult_studio – a world editor for Exult"
---

<p>exult_studio – a world editor for Exult</p>
 <h2>SYNOPSIS</h2>
<pre><code>exult_studio [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>exult_studio</b> can be used to view graphics and map snippets of Exult games. Used in conjunction with <b>exult</b> the map can be changed as well.</p>
<p>Currently it is not feasable to create a game from scratch. You must point <b>exult_studio</b> at an existing game instead, either via the <b>-d</b> commandline option (see below), or by selecting <i>Open</i> <i>static...</i> in the <i>File</i> menu. The latter will pop up a file requester, where you can choose an appropriate directory.</p>
<p>Once an appropriate directory has been located, a tree of game files is displayed to the left of the main window, while the currently selected file is viewed in detail to the right. At the moment, the following types of files are supported:</p>
 <h3>Shape files</h3>
<p><i>Shapes</i> are the basic graphical elements of the game. Each shape has one or more frames that typically represent different states or angles of the same thing. E.g. a button shape could have frames for pressed, and released; a character could have frames depicting her sitting, standing up facing one way, or another, swinging a punch, etc.</p>
<p>When a shape file is selected, the right part of the main window will show frame zero of the shapes contained therein. Shapes can be selected by clicking, which will show there number, number of frames, and name if known. Other frames can be viewed by changing the frame number.</p>
 <h3>Map files</h3>
<p>These files contain so called <i>chunks</i> that serve as templates in the final map. The chunks of the selected map file are shown to the right of the main window.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>DIRECTORY</i></dt> 
<dd>specifies <i>DIRECTORY</i> as the game base directory.</dd> 
<dt><b>-x</b> <i>DIRECTORY</i></dt> 
<dd>tells <b>exult_studio</b> to look in DIRECTORY for its user-interface specification. This option is only useful to developers.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/exult/exult_studio.glade</b></dt> 
<dd>Default location of the user-interface specification.  </dd>
</dl> <h2>NOTES</h2>
<p>For more help and information with <b>exult_studio</b> go to:</p>
<dl> 
<dt>http://exult.sourceforge.net/</dt> 
 
<dt>http://sourceforge.net/projects/exult/</dt> 

</dl>
<p>Editing a copyrighted game may or may not be allowed. Please exercise caution.</p>
 <h2>BUGS</h2>
<p>Closing the directory selector (via Ok or Cancel) induces a crash. Double clicking the directory works, just move the selector out of the way after that.</p>
<p>Invalid arguments to commandline options will not be taken lightly. Avoid that for now.</p>
<p>More bugs? Surely! Please report them at: <br/> http://sourceforge.net/bugs/?group_id=2335 <br/> (Be sure to mention information about your operating system, and which version of <b>exult_studio</b> you are running!)</p>
 <h2>AUTHORS</h2>
<p>The Exult Team</p>
 <h2>HISTORY</h2>
<p><b>exult_studio</b> started it's life as a map-browser for Ultima VII and has evolved from there, thanks to the open source-model, and contributions of time and code from many people.</p>
 <h2>SEE ALSO</h2>
<p><b>exult</b>(6)</p>
