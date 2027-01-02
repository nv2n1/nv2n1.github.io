---
title: "unifuzz(1)"
name: "unifuzz"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unifuzz/"
description: "unifuzz – Emit strings designed to test Unicode handling"
---

<p>unifuzz – Emit strings designed to test Unicode handling</p> <h2>SYNOPSIS</h2>
<pre><code>unifuzz ([option flags])</code></pre><h2>DESCRIPTION</h2>
<p><i>unifuzz</i> emits strings designed to test the ability of programs intended to accept Unicode input to handle unexpected input. These include: characters from all Unicode ranges, Private Use characters, surrogates, undefined characters, non-characters, control characters, exotic space characters, sequences violating normalization rules, unexpected sequences (e.g. a base character from one range followed by a combining character from another range), and long sequences of combining characters. It can also generate very long lines, strings containing embedded nulls, and ill-formed UTF-8.</p> <h2>COMMAND LINE FLAGS</h2>
<dl> 
<dt>-b</dt> 
<dd>Restrict the output to the Basic Multilingual Plane (Plane 0).</dd> 
<dt>-g</dt> 
<dd>Do not emit specific characters.</dd> 
<dt>-h</dt> 
<dd>Print usage information.</dd> 
<dt>-l</dt> 
<dd>Emit very long lines.</dd> 
<dt>-n</dt> 
<dd>Emit string with embedded nulls.</dd> 
<dt>-q</dt> 
<dd>Be quiet. Omit commentary.</dd> 
<dt>-r &lt;number&gt;</dt> 
<dd>Set the number of random characters to emit.</dd> 
<dt>-S</dt> 
<dd>Scan ranges - emit a character from each range.</dd> 
<dt>-s &lt;seed&gt;</dt> 
<dd>Set the seed for the random number generator.</dd> 
<dt>-u</dt> 
<dd>Emit ill-formed UTF-8.</dd> 
<dt>-v</dt> 
<dd>Print version information.  </dd>
</dl>
<p>The sequence of random characters is determined by a pseudorandom number generator, so the same sequence can be obtained by setting the seed to the same value. If not set on the command line, a seed is chosen based on the time of execution. The seed used is included in the output in a line of the form &quot;Seed = NNNNNN&quot; immediately preceding the random character sequence. Note that in order to obtain the same sequence it is necessary to keep the same setting for restriction of output to the BMP.</p>
 <h2>REFERENCES</h2>
<p>Unicode Standard, version 5.0</p> <h2>AUTHOR</h2>
<p>Bill Poser <br/> billposer@alum.mit.edu</p> <h2>LICENSE</h2>
<p>GNU General Public License</p>
