---
title: "Test::Net::LDAP::Mock(3)"
name: "test-net-ldap-mock"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-net-ldap-mock/"
description: "Test::Net::LDAP::Mock – A mock LDAP client with simulated search in memory"
---

<p>Test::Net::LDAP::Mock – A mock LDAP client with simulated search in memory</p> <h2>SYNOPSIS</h2>
<p>All the LDAP operations are performed in memory, instead of connecting to the real LDAP server.</p><pre><code>    use Test::Net::LDAP::Mock;
    my $ldap = Test::Net::LDAP::Mock-&gt;new();</code></pre><p>"Test::Net::LDAP::Mock" is a subclass of Test::Net::LDAP, which is a subclass of Net::LDAP.</p><p>In the actual test code, "ldap_mockify" in Test::Net::LDAP::Util should be used to mock all the "Net::LDAP" instances in your application code.</p><pre><code>    use Test::More tests =&gt; 1;
    use Test::Net::LDAP::Util qw(ldap_mockify);
    
    ldap_mockify {
        # Anywhere in this block, all the occurrences of Net::LDAP::new are
        # replaced by Test::Net::LDAP::Mock::new
        ok my_application_routine();
    };</code></pre><p>Note: if no LDAP entries have been added to the in-memory directory, the "search" method will silently succeed with no entries found.</p><p>Below is an example to set up some fake data for particular test cases.</p><pre><code>    use Test::More tests =&gt; 1;
    use Test::Net::LDAP::Util qw(ldap_mockify);
    
    ldap_mockify {
        my $ldap = Net::LDAP-&gt;new('ldap.example.com');
        
        $ldap-&gt;add('uid=user1, ou=users, dc=example, dc=com');
        $ldap-&gt;add('uid=user2, ou=users, dc=example, dc=com');
        $ldap-&gt;add('cn=group1, ou=groups, dc=example, dc=com', attrs =&gt; [
            member =&gt; [
                'uid=user1, ou=users, dc=example, dc=com',
                'uid=user2, ou=users, dc=example, dc=com',
            ]
        ]);
        
        ok my_application_routine();
    };</code></pre><p>"Test::Net::LDAP::Mock" maintains a shared LDAP directory tree for the same host/port, while it separates the directory trees for different host/port combinations. Thus, it is important to specify a correct server location consistently.</p><h2>DESCRIPTION</h2> <h3>Overview</h3>
<p>&quot;Test::Net::LDAP::Mock&quot; provides all the operations of &quot;Net::LDAP&quot;, while they are performed in memory with fake data that are set up just for testing.</p>
<p>It is most useful for developers who write testing for an application that uses LDAP search, while they do not have full control over the organizational LDAP server. In many cases, developers do not have write access to the LDAP data, and the organizational information changes over time, which makes it difficult to write stable test cases with LDAP. &quot;Test::Net::LDAP::Mock&quot; helps developers set up any fake LDAP directory tree in memory, so that they can test sufficient varieties of senarios for the application.</p>
<p>Without this module, an alternative way to test an application using LDAP is to run a real server locally during testing. (See how &quot;Net::LDAP&quot; is tested with a local OpenLDAP server.) However, it may not be always trivial to set up such a server with correct configurations and schemas, where this module makes testing easier.</p> <h3>LDAP Schema</h3>
<p>In the current version, the LDAP schema is ignored when entries are added or modified, although a schema can optionally be specified only for the search filter matching (based on Net::LDAP::FilterMatch).</p>
<p>An advantage is that it is much easier to set up fake data with any arbitrary LDAP attributes than to care about all the restrictions with the schema. A disadvantage is that it cannot test schema-sensitive cases.</p> <h3>Controls</h3>
<p>LDAPv3 controls are not supported (yet). The &quot;control&quot; parameter given as an argument of a method will be ignored.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new object. It does not connect to the real LDAP server. Each object is associated with a shared LDAP data tree in memory, depending on the target (host/port/path) and scheme (ldap/ldaps/ldapi).</p>

<pre>    Test::Net::LDAP::Mock-&gt;new();
    Test::Net::LDAP::Mock-&gt;new('ldap.example.com', port =&gt; 3389);
</pre> <h3>mockify</h3>
<pre>    Test::Net::LDAP::Mock-&gt;mockify(sub {
        # CODE
    });
</pre>
<p>Inside the code block (recursively), all the occurrences of &quot;Net::LDAP::new&quot; are replaced by &quot;Test::Net::LDAP::Mock::new&quot;.</p>
<p>Subclasses of &quot;Net::LDAP&quot; are also mockified. &quot;Test::Net::LDAP::Mock&quot; is inserted into @ISA of each subclass, only within the context of &quot;mockify&quot;.</p>
<p>See also: &quot;ldap_mockify&quot; in Test::Net::LDAP::Util.</p> <h3>mock_data</h3>
<p>Retrieves the currently associated data tree (for the internal purpose only).</p> <h3>mock_schema</h3>
<p>Gets or sets the LDAP schema (Net::LDAP::Schema object) for the currently associated data tree.</p>
<p>In this version, the schema is used only for the search filter matching (based on Net::LDAP::FilterMatch internally). It has no effect for any modification operations such as &quot;add&quot;, &quot;modify&quot;, and &quot;delete&quot;.</p> <h3>mock_root_dse</h3>
<p>Gets or sets the root DSE (Net::LDAP::RootDSE) for the currently associated data tree.</p>
<p>This should be set up as part of the test fixture before any successive call to the &quot;root_dse()&quot; method, since Net::LDAP will cache the returned object.</p>

<pre>    $ldap-&gt;mock_root_dse(
        namingContexts =&gt; 'dc=example,dc=com'
    );
</pre>
<p>Note: the namingContexts value has no effect on the restriction with the topmost DN. In other words, even if namingContexts is set to 'dc=example,dc=com', the &quot;add()&quot; method still allows you to add an entry to 'dc=somewhere-else'.</p> <h3>mock_bind</h3>
<p>Gets or sets a LDAP result code (and optionally a message) that will be used as a message returned by a later &quot;bind()&quot; call.</p>

<pre>    use Net::LDAP::Constant qw(LDAP_INVALID_CREDENTIALS);
    $ldap-&gt;mock_bind(LDAP_INVALID_CREDENTIALS);
    $ldap-&gt;mock_bind(LDAP_INVALID_CREDENTIALS, 'Login failed');
    # ...
    my $mesg = $ldap-&gt;bind(...);
    $mesg-&gt;code &amp;&amp; die $mesg-&gt;error; #=&gt; die('Login failed')
</pre>
<p>In the list context, it returns an array of the code and message. In the scalar context, it returns the code only.</p>
<p>Alternatively, this method can take a callback subroutine:</p>

<pre>    $ldap-&gt;mock_bind(sub {
        my $arg = shift;
        # Validate $arg-&gt;{dn} and $arg-&gt;{password}, etc.
        if (...invalid credentials...) {
            return LDAP_INVALID_CREDENTIALS;
        }
    });
</pre>
<p>The callback can return a single value as the LDAP result code or an array in the form &quot;($code, $message)&quot;. If the callback returns nothing (or &quot;undef&quot;), it is regarded as &quot;LDAP_SUCCESS&quot;.</p> <h3>mock_password</h3>
<p>Gets or sets the password for the simple password authentication with &quot;bind()&quot;.</p>

<pre>    $ldap-&gt;mock_password('uid=test, dc=example, dc=com' =&gt; 'test_password');
    # Caution: Passwords should usually *not* be hard-coded like this. Consider to load
    # passwords from a config file, etc.
</pre>
<p>The passwords are stored with the entry node in the data tree.</p>
<p>Once this method is used, the &quot;bind()&quot; call will check the credentials whenever the &quot;password&quot; parameter is passed. Anonymous binding and all the other authentication methods are not affected.</p> <h3>mock_target</h3>
<p>Gets or sets the target scheme://host:port to normalize the way for successive &quot;Test::Net::LDAP::Mock&quot; objects to resolve the associated data tree.</p>
<p>It is useful when normalizing the target scheme://host:port for different combinations. For example, if there are sub-domains (such as ldap1.example.com and ldap2.example.com) that share the same data tree, the target host should be normalized to be the single master server (such as ldap.example.com).</p>

<pre>    Test::Net::LDAP::Mock-&gt;mock_target('ldap.example.com');
    Test::Net::LDAP::Mock-&gt;mock_target('ldap.example.com', port =&gt; 3389);
    Test::Net::LDAP::Mock-&gt;mock_target(['ldap.example.com', {port =&gt; 3389}]);
    Test::Net::LDAP::Mock-&gt;mock_target({scheme =&gt; 'ldaps', port =&gt; 3389});
</pre>
<p>Since this will affect all the successive calls to instantiate &quot;Test::Net::LDAP::Mock&quot;, it may not be ideal when your application uses connections to multiple LDAP servers. In that case, you can specify a callback that will be invoked each time a &quot;Test::Net::LDAP::Mock&quot; object is instantiated.</p>

<pre>    Test::Net::LDAP::Mock-&gt;mock_target(sub {
        my ($host, $arg) = @_;
        # Normalize $host, $arg-&gt;{port}, and $arg-&gt;{scheme}
        $host = 'ldap.example1.com' if $host =~ /\.example1\.com$/;
        $host = 'ldap.example2.com' if $host =~ /\.example2\.com$/;
        return ($host, $arg);
    });
</pre> <h3>search</h3>
<p>Searches for entries in the currently associated data tree.</p>

<pre>    $ldap-&gt;search(
        base =&gt; 'dc=example, dc=com', scope =&gt; 'sub',
        filter =&gt; '(cn=*)', attrs =&gt; ['uid', 'cn']
    );
</pre>
<p>See &quot;search&quot; in Net::LDAP for more parameter usage.</p> <h3>compare</h3>
<p>Compares an attribute/value pair with an entry in the currently associated data tree.</p>

<pre>    $ldap-&gt;compare('uid=test, dc=example, dc=com',
        attr =&gt; 'cn',
        value =&gt; 'Test'
    );
</pre>
<p>See &quot;compare&quot; in Net::LDAP for more parameter usage.</p> <h3>add</h3>
<p>Adds an entry to the currently associated data tree.</p>

<pre>    $ldap-&gt;add('uid=test, dc=example, dc=com', attrs =&gt; [
        cn =&gt; 'Test'
    ]);
</pre>
<p>See &quot;add&quot; in Net::LDAP for more parameter usage.</p> <h3>modify</h3>
<p>Modifies an entry in the currently associated data tree.</p>

<pre>    $ldap-&gt;modify('uid=test, dc=example, dc=com', add =&gt; [
        cn =&gt; 'Test2'
    ]);
</pre>
<p>See &quot;modify&quot; in Net::LDAP for more parameter usage.</p> <h3>delete</h3>
<p>Deletes an entry from the currently associated data tree.</p>

<pre>    $ldap-&gt;delete('uid=test, dc=example, dc=com');
</pre>
<p>See &quot;delete&quot; in Net::LDAP for more parameter usage.</p> <h3>moddn</h3>
<p>Modifies DN of an entry in the currently associated data tree.</p>

<pre>    $ldap-&gt;moddn('uid=test, dc=example, dc=com',
        newrdn =&gt; 'uid=test2'
    );
</pre>
<p>See &quot;moddn&quot; in Net::LDAP for more parameter usage.</p> <h3>bind</h3>
<p>Returns an expected result message if the bind result has previously been setup by the &quot;mock_bind()&quot; method. Otherwise, a success message is returned.</p> <h3>unbind</h3>
<p>Returns a success message.</p> <h3>abandon</h3>
<p>Returns a success message.</p>
