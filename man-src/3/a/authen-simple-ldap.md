---
title: "Authen::Simple::LDAP(3)"
name: "authen-simple-ldap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple-ldap/"
description: "Authen::Simple::LDAP – Simple LDAP authentication"
---

<p>Authen::Simple::LDAP – Simple LDAP authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::Simple::LDAP;
    
    my $ldap = Authen::Simple::LDAP-&gt;new( 
        host    =&gt; 'ldap.company.com',
        basedn  =&gt; 'ou=People,dc=company,dc=net'
    );
    
    if ( $ldap-&gt;authenticate( $username, $password ) ) {
        # successfull authentication
    }
    
    # or as a mod_perl Authen handler
    
    PerlModule Authen::Simple::Apache
    PerlModule Authen::Simple::LDAP
    PerlSetVar AuthenSimpleLDAP_host   "ldap.company.com"
    PerlSetVar AuthenSimpleLDAP_basedn "ou=People,dc=company,dc=net"
    &lt;Location /protected&gt;
      PerlAuthenHandler Authen::Simple::LDAP
      AuthType          Basic
      AuthName          "Protected Area"
      Require           valid-user
    &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Authenticate against a LDAP service.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>new <p>This method takes a hash of parameters. The following options are valid:</p> </dd>
</dl> <ul> <li>host <p>Connection host, can be a hostname, IP number or a URI. Defaults to &quot;localhost&quot;.</p>  <pre>    host =&gt; ldap.company.com
    host =&gt; 10.0.0.1
    host =&gt; ldap://ldap.company.com:389
    host =&gt; ldaps://ldap.company.com
    </pre> </li> <li>port <p>Connection port, default to 389. May be overridden by host if host is a URI.</p>  <pre>    port =&gt; 389
    </pre> </li> <li>timeout <p>Connection timeout, defaults to 60.</p>  <pre>    timeout =&gt; 60
    </pre> </li> <li>version <p>The LDAP version to use, defaults to 3.</p>  <pre>    version =&gt; 3
    </pre> </li> <li>binddn <p>The distinguished name to bind to the server with, defaults to bind anonymously.</p>  <pre>    binddn =&gt; 'uid=proxy,cn=users,dc=company,dc=com'
    </pre> </li> <li>bindpw <p>The credentials to bind with.</p>  <pre>    bindpw =&gt; 'secret'
    </pre> </li> <li>basedn <p>The distinguished name of the search base.</p>  <pre>    basedn =&gt; 'cn=users,dc=company,dc=com'
    </pre> </li> <li>filter <p>LDAP filter to use in search, defaults to &quot;(uid=%s)&quot;.</p>  <pre>    filter =&gt; '(uid=%s)'
    </pre> </li> <li>scope <p>The search scope, can be &quot;base&quot;, &quot;one&quot; or &quot;sub&quot;, defaults to &quot;sub&quot;.</p>  <pre>    filter =&gt; 'sub'
    </pre> </li> <li>log <p>Any object that supports &quot;debug&quot;, &quot;info&quot;, &quot;error&quot; and &quot;warn&quot;.</p>  <pre>    log =&gt; Log::Log4perl-&gt;get_logger('Authen::Simple::LDAP')
    </pre> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>authenticate( $username, $password ) <p>Returns true on success and false on failure.</p> </dd>
</dl> <h2>EXAMPLE USAGE</h2> <h3>Apple Open Directory</h3>
<pre>    my $ldap = Authen::Simple::LDAP-&gt;new(
        host    =&gt; 'od.company.com',
        basedn  =&gt; 'cn=users,dc=company,dc=com',
        filter  =&gt; '(&amp;(objectClass=inetOrgPerson)(objectClass=posixAccount)(uid=%s))'
    );
</pre> <h3>Microsoft Active Directory</h3>
<pre>    my $ldap = Authen::Simple::LDAP-&gt;new(
        host    =&gt; 'ad.company.com',
        binddn  =&gt; 'proxyuser@company.com',
        bindpw  =&gt; 'secret',
        basedn  =&gt; 'cn=users,dc=company,dc=com',
        filter  =&gt; '(&amp;(objectClass=organizationalPerson)(objectClass=user)(sAMAccountName=%s))'
    );
</pre>
<p>Active Directory by default does not allow anonymous binds. It's recommended that a proxy user is used that has sufficient rights to search the desired tree and attributes.</p> <h2>SEE ALSO</h2>
<p>Authen::Simple::ActiveDirectory.</p>
<p>Authen::Simple.</p>
<p>Net::LDAP.</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
