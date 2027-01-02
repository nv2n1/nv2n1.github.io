---
title: "pg_prove(1)"
name: "pg_prove"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_prove/"
description: "pg_prove – A command-line tool for running and harnessing pgTAP tests"
---

<p>pg_prove - A command-line tool for running and harnessing pgTAP tests</p> <h2>Usage</h2>
<pre>  pg_prove tests/
  pg_prove --dbname template1 test*.sql
  pg_prove -d testdb --runtests
</pre> <h2>Description</h2>
<p>&quot;pg_prove&quot; is a command-line application to run one or more pgTAP &lt;https://pgtap.org/&gt; tests in a PostgreSQL database. The output of the tests is harvested and processed by TAP::Harness in order to summarize the results of the test.</p>
<p>&quot;pg_prove&quot; relies on &quot;psql&quot; &lt;https://www.postgresql.org/docs/current/app-psql.html&gt; to run the tests, and therefor supports all of the environment variables &lt;https://www.postgresql.org/docs/current/libpq-envars.html&gt;, as well as the password file &lt;https://www.postgresql.org/docs/current/libpq-pgpass.html&gt; and service file &lt;https://www.postgresql.org/docs/current/libpq-pgservice.html&gt; read by &quot;psql&quot;.</p>
<p>Tests can be written and run in one of two ways, as SQL scripts or as xUnit-style database functions.</p> <h3>Test Scripts</h3>
<p>pgTAP test scripts should consist of a series of SQL statements that output TAP. Here's a simple example that assumes that the pgTAP functions have been installed in the database:</p>

<pre>    -- Start transaction and plan the tests.
    BEGIN;
    SELECT plan(1);
    -- Run the tests.
    SELECT pass( 'My test passed, w00t!' );
    -- Finish the tests and clean up.
    SELECT * FROM finish();
    ROLLBACK;
</pre>
<p>Now run the tests by passing the list of SQL script names or the name of a test directory to &quot;pg_prove&quot;. Here's what it looks like when the pgTAP tests are run with &quot;pg_prove&quot;</p>

<pre>    % pg_prove -U postgres tests/
    tests/coltap.....ok
    tests/hastap.....ok
    tests/moretap....ok
    tests/pg73.......ok
    tests/pktap......ok
    All tests successful.
    Files=5, Tests=216,  1 wallclock secs ( 0.06 usr  0.02 sys +  0.08 cusr  0.07 csys =  0.23 CPU)
    Result: PASS
</pre> <h3>xUnit Test Functions</h3>
<p>pgTAP test functions should return a set of text, and then simply return the values returned by pgTAP functions, like so:</p>

<pre>    CREATE OR REPLACE FUNCTION setup_insert(
    ) RETURNS SETOF TEXT AS $$
        RETURN NEXT is( MAX(nick), NULL, 'Should have no users') FROM users;
        INSERT INTO users (nick) VALUES ('theory');
    $$ LANGUAGE plpgsql;
    Create OR REPLACE FUNCTION test_user(
    ) RETURNS SETOF TEXT AS $$
        SELECT is( nick, 'theory', 'Should have nick') FROM users;
    END;
    $$ LANGUAGE sql;
</pre>
<p>Once you have these functions defined in your database, you can run them with &quot;pg_prove&quot; by using the &quot;--runtests&quot; option.</p>

<pre>    % pg_prove --dbname mydb --runtests
    runtests()....ok
    All tests successful.
    Files=1, Tests=32,  0 wallclock secs ( 0.02 usr  0.01 sys +  0.01 cusr  0.00 csys =  0.04 CPU)
    Result: PASS
</pre>
<p>Be sure to pass the &quot;--schema&quot; option if your test functions are all in one schema, and the &quot;--match&quot; option if they have names that don't start with &quot;test&quot;. For example, if you have all of your test functions in the &quot;test&quot; schema and <i>ending</i> with &quot;test,&quot; run the tests like so:</p>

<pre>    pg_prove --dbname mydb --schema test --match 'test$'
</pre> <h2>Options</h2>
<pre> -b   --psql-bin PSQL        Location of the psql client.
 -d,  --dbname DBNAME        Database to which to connect.
 -U,  --username USERNAME    User with which to connect.
 -h,  --host HOST            Host to which to connect.
 -p,  --port PORT            Port to which to connect.
 -P,  --pset OPTION=VALUE    Set psql key/value printing option.
 -S,  --set VAR=VALUE        Set variables for psql session.
 -R   --runtests             Run xUnit test using runtests().
 -s,  --schema SCHEMA        Schema in which to find xUnit tests.
 -x,  --match REGEX          Regular expression to find xUnit tests.
      --ext                  Set the extension for tests (default .pg)
 -r,  --recurse              Recursively descend into directories.
      --ignore-exit          Ignore exit status from test scripts.
      --trap                 Trap Ctrl-C and print summary on interrupt.
      --harness              Define test harness to use.
 -j,  --jobs N               Run N test jobs in parallel (try 9.)
      --rc RCFILE            Process options from rcfile
      --norc                 Don't process default .proverc
      --state OPTION=VALUE   Set persistent state options.
 -v,  --verbose              Print all test lines.
 -f,  --failures             Show failed tests.
 -o,  --comments             Show comments and diagnostics.
      --directives           Only show results with TODO or SKIP directives.
 -q,  --quiet                Suppress some test output while running tests.
 -Q,  --QUIET                Only print summary results.
      --parse                Show full list of TAP parse errors, if any.
      --normalize            Normalize TAP output in verbose output
 -D   --dry                  Dry run. Show test that would have run.
      --merge                Merge test scripts' STDERR and STDOUT.
 -t   --timer                Print elapsed time after each test.
 -c,  --color                Colored test output (default).
      --nocolor              Do not color test output.
      --shuffle              Run the tests in random order.
      --reverse              Run the tests in reverse order.
 -a,  --archive FILENAME     Store the resulting TAP in an archive file.
      --formatter            Result formatter to use.
      --count                Show X/Y test count when not verbose (default)
      --nocount              Disable the X/Y test count.
 -H,  --help                 Print a usage statement and exit.
 -?,                         Print a usage statement and exit.
 -m,  --man                  Print the complete documentation and exit.
 -V,  --version              Print the version number and exit.
</pre> <h2>Options Details</h2> <h3>Database Options</h3>
<dl> 
<dt>&quot;-b&quot;</dt> 
 
<dt>&quot;--psql-bin&quot;</dt> 
<dd> <pre>  pg_prove --psql-bin /usr/local/pgsql/bin/psql
  pg_prove -b /usr/local/bin/psql
    </pre> <p>Path to the &quot;psql&quot; program, which will be used to actually run the tests. Defaults to <i>psql</i>, which should work well, when it is in your path.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--dbname&quot;</dt> 
<dd> <pre>  pg_prove --dbname try
  pg_prove -d postgres
    </pre> <p>The name of database to which to connect. Defaults to the value of the $PGDATABASE environment variable or to the system username.</p> </dd> 
<dt>&quot;-U&quot;</dt> 
 
<dt>&quot;--username&quot;</dt> 
<dd> <pre>  pg_prove --username foo
  pg_prove -U postgres
    </pre> <p>PostgreSQL user name to connect as. Defaults to the value of the $PGUSER environment variable or to the operating system name of the user running the application.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--host&quot;</dt> 
<dd> <pre>  pg_prove --host pg.example.com
  pg_prove -h dev.local
    </pre> <p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix-domain socket. Defaults to the value of the $PGHOST environment variable or localhost.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--port&quot;</dt> 
<dd> <pre>  pg_prove --port 1234
  pg_prove -p 666
    </pre> <p>Specifies the TCP port or the local Unix-domain socket file extension on which the server is listening for connections. Defaults to the value of the $PGPORT environment variable or, if not set, to the port specified at compile time, usually 5432.</p> </dd> 
<dt>&quot;-P&quot;</dt> 
 
<dt>&quot;--pset&quot;</dt> 
<dd> <pre>  pg_prove --pset tuples_only=0
  pg_prove -P null=[NULL]
    </pre> <p>Specifies printing options in the style of &quot;\pset&quot; in the &quot;psql&quot; program. See &lt;https://www.postgresql.org/docs/current/static/app-psql.html&gt; for details on the supported options.</p> </dd> 
<dt>&quot;-S&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd> <pre>  pg_prove --set MY_CONTRACT=321
  pg_prove -S TEST_SEARCH_PATH=test,public
    </pre> <p>Sets local variables for psql in the style of &quot;\set&quot; in the &quot;psql&quot; program. See &lt;https://www.postgresql.org/docs/current/static/app-psql.html&gt; for details on the supported options.</p> </dd> 
<dt>&quot;--runtests&quot;</dt> 
<dd> <pre>  pg_prove --runtests
  pg_prove -r
    </pre> <p>Don't run any test scripts, but just use the runtests() pgTAP function to run xUnit tests. This ends up looking like a single test script has been run, when in fact no test scripts have been run. Instead, &quot;pg_prove&quot; tells &quot;psql&quot; to run something like:</p>  <pre>  psql --command 'SELECT * FROM runtests()'
    </pre> <p>You should use this option when you've written your tests in xUnit style, where they're all defined in test functions already loaded in the database.</p> </dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--schema&quot;</dt> 
<dd> <pre>  pg_prove --schema test
  pg_prove -s mytest
    </pre> <p>Used with &quot;--runtests&quot;, and, in fact, implicitly forces &quot;--runtests&quot; to be true. This option can be used to specify the name of a schema in which to find xUnit functions to run. Basically, it tells &quot;psql&quot; to run something like:</p>  <pre>  psql --command &quot;SELECT * FROM runtests('test'::name)&quot;
    </pre> </dd> 
<dt>&quot;-x&quot;</dt> 
 
<dt>&quot;--match&quot;</dt> 
<dd> <pre>  pg_prove --match 'test$'
  pg_prove -x _test_
    </pre> <p>Used with &quot;--runtests&quot;, and, in fact, implicitly forces &quot;--runtests&quot; to be true. This option can be used to specify a POSIX regular expression that will be used to search for xUnit functions to run. Basically, it tells &quot;psql&quot; to run something like:</p>  <pre>  psql --command &quot;SELECT * FROM runtests('_test_'::text)&quot;
    </pre> <p>This will run any visible functions with the string &quot;_test_&quot; in their names. This can be especially useful if you just want to run a single test in a given schema. For example, this:</p>  <pre>  pg_prove --schema testing --match '^test_widgets$'
    </pre> <p>Will have &quot;psql&quot; execute the runtests() function like so:</p>  <pre> SELECT * FROM runtests('testing'::name, '^test_widgets$'::text);
    </pre> </dd>
</dl> <h3>Behavioral Options</h3>
<dl> 
<dt>&quot;--ext&quot;</dt> 
<dd> <pre>  pg_prove --ext .sql tests/
    </pre> <p>Set the extension for test files (default <i>.pg</i>). May be specified multiple times if you have test scripts with multiple extensions, though all must be pgTAP tests:</p>  <pre>  pg_prove --ext .sql --ext .pg --ext .pgt
    </pre> <p>If you want to mix pgTAP tests with other TAP-emitting tests, like Perl tests, use &quot;prove&quot; instead, where &quot;--ext&quot; identifies any test file, and &quot;--pgtap-option suffix=&quot; lets you specify one or more extensions for pgTAP tests.</p>  <pre>  prove --source Perl \
        --ext .t --ext .pg \
        --source pgTAP --pgtap-option suffix=.pg
    </pre> </dd> 
<dt>&quot;-r&quot;</dt> 
 
<dt>&quot;--recurse&quot;</dt> 
<dd> <pre>  pg_prove --recurse tests/
  pg_prove --recurse sql/
    </pre> <p>Recursively descend into directories when searching for tests. Be sure to specify &quot;--ext&quot; if your tests do not end in &quot;.pg&quot;. Not relevant with &quot;--runtests&quot;.</p> </dd> 
<dt>&quot;--ignore-exit&quot;</dt> 
<dd> <pre>  pg_prove --ignore-exit
    </pre> <p>Ignore exit status from test scripts. Normally if a script triggers a database exception, &quot;psql&quot; will exit with an error code and, even if all tests passed, the test will be considered a failure. Use &quot;--ignore-exit&quot; to ignore such situations (at your own peril).</p> </dd> 
<dt>&quot;--trap&quot;</dt> 
<dd> <pre>  pg_prove --trap
    </pre> <p>Trap &quot;Ctrl-C&quot; and print a summary on interrupt.</p> </dd> 
<dt>&quot;--harness&quot;</dt> 
<dd> <pre>  pg_prove --harness TAP::Harness::Color
    </pre> <p>Specify a subclass of TAP::Harness to use for the test harness. Defaults to TAP::Harness (unless &quot;--archive&quot; is specified, in which case it uses TAP::Harness::Archive).</p> </dd> 
<dt>&quot;-j&quot;</dt> 
 
<dt>&quot;-jobs&quot;</dt> 
<dd>Run N test jobs in parallel (try 9.)</dd> 
<dt>&quot;--rc&quot;</dt> 
<dd> <pre>  pg_prove --rc pg_prove.rc
    </pre> <p>Process options from the specified configuration file.</p> <p>If &quot;--rc&quot; is not specified and <i>./.proverc</i> or <i>~/.proverc</i> exist, they will be read and the options they contain processed before the command line options. Options in configuration files are specified in the same way as command line options:</p>  <pre>           # .proverc
           --state=hot,fast,save
           -j9
    </pre> <p>Under Windows and VMS the option file is named <i>_proverc</i> rather than <i>.proverc</i> and is sought only in the current directory.</p> <p>Due to how options are loaded you cannot use <i>.proverc</i> for &quot;pg_prove&quot;-specific options, only &quot;prove&quot; options. However, &lt;pg_prove&gt; does support all of the usual libpq Environment Variables &lt;https://www.postgresql.org/docs/current/static/libpq-envars.html&gt;.</p> </dd> 
<dt>&quot;--norc&quot;</dt> 
<dd>Do not process <i>./.proverc</i> or <i>~/.proverc</i>.</dd> 
<dt>&quot;--state&quot;</dt> 
<dd>You can ask &quot;pg_prove&quot; to remember the state of previous test runs and select and/or order the tests to be run based on that saved state. <p>The &quot;--state&quot; switch requires an argument which must be a comma separated list of one or more of the following options.</p> </dd>
</dl> <dl> 
<dt>&quot;last&quot;</dt> 
<dd>Run the same tests as the last time the state was saved. This makes it possible, for example, to recreate the ordering of a shuffled test.  <pre>    # Run all tests in random order
    pg_prove --state save --shuffle
    # Run them again in the same order
    pg_prove --state last
    </pre> </dd> 
<dt>&quot;failed&quot;</dt> 
<dd>Run only the tests that failed on the last run.  <pre>    # Run all tests
    pg_prove --state save
    # Run failures
    pg_prove --state failed
    </pre> <p>If you also specify the &quot;save&quot; option newly passing tests will be excluded from subsequent runs.</p>  <pre>    # Repeat until no more failures
    pg_prove --state failed,save
    </pre> </dd> 
<dt>&quot;passed&quot;</dt> 
<dd>Run only the passed tests from last time. Useful to make sure that no new problems have been introduced.</dd> 
<dt>&quot;all&quot;</dt> 
<dd>Run all tests in normal order. Multiple options may be specified, so to run all tests with the failures from last time first:  <pre>    pg_prove --state failed,all,save
    </pre> </dd> 
<dt>&quot;hot&quot;</dt> 
<dd>Run the tests that most recently failed first. The last failure time of each test is stored. The &quot;hot&quot; option causes tests to be run in most-recent- failure order.  <pre>    pg_prove --state hot,save
    </pre> <p>Tests that have never failed will not be selected. To run all tests with the most recently failed first use</p>  <pre>    pg_prove --state hot,all,save
    </pre> <p>This combination of options may also be specified thus</p>  <pre>    pg_prove --state adrian
    </pre> </dd> 
<dt>&quot;todo&quot;</dt> 
<dd>Run any tests with todos.</dd> 
<dt>&quot;slow&quot;</dt> 
<dd>Run the tests in slowest to fastest order. This is useful in conjunction with the &quot;-j&quot; parallel testing switch to ensure that your slowest tests start running first.  <pre>    pg_prove --state slow -j9
    </pre> </dd> 
<dt>&quot;fast&quot;</dt> 
<dd>Run test tests in fastest to slowest order.</dd> 
<dt>&quot;new&quot;</dt> 
<dd>Run the tests in newest to oldest order based on the modification times of the test scripts.</dd> 
<dt>&quot;old&quot;</dt> 
<dd>Run the tests in oldest to newest order.</dd> 
<dt>&quot;fresh&quot;</dt> 
<dd>Run those test scripts that have been modified since the last test run.</dd> 
<dt>&quot;save&quot;</dt> 
<dd>Save the state on exit. The state is stored in a file called <i>.pg_prove</i> (<i>_pg_prove</i> on Windows and VMS) in the current directory.</dd>
</dl> <p>The &quot;--state&quot; switch may be used more than once.</p>

<pre>    pg_prove --state hot --state all,save
</pre> <h3>Display Options</h3>
<dl> 
<dt>&quot;-v&quot;</dt> 
 
<dt>&quot;--verbose&quot;</dt> 
<dd> <pre>  pg_prove --verbose
  pg_prove -v
    </pre> <p>Display standard output of test scripts while running them. This behavior can also be triggered by setting the $TEST_VERBOSE environment variable to a true value.</p> </dd> 
<dt>&quot;-f&quot;</dt> 
 
<dt>&quot;--failures&quot;</dt> 
<dd> <pre>  pg_prove --failures
  pg_prove -f
    </pre> <p>Show failed tests.</p> </dd> 
<dt>&quot;-o&quot;</dt> 
 
<dt>&quot;--comments&quot;</dt> 
<dd>Show comments, such as diagnostics output by diag(). Enabled by default. use &quot;--no-comments&quot; to disable.</dd> 
<dt>&quot;--directives&quot;</dt> 
<dd> <pre>  pg_prove --directives
    </pre> <p>Only show results with TODO or SKIP directives.</p> </dd> 
<dt>&quot;-q&quot;</dt> 
 
<dt>&quot;--quiet&quot;</dt> 
<dd> <pre>  pg_prove --quiet
  pg_prove -q
    </pre> <p>Suppress some test output while running tests.</p> </dd> 
<dt>&quot;-Q&quot;</dt> 
 
<dt>&quot;--QUIET&quot;</dt> 
<dd> <pre>  pg_prove --QUIET
  pg_prove -Q
    </pre> <p>Only print summary results.</p> </dd> 
<dt>&quot;--parse&quot;</dt> 
<dd> <pre>  pg_prove --parse
    </pre> <p>Enables the display of any TAP parsing errors as tests run. Useful for debugging new TAP emitters.</p> </dd> 
<dt>&quot;--normalize&quot;</dt> 
<dd> <pre>  pg_prove --normalize
    </pre> <p>Normalize TAP output in verbose output. Errors in the harnessed TAP corrected by the parser will be corrected.</p> </dd> 
<dt>&quot;--dry&quot;</dt> 
 
<dt>&quot;-D&quot;</dt> 
<dd> <pre>  pg_prove --dry tests/
  pg_prove -D
    </pre> <p>Dry run. Just outputs a list of the tests that would have been run.</p> </dd> 
<dt>&quot;--merge&quot;</dt> 
<dd>Merge test scripts' &quot;STDERR&quot; with their &quot;STDOUT&quot;. Not really relevant to pgTAP tests, which only print to &quot;STDERR&quot; when an exception is thrown.</dd> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--timer&quot;</dt> 
<dd> <pre>  pg_prove --timer
  pg_prove -t
    </pre> <p>Print elapsed time after each test file.</p> </dd> 
<dt>&quot;-c&quot;</dt> 
 
<dt>&quot;--color&quot;</dt> 
<dd> <pre>  pg_prove --color
  pg_prove -c
    </pre> <p>Display test results in color. Colored test output is the default, but if output is not to a terminal, color is disabled.</p> <p>Requires Term::ANSIColor on Unix-like platforms and Win32::Console on Windows. If the necessary module is not installed colored output will not be available.</p> </dd> 
<dt>&quot;--nocolor&quot;</dt> 
<dd>Do not display test results in color.</dd> 
<dt>&quot;--shuffle&quot;</dt> 
<dd> <pre>  pg_prove --shuffle tests/
    </pre> <p>Test scripts are normally run in alphabetical order. Use &quot;--reverse&quot; to run them in in random order. Not relevant when used with &quot;--runtests&quot;.</p> </dd> 
<dt>&quot;--reverse&quot;</dt> 
<dd> <pre>  pg_prove --reverse tests/
    </pre> <p>Test scripts are normally run in alphabetical order. Use &quot;--reverse&quot; to run them in reverse order. Not relevant when used with &quot;--runtests&quot;.</p> </dd> 
<dt>&quot;-a&quot;</dt> 
 
<dt>&quot;--archive&quot;</dt> 
<dd> <pre>  pg_prove --archive tap.tar.gz
  pg_prove -a test_output.tar
    </pre> <p>Send the TAP output to a TAP archive file as well as to the normal output destination. The archive formats supported are <i>.tar</i> and <i>.tar.gz</i>.</p> </dd> 
<dt>&quot;-f&quot;</dt> 
 
<dt>&quot;--formatter&quot;</dt> 
<dd> <pre>  pg_prove --formatter TAP::Formatter::File
  pg_prove -f TAP::Formatter::Console
    </pre> <p>The name of the class to use to format output. The default is TAP::Formatter::Console, or TAP::Formatter::File if the output isn't a TTY.</p> </dd> 
<dt>&quot;--count&quot;</dt> 
<dd> <pre>  pg_prove --count
    </pre> <p>Show the X/Y test count as tests run when not verbose (default).</p> </dd> 
<dt>&quot;--nocount&quot;</dt> 
<dd> <pre>  pg_prove --nocount
    </pre> <p>Disable the display of the X/Y test count as tests run.</p> </dd>
</dl> <h3>Metadata Options</h3>
<dl> 
<dt>&quot;-H&quot;</dt> 
 
<dt>&quot;-?&quot;</dt> 
 
<dt>&quot;--help&quot;</dt> 
<dd> <pre>  pg_prove --help
  pg_prove -H
    </pre> <p>Outputs a brief description of the options supported by &quot;pg_prove&quot; and exits.</p> </dd> 
<dt>&quot;-m&quot;</dt> 
 
<dt>&quot;--man&quot;</dt> 
<dd> <pre>  pg_prove --man
  pg_prove -m
    </pre> <p>Outputs this documentation and exits.</p> </dd> 
<dt>&quot;-V&quot;</dt> 
 
<dt>&quot;--version&quot;</dt> 
<dd> <pre>  pg_prove --version
  pg_prove -V
    </pre> <p>Outputs the program name and version and exits.</p> </dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;dwheeler@cpan.org&gt;</p> <h2>Copyright</h2>
<p>Copyright (c) 2008-2025 David E. Wheeler. Some Rights Reserved.</p>
