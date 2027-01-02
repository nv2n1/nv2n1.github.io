---
title: "CPAN::SQLite::Index(3)"
name: "cpan-sqlite-index"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-index/"
description: "CPAN::SQLite::Index – set up or update database tables."
---

<p>CPAN::SQLite::Index – set up or update database tables.</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>SYNOPSIS</h2>
<pre><code> my $index = CPAN::SQLite::Index-&gt;new(setup =&gt; 1);
 $index-&gt;index();</code></pre><h2>DESCRIPTION</h2>
<p>This is the main module used to set up or update the database tables used to store information from the CPAN and ppm indices. The creation of the object</p>

<pre> my $index = CPAN::SQLite::Index-&gt;new(%args);
</pre>
<p>accepts two possible arguments:</p>
<ul> <li>setup =&gt; 1 <p>This (optional) argument specifies that the database is being set up. Any existing tables will be dropped.</p> </li> <li>reindex =&gt; value <p>This (optional) argument specifies distribution names that one would like to reindex in an existing database. These may be specified as either a scalar, for a single distribution, or as an array reference for a list of distributions.</p> </li>
</ul> <h2>DETAILS</h2>
<p>Calling</p>

<pre>  $index-&gt;index();
</pre>
<p>will start the indexing procedure. Various messages detailing the progress will written to <i>STDOUT</i>, which by default will be captured into a file <i>cpan_sqlite_log.dddddddddd</i>, where the extension is the &quot;time&quot; that the method was invoked. Error messages are not captured, and will appear in <i>STDERR</i>.</p>
<p>The steps of the indexing procedure are as follows.</p>
<ul> <li>download existing pre-compiled index (optional) <p>If CPAN_SQLITE_DOWNLOAD or CPAN_SQLITE_DOWNLOAD_URL variables are set, an already existing and up-to-date cpandb.sql file will be downloaded from either specified URL or http://cpansqlite.trouchelle.com/ where it's updated every hour. This greatly increases performance and decreases CPU and memory consumption during the indexing process but if your CPAN mirror is out-of-sync or you're using DarkPAN, it obviously wouldn't work. It also wouldn't work without an internet connection.</p> <p>See WWW::CPAN::SQLite if you want to setup your own service for pre-compiling the database.</p> <p>If neither variable is set, this step is skipped.</p> </li> <li>fetch index data <p>The necessary CPAN index files <i></i><i>$CPAN</i><i>/authors/01mailrc.txt.gz</i> and <i></i><i>$CPAN</i><i>/modules/02packages.details.txt.gz</i> will be fetched from the CPAN mirror specified by the $cpan variable at the beginning of CPAN::SQLite::Index. If you are using this option, it is recommended to use the same CPAN mirror with subsequent updates, to ensure consistency of the database. As well, the information on the locations of the CPAN mirrors used for Template-Toolkit and GeoIP is written.</p> </li> <li>get index information <p>Information from the CPAN indices is extracted through CPAN::SQLite::Info.</p> </li> <li>get state information <p>Unless the &quot;setup&quot; argument within the &quot;new&quot; method of CPAN::SQLite::Index is specified, this will get information on the state of the database through CPAN::SQLite::State. A comparison is then made between this information and that gathered from the CPAN indices, and if there's a discrepancy in some items, those items are marked for either insertion, updating, or deletion, as appropriate.</p> </li> <li>populate the database <p>At this stage the gathered information is used to populate the database, through CPAN::SQLite::Populate, either inserting new items, updating existing ones, or deleting obsolete items.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>CPAN::SQLite::Info, CPAN::SQLite::State, CPAN::SQLite::Populate, and CPAN::SQLite::Util. Development takes place on the CPAN-SQLite project at &lt;http://sourceforge.net/projects/cpan-search/&gt;.</p> <h2>AUTHORS</h2>
<p>Randy Kobes (passed away on September 18, 2010)</p>
<p>Serguei Trouchelle &lt;stro@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 by Randy Kobes &lt;r.kobes@uwinnipeg.ca&gt;.</p>
<p>Copyright 2011 by Serguei Trouchelle &lt;stro@cpan.org&gt;.</p>
<p>Use and redistribution are under the same terms as Perl itself.</p>
