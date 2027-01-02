---
title: "Test::Net::LDAP(3)"
name: "test-net-ldap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-net-ldap/"
description: "Test::Net::LDAP – A Net::LDAP subclass for testing"
---

<p>Test::Net::LDAP – A Net::LDAP subclass for testing</p> <h2>VERSION</h2>
<p>Version 0.07</p> <h2>SYNOPSIS</h2>
<p>Basic testing utility</p><pre><code>    use Test::More tests =&gt; 1;
    use Test::Net::LDAP;
    
    # Create an object, just like Net::LDAP-&gt;new()
    my $ldap = Test::Net::LDAP-&gt;new(...);
    
    # Same as $ldap-&gt;search(), testing the result to see if it is success
    my $search = $ldap-&gt;search_ok(...search args...);
Mocking (See Test::Net::LDAP::Mock)
    use Test::More tests =&gt; 1;
    use Test::Net::LDAP::Util qw(ldap_mockify);
    
    ldap_mockify {
        # Net::LDAP-&gt;new() will invoke Test::Net::LDAP::Mock-&gt;new()
        my $ldap = Net::LDAP-&gt;new('ldap.example.com');
        
        # Add entries to in-memory data tree
        $ldap-&gt;add('uid=user1, ou=users, dc=example, dc=com');
        $ldap-&gt;add('uid=user2, ou=users, dc=example, dc=com');
        
        # Test your application
        ok my_application_routine();
    };</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some testing methods for LDAP operations, such as &quot;search&quot;, &quot;add&quot;, and &quot;modify&quot;, where each method is suffixed with either &quot;_ok&quot; or &quot;_is&quot;.</p>
<p>&quot;Test::Net::LDAP&quot; is a subclass of &quot;Net::LDAP&quot;, so all the methods defined for &quot;Net::LDAP&quot; are available in addition to &quot;search_ok&quot;, &quot;add_is&quot;, etc.</p>
<p>See Test::Net::LDAP::Mock for in-memory testing with fake data, without connecting to the real LDAP servers.</p>
<p>See Test::Net::LDAP::Util for some helper subroutines.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new object. The parameters are the same as &quot;Net::LDAP::new&quot;.</p>

<pre>    my $ldap = Test::Net::LDAP-&gt;new('ldap.example.com');
</pre> <h3>search_ok</h3>
<p>Available methods: &quot;search_ok&quot;, &quot;compare_ok&quot;, &quot;add_ok&quot;, &quot;modify_ok&quot;, &quot;delete_ok&quot;, &quot;moddn_ok&quot;, &quot;bind_ok&quot;, &quot;unbind_ok&quot;, &quot;abandon_ok&quot;</p>
<p>Synopsis:</p>

<pre>    $ldap-&gt;search_ok(@params);
    $ldap-&gt;search_ok(\@params, $name);
</pre>
<p>Invokes the corresponding method with @params passed as arguments, and tests the result to see if the code is &quot;LDAP_SUCCESS&quot;.</p>
<p>Alternatively, @params can be given as an array ref, so that the second argument $name is specified as the test name.</p>
<p>$name is an optional test name, and if it is omitted, the test name is automatically configured based on $method and @params.</p>

<pre>    my $search = $ldap-&gt;search_ok(
        base =&gt; 'dc=example, dc=com', scope =&gt; 'sub', filter =&gt; '(cn=*)',
    );
    my $search = $ldap-&gt;search_ok(
        [base =&gt; 'dc=example, dc=com', scope =&gt; 'sub', filter =&gt; '(cn=*)'],
        'Testing search (cn=*)'
    );
</pre> <h3>search_is</h3>
<p>Available methods: &quot;search_is&quot;, &quot;compare_is&quot;, &quot;add_is&quot;, &quot;modify_is&quot;, &quot;delete_is&quot;, &quot;moddn_is&quot;, &quot;bind_is&quot;, &quot;unbind_is&quot;, &quot;abandon_is&quot;</p>
<p>Synopsis:</p>

<pre>    $ldap-&gt;search_is(\@params, $expect, $name);
</pre>
<p>Invokes the corresponding method with @params passed as arguments, and tests the result to see if the code is equal to $expect.</p>
<p>$expect can be a result code such as &quot;LDAP_NO_SUCH_OBJECT&quot; or an object of &quot;Net::LDAP::Message&quot; returned by LDAP operations.</p>
<p>$name is an optional test name, and if it is omitted, the test name is automatically configured based on $method and @params.</p>

<pre>    use Net::LDAP::Constant qw(LDAP_ALREADY_EXISTS);
    my $mesg = $ldap-&gt;add_is(
        ['uid=duplicate, dc=example, dc=com'],
        LDAP_ALREADY_EXISTS
    );
</pre> <h3>method_ok</h3>
<pre>    $ldap-&gt;method_ok($method, @params);
    $ldap-&gt;method_ok($method, \@params, $name);
</pre>
<p>Invokes the method as &quot;$ldap-&gt;$method(@params)&quot; and tests the result to see if the code is &quot;LDAP_SUCCESS&quot;.</p>
<p>$name is an optional test name, and if it is omitted, the test name is automatically configured based on $method and @params.</p> <h3>method_is</h3>
<pre>    $ldap-&gt;method_is($method, \@params, $expect, $name);
</pre>
<p>Invokes the method as &quot;$ldap-&gt;$method(@params)&quot; and tests the result to see if the code is equal to $expect.</p>
<p>$expect can be a result code such as &quot;LDAP_NO_SUCH_OBJECT&quot; or an object of &quot;Net::LDAP::Message&quot; returned by LDAP operations.</p>
<p>$name is an optional test name, and if it is omitted, the test name is automatically configured based on $method and @params.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::More</li> <li>Net::LDAP</li> <li>Test::Net::LDAP::Mock</li> <li>Test::Net::LDAP::Util</li>
</ul> <h2>AUTHOR</h2>
<p>Mahiro Ando, &quot;&lt;mahiro at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-net-ldap at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Net-LDAP&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Net::LDAP
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub repository (report bugs here) <p>&lt;https://github.com/mahiro/perl-Test-Net-LDAP&gt;</p> </li> <li>RT: CPAN's request tracker (report bugs here, alternatively) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Net-LDAP&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Net-LDAP&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Net-LDAP&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Net-LDAP/&gt;</p> </li>
</ul>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013-2015 Mahiro Ando.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
