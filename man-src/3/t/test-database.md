---
title: "Test::Database(3)"
name: "test-database"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-database/"
description: "Test::Database – Database handles ready for testing"
---

<p>Test::Database – Database handles ready for testing</p> <h2>SYNOPSIS</h2>
<p>Maybe you wrote generic code you want to test on all available databases:</p><pre><code>    use Test::More;
    use Test::Database;
    # get all available handles
    my @handles = Test::Database-&gt;handles();
    # plan the tests
    plan tests =&gt; 3 + 4 * @handles;
    # run the tests
    for my $handle (@handles) {
        diag "Testing with " . $handle-&gt;dbd();    # mysql, SQLite, etc.
        # there are several ways to access the dbh:
        # let $handle do the connect()
        my $dbh = $handle-&gt;dbh();
        # do the connect() yourself
        my $dbh = DBI-&gt;connect( $handle-&gt;connection_info() );
        my $dbh = DBI-&gt;connect( $handle-&gt;dsn(), $handle-&gt;username(),
            $handle-&gt;password() );
    }</code></pre><p>It's possible to limit the results, based on the databases your code supports:</p><pre><code>    my @handles = Test::Database-&gt;handles(
        'SQLite',                 # SQLite database
        { dbd    =&gt; 'mysql' },    # or mysql database
        { driver =&gt; 'Pg' },       # or Postgres database
    );
    # use them as above</code></pre><p>If you only need a single database handle, all the following return the same one:</p><pre><code>    my $handle   = ( Test::Database-&gt;handles(@requests) )[0];
    my ($handle) = Test::Database-&gt;handles(@requests);
    my $handle   = Test::Database-&gt;handles(@requests);    # scalar context
    my $handle   = Test::Database-&gt;handle(@requests);     # singular!
    my @handles  = Test::Database-&gt;handle(@requests);     # one or zero item</code></pre><p>You can use the same requests again if you need to use the same test databases over several test scripts.</p><h2>DESCRIPTION</h2>
<p>Test::Database provides a simple way for test authors to request a test database, without worrying about environment variables or the test host configuration.</p>
<p>See SYNOPSIS for typical usage.</p>
<p>See Test::Database::Tutorial for more detailed explanations.</p> <h2>METHODS</h2>
<p>Test::Database provides the following methods:</p> <h3>list_drivers</h3>
<pre>    my @drivers = Test::Database-&gt;list_drivers();
    my @drivers = Test::Database-&gt;list_drivers('available');
</pre>
<p>Return a list of driver names of the given &quot;type&quot;.</p>
<p>&quot;all&quot; returns the list of all existing Test::Database::Driver subclasses.</p>
<p>&quot;available&quot; returns the list of Test::Database::Driver subclasses for which the matching &quot;DBD&quot; class is available.</p>
<p>Called with no parameter (or anything not matching &quot;all&quot; or &quot;available&quot;), it will return the list of currently loaded drivers.</p> <h3>drivers</h3>
<p>Returns the Test::Database::Driver instances that are setup by &quot;load_drivers()&quot; and updated by &quot;load_config()&quot;.</p> <h3>load_drivers</h3>
<p>Load the available drivers from the system (file-based drivers, usually).</p> <h3>load_config</h3>
<pre>    Test::Database-&gt;load_config($config);
</pre>
<p>Read configuration from the files in @files.</p>
<p>If no file is provided, the local equivalent of <i>~/.test-database</i> is used.</p> <h3>clean_config</h3>
<pre>    Test::Database-&gt;clean_config();
</pre>
<p>Empties whatever configuration has already been loaded. Also removes the loaded drivers list.</p> <h3>handles</h3>
<pre>    my @handles = Test::Database-&gt;handles(@requests);
</pre>
<p>Return a set of Test::Database::Handle objects that match the given @requests.</p>
<p>If @requests is not provided, return all the available handles.</p>
<p>See REQUESTS for details about writing requests.</p> <h3>handle</h3>
<pre>    my $handle = Test::Database-&gt;handle(@requests);
</pre>
<p><i>Singular</i> version of &quot;handles()&quot;, that returns the first matching handle.</p> <h2>REQUESTS</h2>
<p>The &quot;handles()&quot; method takes <i>requests</i> as parameters. A request is a simple hash reference, with a number of recognized keys.</p>
<ul> <li>&quot;dbd&quot;: driver name (based on the &quot;DBD::&quot; name). <p>&quot;driver&quot; is an alias for &quot;dbd&quot;. If the two keys are present, the &quot;driver&quot; key will be ignored.</p> <p>If missing, all available drivers will match.</p> </li> <li>&quot;version&quot;: exact database engine version <p>Only database engines having a version string identical to the given version string will match.</p> </li> <li>&quot;min_version&quot;: minimum database engine version <p>Only database engines having a version number greater or equal to the given minimum version will match.</p> </li> <li>&quot;max_version&quot;: maximum database engine version <p>Only database engines having a version number lower (and not equal) to the given maximum version will match.</p> </li> <li>&quot;regex_version&quot;: matching database engine version <p>Only database engines having a version string that matches the given regular expression will match.</p> </li>
</ul>
<p>A request can also consist of a single string, in which case it is interpreted as a shortcut for &quot;{ dbd =&quot; $string }&gt;.</p> <h2>FILES</h2>
<p>The list of available, authorized DSN is stored in the local equivalent of <i>~/.test-database</i>. It's a simple list of key/value pairs, with the &quot;dsn&quot;, &quot;driver_dsn&quot; or &quot;key&quot; keys being used to split successive entries:</p>

<pre>    # mysql
    dsn      = dbi:mysql:database=mydb;host=localhost;port=1234
    username = user
    password = s3k r3t
    
    # Oracle
    dsn      = dbi:Oracle:test
    
    # set a unique key when creating databases
    key = thwapp
    # a &quot;driver&quot; with full access (create/drop databases)
    driver_dsn = dbi:mysql:
    username   = root
</pre>
<p>The &quot;username&quot; and &quot;password&quot; keys are optional and &quot;undef&quot; will be used if they are not provided.</p>
<p>Empty lines and comments are ignored.</p>
<p>Optionally, the &quot;key&quot; section is used to add a &quot;unique&quot; element to the databases created by the drivers (as defined by &quot;driver_dsn&quot;). It allows several hosts to share access to the same database server without risking a race condition when creating a new database. See Test::Database::Tutorial for a longer explanation.</p>
<p>Individual drivers may accept extra parameters. See their documentation for details. Unrecognized parameters and not used, and therefore ignored.</p> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK), &quot;&lt;book@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-database at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Database&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Database
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Database&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Database&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Database&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Database&gt;</p> </li>
</ul> <h2>TODO</h2>
<p>Some of the items on the TODO list:</p>
<dl> 
<dt>•</dt> 
<dd>Add a database engine autodetection script/module, to automatically write the <i>.test-database</i> configuration file.</dd>
</dl> <h2>HISTORY</h2>
<p>Quoting Michael Schwern:</p>
<p><i>There's plenty of modules which need a database, and they all have</i> <i>to be configured differently and they're always a PITA when you first</i> <i>install and each and every time they upgrade.</i></p>
<p><i>User setup can be dealt with by making Test::Database a build</i> <i>dependency. As part of Test::Database's install process it walks the</i> <i>user through the configuration process. Once it's done, it writes out</i> <i>a config file and then it's done for good.</i></p>
<p>See &lt;http://www.nntp.perl.org/group/perl.qa/2008/10/msg11645.html&gt; for the thread that led to the creation of Test::Database.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to &quot;&lt;perl-qa@perl.org&gt;&quot; for early comments.</p>
<p>Thanks to Nelson Ferraz for writing DBIx::Slice, the testing of which made me want to have a generic way to obtain a test database.</p>
<p>Thanks to Mark Lawrence for discussing this module with me, and sending me an alternative implementation to show me what he needed.</p>
<p>Thanks to Kristian Koehntopp for helping me write a mysql driver, and to Greg Sabino Mullane for writing a full Postgres driver, none of which made it into the final release because of the complete change in goals and implementation between versions 0.02 and 0.03.</p>
<p>The work leading to the new implementation (version 0.99 and later) was carried on during the Perl QA Hackathon, held in Birmingham in March 2009. Thanks to Birmingham.pm for organizing it and to Booking.com for sending me there.</p>
<p>Thanks to the early adopters: Alexis Sukrieh (SUKRIA), Nicholas Bamber (SILASMONK) and Adam Kennedy (ADAMK).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
