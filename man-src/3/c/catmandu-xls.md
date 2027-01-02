---
title: "Catmandu::XLS(3)"
name: "catmandu-xls"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-xls/"
description: "Catmandu::XLS – modules for working with Excel .xls and .xlsx files"
---

<p>Catmandu::XLS – modules for working with Excel .xls and .xlsx files</p> <h2>SYNPOSIS</h2>
<pre>    # Convert Excel to CSV
    $ catmandu convert XLS to CSV &lt; ./t/test.xls &gt; test.csv
    $ catmandu convert XLSX to CSV &lt; ./t/test.xlsx &gt; test.csv
    # Convert Excel to JSON
    $ catmandu convert XLS to JSON
    $ catmandu convert XLS 
    # Convert Excel to JSON providing own field names
    $ catmandu convert XLS --field title,name,isbn
    # Convert Excel to JSON using the column coordinates as field names
    $ catmandu convert XLS --columns 1
    # Convert CSV to Excel
    $ catmandu convert CSV to XLS &lt; test.csv
    $ catmandu convert CSV to XLSX  &lt; test.csv
</pre> <h2>MODULES</h2>
<ul> <li>Catmandu::Importer::XLS</li> <li>Catmandu::Importer::XLSX</li> <li>Catmandu::Exporter::XLS</li> <li>Catmandu::Exporter::XLSX</li>
</ul> <h2>AUTHOR</h2>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p> <h2>CONTRIBUTOR</h2>
<p>Vitali Peil, &quot;&lt;vitali.peil at uni-bielefeld.de&gt;&quot;</p>
<p>Johann Rolschewski, &quot;&lt;jorol at cpan.org&gt;&quot;</p>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Nicolas Steenlant.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
