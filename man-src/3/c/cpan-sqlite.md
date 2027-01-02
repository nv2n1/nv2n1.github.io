---
title: "CPAN::SQLite(3)"
name: "cpan-sqlite"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite/"
description: "CPAN::SQLite – maintain and search a minimal CPAN database"
---

<p>CPAN::SQLite – maintain and search a minimal CPAN database</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>SYNOPSIS</h2>
<pre><code>  my $obj = CPAN::SQLite-&gt;new(CPAN =&gt; '/path/to/CPAN');
  $obj-&gt;index(setup =&gt; 1);
  $obj-&gt;query(mode =&gt; 'dist', name =&gt; 'CPAN');
  my $results = $obj-&gt;{results};</code></pre><h2>DESCRIPTION</h2>
<p>This package is used for setting up, maintaining, and searching a CPAN database consisting of the information stored in the two main CPAN indices: <i></i><i>$CPAN</i><i>/modules/02packages.details.txt.gz</i> and <i></i><i>$CPAN</i><i>/authors/01mailrc.txt.gz</i>. It should be considered at an alpha stage of development.</p>
<p>One begins by creating the object as</p>

<pre>  my $obj = CPAN::SQLite-&gt;new(%args);
</pre>
<p>which accepts the following arguments:</p>
<ul> <li>&quot;CPAN =&gt; '/path/to/CPAN'&quot; <p>This specifies the path to where the index files are to be stored. This could be a local CPAN mirror, defined here by the presence of a <i>MIRRORED.BY</i> file beneath this directory, or a local directory in which to store these files from a remote CPAN mirror. In the latter case, the index files are fetched from a remote CPAN mirror, using the same list that &quot;CPAN.pm&quot; uses, if this is configured, and are updated if they are more than one day old.</p> <p>If the &quot;CPAN&quot; option is not given, it will default to &quot;cpan_home&quot; of CPAN, if this is configured, with the index files found under &quot;keep_source_where&quot;. A fatal error results if such a directory isn't found. Updates to these index files are assumed here to be handled by &quot;CPAN.pm&quot;.</p> </li> <li>&quot;db_dir =&gt; '/path/to/db/dir'&quot; <p>This specifies the path to where the database file is found. If not given, it defaults to the &quot;cpan_home&quot; directory of &quot;CPAN.pm&quot;, if present, or to the directory in which the script was invoked. The name of the database file is &quot;cpandb.sql&quot;.</p> </li>
</ul>
<p>There are two main methods available.</p> <h3>&quot;$obj-&gt;index(%args);&quot;</h3>
<p>This is used to set up and maintain the database. The following arguments are accepted:</p>
<ul> <li>setup =&gt; 1 <p>This specifies that the database is to be created and populated from the CPAN indices; any existing database will be overwritten. Not specifying this option will assume that an existing database is to be updated.</p> </li> <li>reindex =&gt; 'dist_name' <p>This specifies that the CPAN distribution &quot;dist_name&quot; is to be reindexed.</p> </li>
</ul> <h3>&quot;$obj-&gt;query(%args);&quot;</h3>
<p>This is used for querying the database by distribution name, module name, or CPAN author name. There are two arguments needed to specify such queries.</p>
<ul> <li>&quot;mode =&gt; some_value&quot; <p>This specifies what type of query to perform, with &quot;mode&quot; being one of &quot;dist&quot;, &quot;module&quot;, or &quot;author&quot;, for searching through, respectively, CPAN distribution names, module names, or author names and CPAN ids.</p> </li> <li>&quot;type =&gt; query_term&quot; <p>This specifies the query term for the search, with &quot;type&quot; being one of &quot;name&quot;, to search for an exact match, or &quot;search&quot;, for searching for partial matches. Perl regular expressions are supported in the &quot;query_term&quot; for the &quot;search&quot; option.</p> </li>
</ul>
<p>As well, an option of &quot;max_results =&gt; some_number&quot; will limit the number of results returned; if not specified, the limit doesn't apply.</p> <h2>CPAN.pm support</h2>
<p>As of CPAN.pm version 1.88_65, there is experimental support within CPAN.pm for using CPAN::SQLite to obtain information on packages, modules, and authors. One goal of this is to reduce the memory footprint of the CPAN.pm shell, as this information is no longer all preloaded into memory. This can be enabled through</p>

<pre>   perl -MCPAN -e shell
   cpan&gt; o conf use_sqlite 1
</pre>
<p>Use</p>

<pre>  cpan&gt; o conf commit
</pre>
<p>to save this setting for future sessions.</p>
<p>Using CPAN::SQLite, what happens is that a request for information through CPAN.pm, such as</p>

<pre>  cpan&gt; a ANDK
</pre>
<p>will cause a query to the SQLite database to be made. If successful, this will place the relevant data for this request into the data structure CPAN.pm uses to store and retrieve such information. Thus, at any given time, the only information CPAN.pm stores in memory is that for packages, modules, and authors for which previous queries have been made. There are certain requests, such as</p>

<pre>  cpan&gt; r
</pre>
<p>to make a list of recommended packages for which upgrades on CPAN are available, which will result in loading information on all available packages into memory; if such a query is made, the subsequent memory footprint of CPAN.pm with and without CPAN::SQLite will be essentially the same.</p>
<p>The database itself, called <i>cpandb.sql</i>, will be stored in the location specified by &quot;$CPAN::Config-&gt;{cpan_home}&quot;. When first started, this database will be created, and afterwards, it will be updated if the database is older than one day since the last update. A log file of the creation or update process, called <i>cpan_search_log.dddddddddd</i>, will be created in the same directory as the database file.</p> <h2>SEE ALSO</h2>
<p>CPAN::SQLite::Index, for setting up and maintaining the database, and CPAN::SQLite::Search for an interface to querying the database. Some details of the interaction with CPAN is available from CPAN::SQLite::META. See also the cpandb script for a command-line interface to the indexing and querying of the database.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc CPAN::SQLite
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/CPAN-SQLite&gt;</p> </li> <li>CPAN::Forum: Discussion forum <p>&lt;http:///www.cpanforum.com/dist/CPAN-SQLite&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/CPAN-SQLite&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=CPAN-SQLite&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/CPAN-SQLite&gt;</p> </li>
</ul> <h2>BUGS</h2>
<p>At this time, CPAN::SQLite keeps information contained only in the latest version of a CPAN distribution. This means that modules that are provided only in older versions of a CPAN distribution will not be present in the database; for example, at this time, the latest version of the <i>libwww-perl</i> distribution on CPAN is 5.805, but there are modules such as <i>URI::URL::finger</i> contained in version 5.10 of libwww-perl that are not present in 5.805. This behaviour differs from that of CPAN without CPAN::SQLite. This may change in the future.</p>
<p>Please report bugs and feature requests via &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=CPAN-SQLite&gt;.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Information messages from the indexing procedures are printed out to STDOUT if the environment variable CPAN_SQLITE_DEBUG is set. This is automatically set within CPAN::SQLite::Index. If CPAN_SQLITE_NO_LOG_FILES is set, no log files will be created during the indexing procedures. Log files are deleted automatically in 30 days. To override this, set CPAN_SQLITE_LOG_FILES_CLEANUP. To stop automatic cleanup, set this variable to 0.</p>
<p>If CPAN_SQLITE_DOWNLOAD variable are set, an already existing and up-to-date cpandb.sql file will be downloaded from http://cpansqlite.trouchelle.com/ where it's updated every hour. This greatly increases performance and decreases CPU and memory consumption during the indexing process.</p>
<p>See CPAN::SQLite::Index for more details, potential problems, and more configuration options.</p> <h2>AUTHORS</h2>
<p>Randy Kobes (passed away on September 18, 2010)</p>
<p>Serguei Trouchelle &lt;stro@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006,2008 by Randy Kobes &lt;r.kobes@uwinnipeg.ca&gt;.</p>
<p>Copyright 2011-2014 by Serguei Trouchelle &lt;stro@cpan.org&gt;.</p>
<p>Use and redistribution are under the same terms as Perl itself.</p>
