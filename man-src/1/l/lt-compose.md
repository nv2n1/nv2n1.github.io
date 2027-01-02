---
title: "lt-compose(1)"
name: "lt-compose"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lt-compose/"
description: "lt-compose – compiled dictionary composition for Apertium"
---

<p><code>lt-compose</code> – compiled dictionary composition for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lt-compose</code></td> <td><var>transducer1_binary</var> <var>transducer2_binary</var> <var>composed_binary</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lt-compose</code> is the application responsible for composing two compiled dictionaries, matching the output-side of transducer1 with the input-side of transducer2. By default, matches are anchored to initial/final states, so the transducer2 has to match full paths (in regex terms, transducer2 is implicitly surrounded by ^ and $). But there is also support for letting transducer2 match sub-paths of transducer1 (in which matches become optional, making the composition a superset of transducer1). Matching sub-paths means that transducer2 can start matching in the midst of paths of transducer2 (in regex terms, transducer2 is implicitly surrounded in .* on both sides).</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-i</code>, <code>--inverted</code></dt> 
<dd>Apply transducer2 to the input-side (left) of transducer1 instead of the output-side. You would do this when altering the forms of an analyser.</dd> 
<dt><code>-a</code>, <code>--anywhere</code></dt> 
<dd>Allow transducer2 to match sub-paths instead of requiring matching initial/final states. Matches then become optional.</dd> 
<dt><code>-j</code>, <code>--jobs</code></dt> 
<dd>Parallelise composition by using one cpu core per section of transducer1. You can also set the environment variable LT_JOBS=true if you always want parallelisation where available in lttoolbox.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><var>transducer1_binary</var></dt> 
<dd>a finite state transducer</dd> 
<dt><var>transducer2_binary</var></dt> 
<dd>a finite state transducer</dd> 
<dt><var>composed_binary</var></dt> 
<dd>a finite state transducer</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-tagger(1), lt-comp(1), lt-expand(1), lt-print(1), lt-trim(1), lt-proc(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 2005-2022 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
