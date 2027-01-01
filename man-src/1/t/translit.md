---

title: "translit(1)"
name: "translit"
section: "1"
letter: "t"
url: "/docs/linux/man/1-translit/"
description: "translit – transliterate text between various writing systems"
---

<p>translit – transliterate text between various writing systems</p> <h2>SYNOPSIS</h2>
<pre><code>translit -t name -r -i file -o file -l -v -h</code></pre><h2>DESCRIPTION</h2>
<p><b>translit</b> transliterates <b>UTF-8</b> encoded natural language text from one writing system to another.</p>
<p>It utilizes the Perl module Lingua::Translit to accomplish this task and follows the provided transliteration standards as strict as possible.</p>
<p><b>translit</b> regards the following commandline switches:</p>
<dl> 
<dt><b>--trans</b>, <b>-t</b> <i>name</i></dt> 
<dd>Use the transliteration standard named <i>name</i>.</dd> 
<dt><b>--reverse</b>, <b>-r</b></dt> 
<dd>Transliterate in reverse direction. <p><b>NOTE</b>: Not every transliteration is capable of being reversed. If unsure, have a look at the list of supported transliterations using the <b>--list</b> switch.</p> </dd> 
<dt><b>--infile</b>, <b>-i</b> <i>FILE</i></dt> 
<dd>Read text from <i>FILE</i>. Defaults to STDIN.</dd> 
<dt><b>--outfile</b>, <b>-o</b> <i>FILE</i></dt> 
<dd>Write the transliterated text to <i>FILE</i>. Defaults to STDOUT.</dd> 
<dt><b>--list</b>, <b>-l</b></dt> 
<dd>Print a list of supported transliterations showing their</dd>
</dl> <ul> <li>name</li> <li>reversibility</li> <li>description</li>
</ul> 
<dl> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Print verbose status messages to STDERR.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show a short help text introducing command line switches only.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>The input has to be UTF-8 encoded.</p> <h2>BUGS</h2>
<p>None known.</p>
<p>Please report bugs using CPAN's request tracker at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Lingua-Translit&gt;.</p> <h2>SEE ALSO</h2>
<p>Lingua::Translit, Lingua::Translit::Tables</p> <h2>AUTHORS</h2>
<p>Alex Linke &lt;alinke@netzum-sorglos.de&gt;</p>
<p>Rona Linke &lt;rlinke@netzum-sorglos.de&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2007-2008 Alex Linke and Rona Linke</p>
<p>Copyright (C) 2009-2016 Lingua-Systems Software GmbH</p>
<p>Copyright (C) 2016-2017 Netzum Sorglos, Lingua-Systems Software GmbH</p>
<p>Copyright (C) 2017-2022 Netzum Sorglos Software GmbH</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
