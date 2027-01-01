---
title: "Catmandu(3)"
name: "catmandu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu/"
description: "Catmandu – a data toolkit"
---

<p>Catmandu – a data toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Convert data from one format to another
    $ catmandu convert JSON to CSV  &lt; data.json
    $ catmandu convert CSV  to YAML &lt; data.csv
    $ catmandu convert MARC to YAML &lt; data.mrc
    # Fix data, add, delete, change fields
    $ catmandu convert JSON --fix 'move_field(title,my_title)' &lt; data.json
    $ catmandu convert JSON --fix all_my_fixes.txt &lt; data.json
    # Use a moustache preprocessor on the fix script
    $ catmandu convert JSON --fix all_my_fixes.txt --var opt1=foo --var opt2=bar &lt; data.json
    # run a fix script
    $ catmandu run myfixes.fix
    # or, create an executable fix script
    $ cat myfixes.fix
    #!/usr/local/bin/catmandu run
    do importer(OAI,url:"http://biblio.ugent.be/oai")
        retain(_id)
    end
    $ chmod 755 myfixes.fix
    $ ./myfixes.fix</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu provides a command line tools for the conversion of various data formats including: JSON, YAML, RDF, CSV, TSV, XML and even Excel. Using extension modules, specialized conversions for metadata formats using in libraries, archives and museums is also supports. We provide support for MARC, MAB, MODS, OAI-PMH, PICA, PNX, RIS, LIDO, SRU and Z39.50.</p>
<p>Specialized conversions require a mapping language. This is implemented in Catmandu using the `Fix` language. For a short introduction read Catmandu::Introduction. Online tutorials can be found at the end of this document.</p> <h2>INSTALL</h2> <h3>From Source</h3>
<pre>    # Clone the directory
    git clone https://github.com/LibreCat/Catmandu
    # Build
    cd Catmandu
    cpanm -n -q --installdeps --skip-satisfied .
    perl Build.PL &amp;&amp; ./Build &amp;&amp; ./Build install
</pre> <h3>Using Docker</h3>
<pre>    docker build -t librecat/catmandu .
    
    # Run catmandu with access to you local files at &lt;YourDrive&gt;
    docker run -v &lt;YourDrive&gt;:/home/catmandu/Home  -it librecat/catmandu
    # E.g.
    docker run -v C:\Users\alice:/home/catmandu/Home -it librecat/catmandu
</pre> <h2>INSTALL EXTENSIONS</h2>
<pre>    cpanm install &lt;PackageName&gt;
    # E.g.
    cpanm install Catmandu::MARC
</pre> <h2>POPULAR EXTENSIONS</h2>
<p>Catmandu::Breaker</p>
<p>Catmandu::Identifier</p>
<p>Catmandu::MARC</p>
<p>Catmandu::OAI</p>
<p>Catmandu::PICA</p>
<p>Catmandu::RDF</p>
<p>Catmandu::SRU</p>
<p>Catmandu::Stat</p>
<p>Catmandu::Template</p>
<p>Catmandu::Validator</p>
<p>Catmandu::XLS</p>
<p>Catmandu::XSD</p>
<p>Catmandu::Z3950</p> <h2>SEE ALSO</h2>
<dl> 
<dt>introduction</dt> 
<dd>Catmandu::Introduction</dd> 
<dt>documentation</dt> 
<dd>&lt;http://librecat.org/&gt;</dd> 
<dt>blog</dt> 
<dd>&lt;https://librecatproject.wordpress.com/&gt;</dd> 
<dt>step-by-step introduction from basics</dt> 
<dd>&lt;https://librecatproject.wordpress.com/2014/12/01/day-1-getting-catmandu/&gt;</dd> 
<dt>command line client</dt> 
<dd>catmandu</dd> 
<dt>Perl API</dt> 
<dd>Catmandu::PerlAPI</dd>
</dl> <h2>AUTHOR</h2>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</p>
<p>Nicolas Franck, &quot;nicolas.franck at ugent.be&quot;</p>
<p>Johann Rolschewski, &quot;jorol at cpan.org&quot;</p>
<p>Vitali Peil, &quot;vitali.peil at uni-bielefeld.de&quot;</p>
<p>Jakob Voss, &quot;nichtich at cpan.org&quot;</p>
<p>Magnus Enger, &quot;magnus at enger.priv.no&quot;</p>
<p>Christian Pietsch, &quot;christian.pietsch at uni-bielefeld.de&quot;</p>
<p>Dave Sherohman, &quot;dave.sherohman at ub.lu.se&quot;</p>
<p>Snorri Briem, &quot;snorri.briem at ub.lu.se&quot;</p>
<p>Pieter De Praetere, &quot;pieter.de.praetere at helptux.be&quot;</p>
<p>Doug Bell</p>
<p>Upsana, &quot;me at upasana.me&quot;</p>
<p>Stefan Weil</p>
<p>Tom Hukins</p>
<p>Michal Josef Špaček &quot;&lt;michal.josef.spacek at gmail.com&quot;&gt;</p> <h2>QUESTIONS, ISSUES &amp; BUG REPORTS</h2>
<p>For any questions on the use of our modules, or bug reports, or feature requests, please use our issue tracker at:</p>

<pre>    https://github.com/LibreCat/Catmandu/issues
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
