---
title: "Catmandu::DBI(3)"
name: "catmandu-dbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-dbi/"
description: "Catmandu::DBI – Catmandu tools to communicate with DBI based interfaces"
---

<p>Catmandu::DBI – Catmandu tools to communicate with DBI based interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Export data from a relational database
    $ catmandu convert DBI --dsn dbi:mysql:foobar --user foo --password bar --query "select * from table"
    # Import data into a relational database
    $ catmandu import JSON to DBI --data_source dbi:SQLite:mydb.sqlite &lt; data.json
    # Export data from a relational database
    $ catmandu export DBI --data_source dbi:SQLite:mydb.sqlite to JSON
    # Or via a configuration file
    $ cat catmandu.yml
    ---
    store:
       mydb:
         package: DBI
         options:
            data_source: "dbi:mysql:database=mydb"
            username: xyz
            password: xyz
    ...
    $ catmandu import JSON to mydb &lt; data.json
    $ catmandu export mydb to YAML &gt; data.yml
    # Export one record
    $ catmandu export mydb --id 012E929E-FF44-11E6-B956-AE2804ED5190 to JSON &gt; record.json
    # Count the number of records
    $ catmandu count mydb
    # Delete data
    $ catmandy delete mydb</code></pre><h2>MODULES</h2>
<p>Catmandu::Importer::DBI</p>
<p>Catmandu::Store::DBI</p> <h2>AUTHORS</h2>
<p>Nicolas Franck &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p>
<p>Patrick Hochstenbach &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
<p>Vitali Peil &quot;&lt;vitali.peil at uni-bielefeld.de&gt;&quot;</p>
<p>Nicolas Steenlant &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024 - Nicolas Franck, Patrick Hochstenbach, Vitali Peil, Nicolas Steenlant</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::Importer , Catmandu::Store::DBI</p>
