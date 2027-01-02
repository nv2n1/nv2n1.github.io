---
title: "Test::Database::Tutorial(3)"
name: "test-database-tutorial"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-database-tutorial/"
description: "Test::Database::Tutorial – How to use Test::Database"
---

<p>Test::Database::Tutorial – How to use Test::Database</p> <h2>INTRODUCTION</h2>
<p>The goal of the Test::Database module is to provide easy to use test databases for test scripts that need them.</p> <h3>The problem</h3>
<p>Until now, when a test script needed a database, it either used SQLite (or some other easy to setup database), or required some environment variables to be present, or used default credentials, or even set up the database by itself.</p>
<p>Most of those methods have pros and cons:</p>
<ul> <li>using SQLite <p>No setup needed, but the test script can only use SQLite's dialect of SQL. So much for portability across database engines.</p> </li> <li>using environment variables <p>The environment variables are different for every module to test, and usually only the main developers/testers know about them. Since most of the CPAN testers probably don't bother setting them up, these modules are most certainly undertested.</p> </li> <li>using default credentials <p>Typically using 'root' and '' to connect to the &quot;test&quot; MySQL database, these test script assume a default installation on the host system. These credentials often provide full access to the database engine, which is a security risk in itself (see below).</p> </li> <li>setting up the database by itself <p>This method usually uses the default credentials to access an account with enough privileges to create a database. The host system data may be at risk!</p> </li>
</ul> <h3>A solution: Test::Database</h3>
<p>Many modules use a database to store their data, and often support several database engines.</p>
<p>Wouldn't it be nice to be able to test on all the supported databases that are available on the test system? Without breaking (into) anything?</p>
<p>This is the goal of the Test::Database module. It supports:</p>
<ul> <li>getting DSN information from a list of pre-configured database and engines</li> <li>automatic detection of &quot;file-based&quot; database engines (typically, SQLite).</li>
</ul>
<p>The rest of this document describes various use cases for Test::Database.</p> <h2>MODULE AND TEST AUTHOR</h2>
<p>Test::Database has a single interface for test authors:</p>

<pre>    my @handles = Test::Database-&gt;handles( @requests );
</pre>
<p>@request is a list of &quot;requests&quot; for databases handles. Requests must declare the DBD they expect, and can optionally add version-based limitations (only available for drivers supported by Test::Database).</p>
<p>The handles returned are objects of the Test::Database::Handle class.</p>
<p>The data contained in the database is never destroyed or cleaned up by Test::Database, so it's perfectly fine to have a startup script that will setup the necessary tables and test data, several tests scripts that will build and update the data, and a eventually a teardown script that will drop all created tables.</p>
<p>Test::Database can return two types of databases handles:</p>
<ul> <li>either a handle to a newly created database (created especially at the test script's request)</li> <li>or a handle to an already existing database</li>
</ul>
<p>There is no way for the test script to tell the difference.</p>
<p>In any case, the database is assumed to provide &quot;DROP TABLE&quot; and &quot;CREATE TABLE&quot; rights, and the test script is by definition allowed to do whatever it pleases with the tables that exist in the database.</p>
<p>Note that Test::Database supports any DSN, not just those for which it has a driver. If your module supports Oracle, you can add 'Oracle' to your list of requests, and if the host owner configured a &quot;dsn&quot; pointing at an Oracle database, then it will be available for your tests.</p> <h3>Specific database support</h3>
<p>It is possible to request specific versions of a database engine.</p>

<pre>    use Test::Database;
    # request database handles for all available databases
    my @handles = Test::Database-&gt;handles();
    # or for only the databases we support
    my @handles = Test::Database-&gt;handles(
        { dbd =&gt; 'SQLite' },
        { dbd =&gt; 'SQLite2' },
        { dbd =&gt; 'mysql', min_version =&gt; '4.0' },
    );
</pre>
<p>See Test::Database documentation for details about how to write a request.</p> <h3>Testing on a development box</h3>
<p>The first systems on which you are going to test your module are the ones you own. On these system, it's up to you to configure the databases you want to make available.</p>
<p>A typical <i>~/.test-database</i> configuration file would look like this:</p>

<pre>    dsn      = dbi:mysql:database=test
    username = root
    dsn      = dbi:Pg:database=test
    username = postgres
    dsn      = dbi:Oracle:test
</pre>
<p>There is no need to add &quot;dsn&quot; sections for file-based drivers (at least the ones that have a corresponding Test::Database::Driver), since the module will automatically detect the available ones and create databases as needed.</p>
<p>To find out which of the DBD that Test::Database supports are installed, use the following one-liner:</p>

<pre>    $ perl -MTest::Database -le 'print for Test::Database-&gt;list_drivers(&quot;available&quot;)'
    DBM
    SQLite
    mysql
</pre>
<p>With no parameter, it will return the list of configured ones:</p>

<pre>    $ perl -MTest::Database -le 'print for Test::Database-&gt;list_drivers()'
    DBM
    SQLite
</pre> <h2>CPAN TESTER</h2>
<p>The main goal of Test::Database from the point of view of a tester is: &quot;configure once, test everything&quot;.</p>
<p>As a CPAN tester, once you have installed Test::Database, you should edit the local equivalent of <i>~/.test-database</i> for the user that will be running the CPAN test suites.</p> <h3>&quot;dsn&quot; versus &quot;driver_dsn&quot;</h3>
<p>&quot;dsn&quot; sections define the information needed to connect to a single database. Any database listed here can be used by any test script that requests it.</p>
<p>&quot;driver_dsn&quot; sections define the information needed to connect to a database engine (a &quot;driver&quot;) with sufficient rights to run a &quot;CREATE DATABASE&quot; command. This allows Test::Database to create the databases on demand, thus ensuring every test suite will get a specific database.</p>
<p>If you have file-based database engine, there is nothing to setup, as Test::Database is able to detect available file-based engines and use them as needed.</p>
<p>Other database engines like &quot;mysql&quot; and &quot;Pg&quot; require a little more configuration. For example, here's the content of my <i>~/.test-database</i> configuration file:</p>

<pre>    driver_dsn  = dbi:mysql:
    username    = root
    
    driver_dsn  = dbi:Pg:
    username    = postgres
</pre>
<p>For &quot;Pg&quot;, I had to edit the <i>pg_hba.cong</i> file in <i>/etc</i> to make sure anyone would be able to connect as the &quot;postgres&quot; user, for example.</p> <h3>Several test hosts accessing the same database engine</h3>
<p>If you have a large scale testing setup, you may want to setup a single MySQL or Postgres instance for all your test hosts, rather than one per test host.</p>
<p>Databases created by Test::Database::Driver (using a configured &quot;driver_dsn&quot; have a name built after the following template: &quot;tdd_<i>driver</i>_<i>login</i>_<i>n</i>&quot;, where <i>driver</i> is the DBD name, <i>login</i> is the login of the user running Test::Database and <i>n</i> a number that</p>
<p>If the same database server is used by several host running Test::Database from the same user account, there is a race condition during with two different host may try to create the a database with the same name. A simple trick to avoid this is to add a &quot;key&quot; section to the <i>~/.test-database</i> configuration file.</p>
<p>If the &quot;key&quot; entry exists, the template used by Test::Database::Driver to create new databases is &quot;tdd_<i>driver</i>_<i>login</i>_<i>key</i>_<i>n</i>&quot;.</p> <h3>Cleaning the test drivers</h3>
<p>When given a &quot;driver_dsn&quot;, Test::Database will use it to create a database for each test suite that requests one. Some mapping information is created to ensure the same test suite always receives a handle to the same database. (The mapping of test suite to database is based on the current working directory when Test::Database is loaded).</p>
<p>After a while, your database engine may fill up with unused test databases.</p>
<p>All drivers store their mapping information in the system's temporary directory, so the mapping information is relatively volatile, which implies more unused test databases (at least for non file-based drivers, since the file-based drivers store their database files in the system's temporary directory too).</p>
<p>The following one-liner will list all the existing databases that were created by Test::Database in your configured drivers:</p>

<pre>    perl -MTest::Database -le 'print join &quot;\n  &quot;, $_-&gt;name, $_-&gt;databases for Test::Database-&gt;drivers'
</pre>
<p>Example output:</p>

<pre>    CSV
      tdd_csv_book_0
      tdd_csv_book_1
    DBM
    SQLite
      tdd_sqlite_book_0
      tdd_sqlite_book_1
    SQLite2
      tdd_sqlite2_book_0
    mysql
      tdd_mysql_book_0
      tdd_mysql_book_1
</pre>
<p>The following one-liner will drop them all:</p>

<pre>    perl -MTest::Database -le 'for$d(Test::Database-&gt;drivers){$d-&gt;drop_database($_)for$d-&gt;databases}'
</pre>
<p>If a &quot;key&quot; has been defined in the configuration, only the databases corresponding to that key will be dropped.</p> <h2>ADDING SUPPORT FOR A NEW DATABASE ENGINE</h2>
<p>Test::Database currently supports the following DBD drivers: &quot;CSV&quot;, &quot;DBM&quot;, &quot;mysql&quot;, &quot;Pg&quot;, &quot;SQLite2&quot;, &quot;SQLite&quot;.</p>
<p>Adding a new driver requires writing a corresponding Test::Database::Driver subclass, having the same name as the original &quot;DBD&quot; driver.</p>
<p>An example module is provided in <i>eg/MyDriver.pm</i>, and the other drivers can also be used as an example. See also the <i>WRITING A</i> <i>DRIVER FOR YOUR DATABASE OF CHOICE</i> section in the documentation for Test::Database::Driver.</p> <h2>WHERE DO DSN COME FROM?</h2>
<p>The following ASCII-art graph shows where the Test::Database::Handle objects returned by the &quot;handles()&quot; method come from:</p>

<pre>    ,-------------,      ,-------------,      ,--------------,
    |   DSN from  |      | File-based  |      | Drivers from |
    | config file |      |   drivers   |      |  config file |
    '-------------'      '-------------'      '--------------'
           |                   |                      |
           |                   |    ,-----------,     |
           |                   '---&gt;| Available |&lt;----'
           |                        |  drivers  |
           |                        '-----------'
           |                              |
           |              ,-----------,   |
           '-------------&gt;| Available |&lt;--'
                          |    DSN    |
                          '-----------'
</pre>
<p>Here are a few details about the &quot;handles()&quot; method works:</p>
<ul> <li>Test::Database maintains a list of Test::Database::Handle objects computed from the DSN listed in the configuration. <p>The handles matching the request are selected.</p> </li> <li>Test::Database also maintains a list of Test::Database::Driver objects computed from the list of supported file-based drivers that are locally available and from the list in the configuration file. <p>The list of matching drivers is computed from the requests. Each driver is then requested to provide an existing database (using its existing mapping information) or to create one if needed, and returns the corresponding Test::Database::Handle objects.</p> </li> <li>Finally, all the collected Test::Database::Handle objects are returned.</li>
</ul>
<p>So, without any configuration, Test::Database will only be able to provide file-based databases. It is also recommended to <b>not</b> put DSN or driver information for the file-based database engines that have a corresponding Test::Database::Driver class, since it will cause &quot;handles()&quot; to return several handles for the same database engine.</p> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK), &quot;&lt;book@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009-2010 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>You can redistribute this tutorial and/or modify it under the same terms as Perl itself.</p>
