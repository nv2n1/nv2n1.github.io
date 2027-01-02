---
title: "Authen::Simple::FTP(3)"
name: "authen-simple-ftp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple-ftp/"
description: "Authen::Simple::FTP – Simple FTP authentication"
---

<p>Authen::Simple::FTP – Simple FTP authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::Simple::FTP;
    
    my $ftp = Authen::Simple::FTP-&gt;new( 
        host =&gt; 'ftp.company.com'
    );
    
    if ( $ftp-&gt;authenticate( $username, $password ) ) {
        # successfull authentication
    }
    
    # or as a mod_perl Authen handler
    
    PerlModule Authen::Simple::Apache
    PerlModule Authen::Simple::FTP
    PerlSetVar AuthenSimpleFTP_host "ftp.company.com"
    &lt;Location /protected&gt;
      PerlAuthenHandler Authen::Simple::FTP
      AuthType          Basic
      AuthName          "Protected Area"
      Require           valid-user
    &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Authenticate against a FTP service.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>new <p>This method takes a hash of parameters. The following options are valid:</p> </dd>
</dl> <ul> <li>host <p>Connection host, can be a hostname or IP number. Defaults to &quot;localhost&quot;.</p>  <pre>    host =&gt; 'ftp.company.com'
    host =&gt; '10.0.0.1'
    </pre> </li> <li>port <p>Connection port, default to 21.</p>  <pre>    port =&gt; 21
    </pre> </li> <li>timeout <p>Connection timeout, defaults to 60.</p>  <pre>    timeout =&gt; 60
    </pre> </li> <li>log <p>Any object that supports &quot;debug&quot;, &quot;info&quot;, &quot;error&quot; and &quot;warn&quot;.</p>  <pre>    log =&gt; Log::Log4perl-&gt;get_logger('Authen::Simple::FTP')
    </pre> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>authenticate( $username, $password ) <p>Returns true on success and false on failure.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Simple.</p>
<p>Net::FTP.</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;ch@ngmedia.com&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
