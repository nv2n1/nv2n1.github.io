---
title: "DBD::Mem(3)"
name: "dbd-mem"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-mem/"
description: "DBD::Mem – a DBI driver for Mem & MLMem files"
---

<p>DBD::Mem – a DBI driver for Mem &amp; MLMem files</p> <h2>SYNOPSIS</h2>
<pre><code> use DBI;
 $dbh = DBI-&gt;connect('dbi:Mem:', undef, undef, {});
 $dbh = DBI-&gt;connect('dbi:Mem:', undef, undef, {RaiseError =&gt; 1});
 # or
 $dbh = DBI-&gt;connect('dbi:Mem:');
 $dbh = DBI-&gt;connect('DBI:Mem(RaiseError=1):');</code></pre><p>and other variations on connect() as shown in the DBI docs and &lt;DBI::DBD::SqlEngine metadata|DBI::DBD::SqlEngine/Metadata&gt;.</p><p>Use standard DBI prepare, execute, fetch, placeholders, etc.</p><h2>DESCRIPTION</h2>
<p>DBD::Mem is a database management system that works right out of the box. If you have a standard installation of Perl and DBI you can begin creating, accessing, and modifying simple database tables without any further modules. You can add other modules (e.g., SQL::Statement) for improved functionality.</p>
<p>DBD::Mem doesn't store any data persistently - all data has the lifetime of the instantiated $dbh. The main reason to use DBD::Mem is to use extended features of SQL::Statement where temporary tables are required. One can use DBD::Mem to simulate &quot;VIEWS&quot; or sub-queries.</p>
<p>Bundling &quot;DBD::Mem&quot; with DBI will allow us further compatibility checks of DBI::DBD::SqlEngine beyond the capabilities of DBD::File and DBD::DBM. This will ensure DBI provided basis for drivers like DBD::AnyData2 or DBD::Amazon are better prepared and tested for not-file based backends.</p> <h3>Metadata</h3>
<p>There're no new meta data introduced by &quot;DBD::Mem&quot;. See &quot;Metadata&quot; in DBI::DBD::SqlEngine for full description.</p> <h2>GETTING HELP, MAKING SUGGESTIONS, AND REPORTING BUGS</h2>
<p>If you need help installing or using DBD::Mem, please write to the DBI users mailing list at &lt;mailto:dbi-users@perl.org&gt; or to the comp.lang.perl.modules newsgroup on usenet. I cannot always answer every question quickly but there are many on the mailing list or in the newsgroup who can.</p>
<p>DBD developers for DBD's which rely on DBI::DBD::SqlEngine or DBD::Mem or use one of them as an example are suggested to join the DBI developers mailing list at &lt;mailto:dbi-dev@perl.org&gt; and strongly encouraged to join our IRC channel at &lt;irc://irc.perl.org/dbi&gt;.</p>
<p>If you have suggestions, ideas for improvements, or bugs to report, please report a bug as described in DBI. Do not mail any of the authors directly, you might not get an answer.</p>
<p>When reporting bugs, please send the output of &quot;$dbh-&gt;mem_versions($table)&quot; for a table that exhibits the bug and as small a sample as you can make of the code that produces the bug. And of course, patches are welcome, too :-).</p>
<p>If you need enhancements quickly, you can get commercial support as described at &lt;http://dbi.perl.org/support/&gt; or you can contact Jens Rehsack at rehsack@cpan.org for commercial support.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>This module is written by Jens Rehsack &lt; rehsack AT cpan.org &gt;.</p>

<pre> Copyright (c) 2016- by Jens Rehsack, all rights reserved.
</pre>
<p>You may freely distribute and/or modify this module under the terms of either the GNU General Public License (GPL) or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>DBI for the Database interface of the Perl Programming Language.</p>
<p>SQL::Statement and DBI::SQL::Nano for the available SQL engines.</p>
<p>SQL::Statement::RAM where the implementation is shamelessly stolen from to allow DBI bundled Pure-Perl drivers increase the test coverage.</p>
<p>DBD::SQLite using &quot;dbname=:memory:&quot; for an incredible fast in-memory database engine.</p>
