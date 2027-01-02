---
title: "fizmo-console(6)"
name: "fizmo-console"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fizmo-console/"
description: "fizmo-console – bare-bone console implementation of the fizmo Z-Maschine Interpreter."
---

<p>fizmo-console – bare-bone console implementation of the fizmo Z-Maschine Interpreter.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fizmo-console [ options ] storyfile</code></pre><h2>DESCRIPTION</h2>
<p><b>fizmo-console</b> is a frontend for the fizmo Z-Machine interpreter—“<b>F</b>imzo <b>i</b>nterprets <b>Z</b>-<b>m</b>achine <b>o</b>pcodes”—which uses only the basic console output and input methods. It will run most of the interactive fiction games aka text adventures written by Infocom or other games which are based on the Z-Machine—currently all versions except version 6 are supported.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message and exit.</dd> 
<dt><b>-ll, --line-length</b></dt> 
<dd>Will set the line length for the current screen. This will enable word-wrapping using the defined screen size.</dd> 
<dt><b>-dh, --disable-hyphenation</b></dt> 
<dd>Disable word hyphenation. Useful for languages other than the supported ones.</dd> 
<dt><b>-ai, --autosave-inputfile</b></dt> 
<dd>Restore game from this file.</dd> 
<dt><b>-ao, --autosave-outputfile</b></dt> 
<dd>Save to this file after single command.  </dd>
</dl> <h2>CREDITS</h2> <h3>ITF — The InfoTaskForce</h3>
<p>All the people who worked on the Z-Machine Specification, in alphabetical order: Chris Tham, David Beazley, David Fillmore, George Janczuk, Graham Nelson, Mark Howell, Matthias Pfaller, Mike Threepoint, Paul David Doherty, Peter Lisle, Russell Hoare and Stefan Jokisch. See http://en.wikipedia.org/wiki/InfoTaskForce<b> for more information.</b></p> <h3>The Frotz authors</h3>
<p>When I really got stuck I peeked into the frotz source. Thanks to Stefan Jokisch, Galen Hazelwood and David Griffith.</p> <h3>Mark Howell</h3>
<p>For the pix2gif code which is used in libdrilbo to parse the infocom .mg1 image files.</p> <h3>People helping with bug fixes, extensions, packaging, translations and more</h3>
<p>in alphabetical order: Andrew Plotkin, B. Watson, Michael Baltes, David Batchelder, David Leverton, Eric Forgeot, Jared Reisinger, irb, Lewis Gentry, Michael Dunlap, Mikko Torvinen, Nikos Chantziaras, Patrick Matthäi, Samuel Verschelde, Stephen Gutknecht, Zachary Kline and the people at MacPorts.</p>

 <h2>SEE ALSO</h2>
<p><b>fizmo-ncursesw(6),</b> <b>fizmo-sdl2(6),</b> <b>frotz(6),</b> <b>xzip(6),</b> <b>jzip(6),</b> <b>inform(1)</b></p>
 <h2>AUTHOR</h2>
<p>Fizmo was written in 2005–2017 by Christoph Ender.</p>
 <h2>BUGS</h2>
<p>Fizmo is in beta stage and will probably still have some bugs. If you stumble upon one, please send an e-mail to fizmo@spellbreaker.org.</p>
