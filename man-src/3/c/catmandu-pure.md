---
title: "Catmandu::Pure(3)"
name: "catmandu-pure"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-pure/"
description: "Catmandu::Pure – A bundle of Catmandu modules for working with data from Pure"
---

<p>Catmandu::Pure – A bundle of Catmandu modules for working with data from Pure</p> <h2>SYNOPSIS</h2>
<pre><code>  # From the command line
  $ catmandu convert Pure \
        --base https://host/ws/api/... \
        --endpoint research-outputs \
        --apiKey "..."</code></pre><h2>MODULES</h2>
<dl> 
<dt>•</dt> 
<dd>Catmandu::Importer::Pure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Catmandu::Importer::Pure is a Catmandu package that seamlessly imports data from Elsevier's Pure system using its REST service. Currently documentation describing the REST service can be found under /ws on a webserver that is running Pure.</p> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::Importer</p> <h2>AUTHOR</h2>
<p>Snorri Briem &lt;briem@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- Lund University Library</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself. See http://dev.perl.org/licenses/ for more information.</p>
