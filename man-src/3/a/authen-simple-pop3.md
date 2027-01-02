---
title: "Authen::Simple::POP3(3)"
name: "authen-simple-pop3"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple-pop3/"
description: "Authen::Simple::POP3 – Simple POP3 authentication"
---

<p>Authen::Simple::POP3 – Simple POP3 authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::Simple::POP3;
    
    my $pop3 = Authen::Simple::POP3-&gt;new( 
        host =&gt; 'pop3.company.com'
    );
    
    if ( $pop3-&gt;authenticate( $username, $password ) ) {
        # successfull authentication
    }
    
    # or as a mod_perl Authen handler
    
    PerlModule Authen::Simple::Apache
    PerlModule Authen::Simple::POP3
    PerlSetVar AuthenSimplePOP3_host "pop3.company.com"
    &lt;Location /protected&gt;
      PerlAuthenHandler Authen::Simple::POP3
      AuthType          Basic
      AuthName          "Protected Area"
      Require           valid-user
    &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Authenticate against a POP3 service.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>new <p>This method takes a hash of parameters. The following options are valid:</p> </dd>
</dl> <ul> <li>host <p>Connection host, can be a hostname or IP number. Defaults to &quot;localhost&quot;.</p>  <pre>    host =&gt; 'ftp.company.com'
    host =&gt; '10.0.0.1'
    </pre> </li> <li>port <p>Connection port, defaults to 110.</p>  <pre>    port =&gt; 110
    </pre> </li> <li>timeout <p>Connection timeout, defaults to 60.</p>  <pre>    timeout =&gt; 60
    </pre> </li> <li>method <p>Authentication method, defaults to &quot;plain&quot;. Valid options are &quot;apop&quot;, &quot;plain&quot;, &quot;sasl&quot;.</p>  <pre>    method =&gt; 'plain'
    </pre> </li> <li>log <p>Any object that supports &quot;debug&quot;, &quot;info&quot;, &quot;error&quot; and &quot;warn&quot;.</p>  <pre>    log =&gt; Log::Log4perl-&gt;get_logger('Authen::Simple::POP3')
    </pre> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>authenticate( $username, $password ) <p>Returns true on success and false on failure.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Simple.</p>
<p>Net::POP3.</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;ch@ngmedia.com&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
