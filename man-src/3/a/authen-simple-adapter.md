---
title: "Authen::Simple::Adapter(3)"
name: "authen-simple-adapter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple-adapter/"
description: "Authen::Simple::Adapter – Adapter class for implementations"
---

<p>Authen::Simple::Adapter – Adapter class for implementations</p> <h2>SYNOPSIS</h2>
<pre><code>    package Authenticate::Simple::Larry;
    
    use strict;
    use base 'Authen::Simple::Adapter';
    
    __PACKAGE__-&gt;options({
        secret =&gt; {
            type     =&gt; Params::Validate::SCALAR,
            default  =&gt; 'wall',
            optional =&gt; 1
        }
    });
    
    sub check {
        my ( $self, $username, $password ) = @_;
        
        if ( $username eq 'larry' &amp;&amp; $password eq $self-&gt;secret ) {
            
            $self-&gt;log-&gt;debug( qq/Successfully authenticated user '$username'./ )
              if $self-&gt;log;
            
            return 1;
        }
        
        $self-&gt;log-&gt;debug( qq/Failed to authenticate user '$username'. Reason: 'Invalid credentials'/ )
          if $self-&gt;log;
        
        return 0;
    }
    
    1;</code></pre><h2>DESCRIPTION</h2>
<p>Adapter class for implementations.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>new ( %parameters ) <p>If overloaded, this method should take a hash of parameters. The following options should be valid:</p> </dd>
</dl> <ul> <li>cache ( $ ) <p>Any object that supports &quot;get&quot;, &quot;set&quot;. Only successful authentications are cached.</p>  <pre>    cache =&gt; Cache::FastMmap-&gt;new
    </pre> </li> <li>callback ( \&amp; ) <p>A subref that gets called with two scalar references, username and password.</p>  <pre>    callback = sub {
        my ( $username, $password ) = @_;
        
        if ( length($$password) &lt; 6 ) {
            return 0; # abort, invalid credintials
        }
        
        if ( $$password eq 'secret' ) {
            return 1; # abort, successful authentication
        }
        
        return; # proceed;
    }
    </pre> </li> <li>log ( $ ) <p>Any object that supports &quot;debug&quot;, &quot;info&quot;, &quot;error&quot; and &quot;warn&quot;.</p>  <pre>    log =&gt; Log::Log4perl-&gt;get_logger('Authen::Simple')
    log =&gt; $r-&gt;log
    log =&gt; $r-&gt;server-&gt;log
    </pre> </li>
</ul> 
<ul> <li>init ( \%parameters ) <p>This method is called after construction. It should assign parameters and return the instance.</p>  <pre>    sub init {
        my ( $self, $parameters ) = @_;
        
        # mock with parameters
        
        return $self-&gt;SUPER::init($parameters);
    }
    </pre> </li> <li>authenticate ( $username, $password ) <p>End user method. Applies callback, checks cache and calls &quot;check&quot; unless aborted by callback or a cache hit.</p> </li> <li>check ( $username, $password ) <p>Must be implemented in sublcass, should return true on success and false on failure.</p> </li> <li>check_password( $password, $encrypted )</li> <li>options ( \%options ) <p>Must be set in subclass, should be a valid Params::Validate specification. Accessors for options will be created unless defined in sublcass.</p>  <pre>    __PACKAGE__-&gt;options({
        host =&gt; {
            type     =&gt; Params::Validate::SCALAR,
            optional =&gt; 0
        },
        port =&gt; {
            type     =&gt; Params::Validate::SCALAR,
            default  =&gt; 80,
            optional =&gt; 1
        }
    });
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p>Authen::Simple</p>
<p>Authen::Simple::Password</p>
<p>Params::Validate</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
