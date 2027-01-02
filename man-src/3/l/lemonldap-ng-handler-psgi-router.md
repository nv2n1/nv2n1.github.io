---
title: "Lemonldap::NG::Handler::PSGI::Router(3)"
name: "lemonldap-ng-handler-psgi-router"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-handler-psgi-router/"
description: "Lemonldap::NG::Handler::PSGI::Router – Base library for protected REST APIs of Lemonldap::NG."
---

<p>Lemonldap::NG::Handler::PSGI::Router – Base library for protected REST APIs of Lemonldap::NG.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::PSGI;
  
  use base Lemonldap::NG::Handler::PSGI::Router;
  
  sub init {
    my ($self,$args) = @_;
    $self-&gt;protection('manager');
    # See Lemonldap::NG::Common::PSGI::Router for more
    
    # Declare REST routes (could be HTML templates or methods)
    $self-&gt;addRoute ( 'index.html', undef, ['GET'] )
         -&gt;addRoute ( books =&gt; { ':book' =&gt; 'booksMethod' }, ['GET', 'POST'] );
  
    # Default route (ie: PATH_INFO == '/')
    $self-&gt;defaultRoute('index.html');
  
    # Return a boolean. If false, then error message has to be stored in
    # $self-&gt;error
    return 1;
  }
  
  sub booksMethod {
    my ( $self, $req, @otherPathInfo ) = @_;
    # Will be called only if authorized
    my $userId = $self-&gt;userId;
    my $book = $req-&gt;params('book');
    my $method = $req-&gt;method;
    ...
    $self-&gt;sendJSONresponse(...);
  }</code></pre><p>This package could then be called as a CGI, using FastCGI,...</p><pre><code>  #!/usr/bin/env perl
  
  use My::PSGI;
  use Plack::Handler::FCGI; # or Plack::Handler::CGI
  Plack::Handler::FCGI-&gt;new-&gt;run( My::PSGI-&gt;run() );</code></pre><h2>DESCRIPTION</h2>
<p>This package provides base class for Lemonldap::NG protected REST API.</p> <h2>METHODS</h2>
<p>See Lemonldap::NG::Common::PSGI for logging methods, content sending,...</p> <h3>Accessors</h3>
<p>See Lemonldap::NG::Common::PSGI::Router for inherited accessors.</p>
<p><i>protection</i></p>
<p>Level of protection. It can be one of:</p>
<dl> 
<dt>'none': no protection</dt> 
 
<dt>'authenticate': all authenticated users are granted</dt> 
 
<dt>'manager': access is granted following Lemonldap::NG rules</dt> 

</dl> <h3>Running methods</h3>
<p><i>user</i></p>
<p>Returns user session data. If empty (no protection), returns:</p>

<pre>  { _whatToTrace =&gt; 'anonymous' }
</pre>
<p>But if page is protected by server (Auth-Basic,...), it will return:</p>

<pre>  { _whatToTrace =&gt; $REMOTE_USER }
</pre>
<p><i>UserId</i></p>
<p>Returns <b>user()</b>-&gt;{'_whatToTrace'}.</p>
<p><i>group</i></p>
<p>Returns a list of groups to which user belongs.</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;, Lemonldap::NG::Portal, Lemonldap::NG::Handler, Plack, PSGI, Lemonldap::NG::Common::PSGI::Router, Lemonldap::NG::Common::PSGI::Request, HTML::Template,</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
