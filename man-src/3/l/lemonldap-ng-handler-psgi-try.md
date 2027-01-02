---
title: "Lemonldap::NG::Handler::PSGI::Try(3)"
name: "lemonldap-ng-handler-psgi-try"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-handler-psgi-try/"
description: "Lemonldap::NG::Handler::PSGI::Try – Special handler for Lemonldap::NG Portal"
---

<p>Lemonldap::NG::Handler::PSGI::Try – Special handler for Lemonldap::NG Portal</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::PSGI;
  
  use base Lemonldap::NG::Handler::PSGI::Try;
  
  sub init {
    my ($self,$args) = @_;
    
    # Declare REST routes for authenticated users (could be HTML templates or
    # methods)
    $self-&gt;addAuthRoute ( 'index.html', undef, ['GET'] )
         -&gt;addAuthRoute ( books =&gt; { ':book' =&gt; 'booksMethod' }, ['GET', 'POST'] );
  
    # Default route (ie: PATH_INFO == '/')
    $self-&gt;defaultAuthRoute('index.html');
  
    # Same for unauthenticated users
    $self-&gt;addUnauthRoute ( 'login.html', undef, ['GET'] )
         -&gt;addUnauthRoute ( 'login', undef, ['POST'] );
    $self-&gt;defaultUnauthRoute('login.html');
   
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
  }</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Handler::PSGI::Try is a Lemonldap::NG::Handler::PSGI::Router package that provides 2 REST routers: one for authenticated users and one for unauthenticated users.</p> <h2>METHODS</h2>
<p>Same as Lemonldap::NG::Handler::PSGI::Router (inherits from Lemonldap::NG::Common::PSGI::Router) except that:</p>
<dl> 
<dt><b>addRoute()</b> must be replaced by <b>addAuthRoute()</b> or <b>addUnauthRoute()</b></dt> 
 
<dt><b>defaultRoute()</b> must be replaced by <b>defaultAuthRoute()</b> or <b>defaultUnauthRoute()</b></dt> 

</dl>
<p>Note also that user session datas are available in $req parameter (first argument received by REST methods):</p>
<dl> 
<dt>$req-&gt;<b>userData()</b> returns a hash reference containing user session data</dt> 

</dl> <h2>SEE ALSO</h2>
<p>See Lemonldap::NG::Common::PSGI::Router for more.</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
