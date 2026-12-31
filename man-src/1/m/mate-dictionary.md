---

title: "mate-dictionary(1)"
name: "mate-dictionary"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-dictionary/"
description: "mate-dictionary – Look up words on dictionaries"
---

<p>mate-dictionary – Look up words on dictionaries</p> <h2>SYNOPSIS</h2>
<pre><code>mate-dictionary
mate-dictionary [options]</code></pre><p>or select Dictionary from the Accessories submenu of the Applications menu.</p><h2>DESCRIPTION</h2>
<p><b>MATE Dictionary</b> provides dictionary definitions of words, using a dictionary source.</p>
<p>For full documentation see the <b>MATE Dictionary</b> online help.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--look-up</b><i> word</i></dt> 
<dd>Looks up the specified word using the pre-defined dictionary source.</dd> 
<dt><b>--match</b><i> word</i></dt> 
<dd>Matches one or more words using the pre-defined dictionary source.</dd> 
<dt><b>-s</b><i> source or </i><b>--source</b><i> source</i></dt> 
<dd>Uses the specified source for looking up words. This does not affect the global settings.</dd> 
<dt><b>-n</b> or <b>--no-window</b></dt> 
<dd>Using this switch with the --look-up will print the definitions found on the console without launching the GUI.</dd> 
<dt><b>-D</b><i> database or </i><b>--database</b><i> database</i></dt> 
<dd>Use the specified database for looking up words. This does not affect the global settings.</dd> 
<dt><b>--help</b></dt> 
<dd>Display help information.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>All the configuration is handled using GSettings.</p> <h2>AUTHOR</h2>
<p><b>MATE Dictionary</b> was originally written by Spiros Papadimitriou (&lt;spapadim+@cs.cmu.edu&gt;), Mike Hughes (&lt;mfh@psilord.com&gt;) and Bradford Hovinen (&lt;hovinen@udel.edu&gt;).</p>
<p>Emmanuele Bassi (&lt;ebassi@gmail.com&gt;) rewrote it from scratch.</p>
<p>This manual page was originally written by Jochen Voss &lt;voss@mathematik.uni-kl.de&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>dict</b>(1), <b>dictd</b>(8), <b>http://www.dict.org/</b>, <b>RFC 2229</b></p>
