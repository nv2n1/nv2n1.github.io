---
title: "DBI::Test(3)"
name: "dbi-test"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-test/"
description: "DBI::Test – Test suite for DBI API"
---

<p>DBI::Test – Test suite for DBI API</p> <h2>SYNOPSIS</h2>
<p>In Makefile.PL:</p><pre><code>    use lib 'lib'; # to allow DBI::Test finds the test cases of your driver
    use DBI::Test::Conf ();
    my @generated_tests = DBI::Test::Conf-&gt;setup();
    WriteMakefile (
        test =&gt; {
            TESTS           =&gt; join (' ' =&gt; 'xt/*.t', @generated_tests),
        },
        clean =&gt; { FILES =&gt; join( " " =&gt; @generated_tests ) }
    );</code></pre><p>You provide</p><pre><code>    package DBI::Test::Your::Namespace::List;
    
    sub test_cases
    {
        return qw(...); # list of the test cases you provide
    }
    
    package DBI::Test::Your::Namespace::Conf;
    
    sub conf
    {
        my %conf = (
            gofer =&gt; {
                         category   =&gt; "Gofer",
                         cat_abbrev =&gt; "g",
                         abbrev     =&gt; "b",
                         init_stub  =&gt; qq(\$ENV{DBI_AUTOPROXY} = 'dbi:Gofer:transport=null;policy=pedantic';),
                         match      =&gt; sub {
                                         my ($self, $test_case, $namespace, $category, $variant) = @_;
                                         ...
                                  },
                         name =&gt; "Gofer Transport",
                       },
                   );
    }
    
    package DBI::Test::Your::Namespace::Case::Your::First;
    
    ... # will be t/your/namespace/your/first.t
    
    package DBI::Test::Your::Namespace::Case::Your::Second;
    
    ... # will be t/your/namespace/your/second.t
    
    1;</code></pre><p>And enhance DBI::Test with own test cases.</p><h2>DESCRIPTION</h2>
<p>This module aims to be a test suite for the DBI API and an underlying DBD driver, to check if the provided functionality is working and complete.</p>
<p>Part of this module is the ability for self-testing using <i>DBI::Mock</i>. This is not designed to be another <i>DBI::PurePerl</i> - it's designed to allow tests can be verified to work as expected in a sandbox. This is, of course, limited to DBI API itself and cannot load any driver nor really execute any action.</p> <h2>EXPORTS</h2> <h3>connect_ok</h3>
<pre>  $dbh = connect_ok($dsn, $user, $pass, \%attrs, $test_name);
</pre>
<p>connect_ok invokes DBI-&gt; and proves the result in an <i>ok</i>. The created database handle ($dbh) is returned, if any.</p> <h3>connect_not_ok</h3>
<pre>  $dbh = connect_not_ok($dsn, $user, $pass, \%attrs, $test_name);
</pre>
<p>connect_not_ok invokes DBI-&gt; and proves the result in an <i>ok</i> (but expects that there is no $dsn returned). The created database handle ($dbh) is returned, if any.</p> <h3>prepare_ok</h3>
<pre>  $sth = prepare_ok($dbh, $stmt, \%attrs, $test_name);
</pre>
<p>prepare_ok invokes $dbh-&gt;prepare and proves the result in an <i>ok</i>. The resulting statement handle ($sth) is returned, if any.</p> <h3>execute_ok</h3>
<pre>  $rv = execute_ok($sth, $test_name);
  $rv = execute_ok($sth, @bind_values, $test_name);
</pre>
<p>execute_ok invokes $sth-&gt;excute and proves the result via <i>ok</i>. The value got from $sth-&gt;execute is returned.</p> <h3>execute_not_ok</h3>
<pre>  $rv = execute_not_ok($sth, $test_name);
  $rv = execute_not_ok($sth, @bind_values, $test_name);
</pre>
<p>execute_not_ok invokes $sth-&gt;excute and proves the result via <i>is(undef)</i>. The value got from $sth-&gt;execute is returned.</p> <h3>do_ok</h3>
<pre>  $rv = do_ok($dbh, $test_name);
  $rv = do_ok($dbh, @bind_values, $test_name);
</pre>
<p>do_ok invokes $dbh-&gt;do and proves the result via <i>ok</i>. The value got from $dbh-&gt;do / $sth-&gt;execute is returned.</p> <h3>do_not_ok</h3>
<pre>  $rv = do_not_ok($dbh, $test_name);
  $rv = do_not_ok($dbh, @bind_values, $test_name);
</pre>
<p>do_not_ok invokes $dbh-&gt;do and proves the result via <i>is(undef)</i>. The value got from $dbh-&gt;do / $sth-&gt;execute is returned.</p> <h2>GOAL</h2> <h3>TODO</h3> <h3>Source</h3>
<p>Recent changes can be (re)viewed in the public GIT repository at GitHub &lt;https://github.com/perl5-dbi/DBI-Test&gt; Feel free to clone your own copy:</p>

<pre> $ git clone https://github.com/perl5-dbi/DBI-Test.git DBI-Test
</pre> <h3>Contact</h3>
<p>We are discussing issues on the DBI development mailing list 1) and on IRC 2)</p>

<pre> 1) The DBI team &lt;dbi-dev@perl.org&gt;
 2) irc.perl.org/6667 #dbi
</pre> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc SQL::Statement
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=DBI-Test&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/DBI-Test&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/s/DBI-Test&gt;</p> </li> <li>CPAN Search <p>&lt;http://search.cpan.org/dist/DBI-Test/&gt;</p> </li>
</ul> <h3>Reporting bugs</h3>
<p>If you think you've found a bug then please read &quot;How to Report Bugs Effectively&quot; by Simon Tatham: &lt;http://www.chiark.greenend.org.uk/~sgtatham/bugs.html&gt;.</p>
<p>Your problem is most likely related to the specific DBD driver module you're using. If that's the case then click on the 'Bugs' link on the &lt;http://metacpan.org&gt; page for your driver. Only submit a bug report against the DBI::Test itself if you're sure that your issue isn't related to the driver you're using.</p> <h2>TEST SUITE</h2>
<p>DBI::Test comes with some basic tests to test itself and DBI::Mock. The same tests are used for basic DBI self-tests as well as testing the SQL::Statement mock driver.</p> <h2>EXAMPLES</h2>
<p>??? Synopsis ???</p> <h2>DIAGNOSTICS</h2>
<p>???</p> <h2>SEE ALSO</h2>
<pre> DBI        - Database independent interface for Perl
 DBI::DBD   - Perl DBI Database Driver Writer's Guide
 Test::More - yet another framework for writing test scripts
</pre> <h2>AUTHOR</h2>
<p>This module is a team-effort. The current team members are</p>

<pre>  H.Merijn Brand   (Tux)
  Jens Rehsack     (Sno)
  Peter Rabbitson  (ribasushi)
  Joakim TE&lt;0x00f8&gt;rmoen   (trmjoa)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C)2013 - The DBI development team</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
