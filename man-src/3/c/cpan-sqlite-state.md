---
title: "CPAN::SQLite::State(3)"
name: "cpan-sqlite-state"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-state/"
description: "CPAN::SQLite::State – get state information on the database"
---

<p>CPAN::SQLite::State – get state information on the database</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>DESCRIPTION</h2>
<p>This module gets information on the current state of the database and compares it to that obtained from the CPAN index files from <i>CPAN::SQLite::Info</i> and from the repositories from <i>CPAN::SQLite::PPM</i>. For each of the four tables <i>dists</i>, <i>mods</i>, <i>auths</i>, and <i>ppms</i>, two methods are used to get this information:</p>
<ul> <li>&quot;ids&quot; <p>This method gets the ids of the relevant names, and versions, if applicable, in the table.</p> </li> <li>&quot;state&quot; <p>This method compares the information in the tables obtained from the &quot;ids&quot; method to that from the CPAN indices and ppm repositories. One of three actions is then decided, which is subsequently acted upon in <i>CPAN::SQLite::Populate</i>.</p> </li>
</ul> <ul> <li>&quot;insert&quot; <p>If the information in the indices is not in the database, this information is marked for insertion.</p> </li> <li>&quot;update&quot; <p>If the information in the database is older than that form the indices (generally, this means an older version), the information is marked for updating.</p> </li> <li>&quot;delete&quot; <p>If the information in the database is no longer present in the indices, the information is marked for deletion.</p> </li>
</ul>
