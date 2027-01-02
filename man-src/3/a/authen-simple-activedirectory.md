---
title: "Authen::Simple::ActiveDirectory(3)"
name: "authen-simple-activedirectory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple-activedirectory/"
description: "Authen::Simple::ActiveDirectory – Simple ActiveDirectory authentication"
---

<p>Authen::Simple::ActiveDirectory – Simple ActiveDirectory authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::Simple::ActiveDirectory;
    
    my $ad = Authen::Simple::ActiveDirectory-&gt;new( 
        host      =&gt; 'ad.company.com',
        principal =&gt; 'company.com'
    );
    
    if ( $ad-&gt;authenticate( $username, $password ) ) {
        # successfull authentication
    }
    
    # or as a mod_perl Authen handler
    
    PerlModule Authen::Simple::Apache
    PerlModule Authen::Simple::ActiveDirectory
    PerlSetVar AuthenSimpleActiveDirectory_host      "ad.company.com"
    PerlSetVar AuthenSimpleActiveDirectory_principal "company.com"
    &lt;Location /protected&gt;
      PerlAuthenHandler Authen::Simple::ActiveDirectory
      AuthType          Basic
      AuthName          "Protected Area"
      Require           valid-user
    &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Authenticate against Active Directory.</p>
<p>This implementation differs from Authen::Simple::LDAP in way that it will try to bind directly as the users principial.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>new <p>This method takes a hash of parameters. The following options are valid:</p> </dd>
</dl> <ul> <li>host <p>Connection host, can be a hostname, IP number or a URI. Defaults to &quot;localhost&quot;.</p>  <pre>    host =&gt; ldap.company.com
    host =&gt; 10.0.0.1
    host =&gt; ldap://ldap.company.com:389
    host =&gt; ldaps://ldap.company.com
    </pre> </li> <li>port <p>Connection port, default to 389. May be overridden by host if host is a URI.</p>  <pre>    port =&gt; 389
    </pre> </li> <li>timeout <p>Connection timeout, defaults to 60.</p>  <pre>    timeout =&gt; 60
    </pre> </li> <li>principal <p>The suffix in users principal, usally the domain or forrest. Required.</p>  <pre>    principal =&gt; 'company.com'
    </pre> </li> <li>log <p>Any object that supports &quot;debug&quot;, &quot;info&quot;, &quot;error&quot; and &quot;warn&quot;.</p>  <pre>    log =&gt; Log::Log4perl-&gt;get_logger('Authen::Simple::ActiveDirectory')
    </pre> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>authenticate( $username, $password ) <p>Returns true on success and false on failure.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Simple::LDAP.</p>
<p>Authen::Simple.</p>
<p>Net::LDAP.</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
