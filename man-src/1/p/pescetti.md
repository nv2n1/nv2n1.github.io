---
title: "pescetti(1)"
name: "pescetti"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pescetti/"
description: "pescetti – Pseudo-Duplimate Generator"
---

<p>pescetti – Pseudo-Duplimate Generator</p> <h2>SYNOPSIS</h2>
<pre><code>pescetti</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pescetti</b> command.</p> <h2>OPTIONS</h2>
<p>Here are a list of the available options and what they do. You must specify exactly one from --demo, --generate or --load.</p>

<dl> 
<dt>--help</dt> 
<dd>Prints the help text</dd> 
<dt>--demo</dt> 
<dd>Demonstration mode. Generates one hand with permutations and the tutorial for how to use them.</dd> 
<dt>--generate=N</dt> 
<dd>Generate N random boards</dd> 
<dt>--load=boards.txt</dt> 
<dd>Load boards+analysis from boards.txt</dd> 
<dt>--load-dds=boards.dds</dt> 
<dd>Load boards from boards.dds in dds format</dd> 
<dt>--load-analysis=tricks.txt</dt> 
<dd>Load analysis from tricks.txt</dd> 
<dt>--permutations=permutations.txt</dt> 
<dd>Generate the permutations and save them to the given file</dd> 
<dt>--curtains=curtains.txt</dt> 
<dd>Save curtain cards to file curtains.txt</dd> 
<dt>--save=boards.txt</dt> 
<dd>Save the boards+analysis to boards.txt</dd> 
<dt>--save-dds=boards.dds</dt> 
<dd>Save the boards to boards.dds in dds format</dd> 
<dt>--save-analysis=tricks.txt</dt> 
<dd>Save the analysis to tricks.txt</dd> 
<dt>--format=html|txt|pdf</dt> 
<dd>Set the output mode to the given format</dd> 
<dt>--title=title</dt> 
<dd>Set the title for the output</dd> 
<dt>--output=hands.txt</dt> 
<dd>Print the hands to hands.txt, rather than to standard output</dd> 
<dt>--stats</dt> 
<dd>Generate statistics about the set of boards; included in the hands output</dd> 
<dt>--analyze</dt> 
<dd>Run the dds analyzer on the boards and print the resulting numberof tricks (warning SLOW)</dd> 
<dt>--criteria=''criteria...''</dt> 
<dd>A list of criteria to apply to each generated hand to generate specific hand types. The list should be space separated and each item may be suffixed with a colon and a (fractional) probability value which can be used to weight the criteria.  </dd> 
 
<dd>E.g. --criteria=&quot;weaknt:0.8 strongnt:0.5&quot;  </dd> 
 
<dd>Valid criteria are: unbalanced weaknt strongnt twont strongtwo weaktwo three twoclubs 4441 singlesuit twosuits partscore game slam game-invite slam-invite jumpshift jumpfit splinter bacon weird</dd> 
<dt>--probability=factor</dt> 
<dd>Generate hands matching the criteria with only the given probability. Factor is in the range 0 to 1. On each attempt to generate a board it is rejected if it doesn't match the criteria with the given probability. A factor of about 0.8 gives roughly half matching boards</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Matthew Johnson &lt;debian@matthew.ath.cx&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 as published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
