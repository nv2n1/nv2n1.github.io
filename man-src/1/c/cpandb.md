---
title: "cpandb(1)"
name: "cpandb"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpandb/"
description: "cpandb – interface to \"CPAN::SQLite\""
---

<p>cpandb – interface to &quot;CPAN::SQLite&quot;</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>DESCRIPTION</h2>
<p>This script is an interface to the routines of CPAN::SQLite for setting up, maintaining and searching a &quot;DBD::SQLite&quot; database of CPAN. Available options can be grouped into three categories.</p> <h3>Common options</h3>
<p>These are options which are common to both setting up and maintaining the database or performing queries on it. These are</p>
<ul> <li>&quot;--CPAN '/path/to/CPAN'&quot; <p>This specifies the path to where the index files are to be stored. This could be a local CPAN mirror, defined here by the presence of a <i>MIRRORED.BY</i> file beneath this directory, or a local directory in which to store these files from a remote CPAN mirror. In the latter case, the index files are fetched from a remote CPAN mirror, using the same list that &quot;CPAN.pm&quot; uses, if this is configured, and are updated if they are more than one day old.</p> <p>If the &quot;CPAN&quot; option is not given, it will default to &quot;cpan_home&quot; of CPAN::, if this is configured, with the sources being found under &quot;keep_source_where&quot;. A fatal error results if such a directory isn't found. Updates to these index files are assumed here to be handled by &quot;CPAN.pm&quot;.</p> </li> <li>&quot;--db_name 'cpan-sqlite'&quot; <p>This is the name of the database that &quot;DBD::SQLite&quot; will use. If not given, this defaults to &quot;cpandb-sqlite&quot;.</p> </li> <li>&quot;--db_dir '/path/to/db/dir'&quot; <p>This specifies the path to where the database file is found. If not given, it defaults to the &quot;cpan_home&quot; directory of &quot;CPAN.pm&quot;, if present, or to the directory in which the script was invoked.</p> </li>
</ul> <h3>Indexing options</h3>
<p>These are options which are used for setting up and maintaining the database. These include</p>
<ul> <li>&quot;--setup&quot; <p>This specifies that the database is to be created and populated from the CPAN indices; any existing database will be overwritten.</p> </li> <li>&quot;--update&quot; <p>This is used to update an existing database, which must have first been created with the &quot;setup&quot; option.</p> </li> <li>&quot;--reindex 'dist_name'&quot; <p>This specifies that the CPAN distribution &quot;dist_name&quot; is to be reindexed.</p> </li>
</ul> <h3>Querying options</h3>
<p>These options are used to query the database. Available options are</p>
<ul> <li>&quot;--module Mod::Name&quot; <p>This provides information on the specified module name.</p> </li> <li>&quot;--dist Dist-Name&quot; <p>This provides information on the specified distribution name.</p> </li> <li>&quot;--cpanid CPANID&quot; <p>This provides information on the specified CPAN author id</p> </li>
</ul>
<p>All search terms are assumed to be exact matches in a case-insensitive manner.</p>
<p>There's no limit on maximum number of records. If you need to adjust the number because you get too many results, set the CPAN_SQLITE_MAX_RESULTS environment variable.</p> <h2>SEE ALSO</h2>
<p>CPAN::SQLite.</p>
