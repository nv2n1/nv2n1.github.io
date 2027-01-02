---
title: "ChordPro::A2Crd(3)"
name: "chordpro-a2crd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chordpro-a2crd/"
description: "ChordPro::A2Crd – convert lyrics and chords to ChordPro"
---

<p>ChordPro::A2Crd – convert lyrics and chords to ChordPro</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MA2Crd -e run -- [ options ] [ file ... ]
(But no one does that.)</code></pre><p>When the associated chordpro program has been installed correctly:</p><pre><code>  chordpro --a2crd [ options ] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>This program</b>, referred to as <b>a2crd</b>, will read a text file containing the lyrics of one or many songs with chord information written visually above the lyrics. This is often referred to as <i>crd</i> data. <b>a2crd</b> will then generate equivalent ChordPro output.</p>
<p>Typical a2crd input:</p>

<pre>    Title: Swing Low Sweet Chariot
          D          G    D
    Swing low, sweet chariot,
                           A7
    Comin' for to carry me home.
          D7         G    D
    Swing low, sweet chariot,
                  A7       D
    Comin' for to carry me home.
      D                       G          D
    I looked over Jordan, and what did I see,
                           A7
    Comin' for to carry me home.
      D              G            D
    A band of angels comin' after me,
                  A7       D
    Comin' for to carry me home.
</pre>
<p>Note that the output from the conversion will generally need some additional editing to be useful as input to ChordPro.</p>
<p><b>a2crd</b> is a wrapper around ChordPro::A2Crd, which does all of the work.</p>
<p><b>chordpro</b> will read one or more text files containing the lyrics of one or many songs plus chord information. <b>chordpro</b> will then generate a photo-ready, professional looking, impress-your-friends sheet-music suitable for printing on your nearest printer.</p>
<p><b>chordpro</b> is a rewrite of the Chordii program.</p>
<p>For more information about the ChordPro file format, see &lt;https://www.chordpro.org&gt;.</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>--output=</b><i>FILE</i> (short: <b>-o</b>)</dt> 
<dd>Designates the name of the output file where the results are written to. Default is standard output.</dd> 
<dt><b>--version</b> (short: <b>-V</b>)</dt> 
<dd>Prints the program version and exits.</dd> 
<dt><b>--help</b> (short: -h)</dt> 
<dd>Prints a help message. No other output is produced.</dd> 
<dt><b>--manual</b></dt> 
<dd>Prints the manual page. No other output is produced.</dd> 
<dt><b>--ident</b></dt> 
<dd>Shows the program name and version.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Provides more verbose information of what is going on.</dd>
</dl> <h2>AUTHOR</h2>
<p>Johan Vromans &quot;&lt;jv at CPAN dot org &gt;&quot;</p> <h2>SUPPORT</h2>
<p>A2Crd is part of ChordPro (the program). Development is hosted on GitHub, repository &lt;https://github.com/ChordPro/chordpro&gt;.</p>
<p>Please report any bugs or feature requests to the GitHub issue tracker, &lt;https://github.com/ChordPro/chordpro/issues&gt;.</p>
<p>A user community discussing ChordPro can be found at &lt;https://groups.google.com/forum/#!forum/chordpro&gt;.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2010,2018 Johan Vromans,</p>
<p>This program is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
