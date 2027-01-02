---
title: "Authen::Simple::Passwd(3)"
name: "authen-simple-passwd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple-passwd/"
description: "Authen::Simple::Passwd – Simple Passwd authentication"
---

<p>Authen::Simple::Passwd – Simple Passwd authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::Simple::Passwd;
    
    my $passwd = Authen::Simple::Passwd-&gt;new( 
        path =&gt; '/etc/passwd'
    );
    
    if ( $passwd-&gt;authenticate( $username, $password ) ) {
        # successfull authentication
    }
    
    # or as a mod_perl Authen handler
    
    PerlModule Authen::Simple::Apache
    PerlModule Authen::Simple::Passwd
    PerlSetVar AuthenSimplePasswd_path "/etc/passwd"
    &lt;Location /protected&gt;
      PerlAuthenHandler Authen::Simple::Passwd
      AuthType          Basic
      AuthName          "Protected Area"
      Require           valid-user
    &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Authenticate against a passwd file.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>new <p>This method takes a hash of parameters. The following options are valid:</p> </dd>
</dl> <ul> <li>path <p>Path to passwd file to authenticate against. Any standard passwd file that has records separated with newline and fields separated by &quot;:&quot; is supported. First field is expected to be username and second field, plain or encrypted password. Required.</p>  <pre>    path =&gt; '/etc/passwd'
    path =&gt; '/var/www/.htpasswd'
    </pre> </li> <li>flock <p>A boolean to enable or disable the usage of &quot;flock()&quot;. Defaults to &quot;d_flock&quot; in Config.</p>  <pre>    flock =&gt; 0
    </pre> </li> <li>log <p>Any object that supports &quot;debug&quot;, &quot;info&quot;, &quot;error&quot; and &quot;warn&quot;.</p>  <pre>    log =&gt; Log::Log4perl-&gt;get_logger('Authen::Simple::Passwd')
    </pre> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>authenticate( $username, $password ) <p>Returns true on success and false on failure. Authentication attempts with a username that begins with a hyphen &quot;-&quot; will always return false.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Simple.</p>
<p>Authen::Simple::Password.</p>
<p><b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5).</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;ch@ngmedia.com&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
