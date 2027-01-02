---
title: "Plack::Middleware::Auth::LemonldapNG(3)"
name: "plack-middleware-auth-lemonldapng"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-auth-lemonldapng/"
description: "Plack::Middleware::Auth::LemonldapNG – authentication middleware for Lemonldap-NG"
---

<p>Plack::Middleware::Auth::LemonldapNG – authentication middleware for Lemonldap-NG</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  
  my $app   = sub { ... };
  # Optionally ($proposedResponse is the PSGI response of Lemonldap::NG handler)
  #sub on_reject {
  #    my($self,$env,$proposedResponse) = @_;
  #    ...
  #}
  
  builder
  {
    enable "Auth::LemonldapNG";
    # Or with some LLNG args or a reject sub
    #enable "Auth::LemonldapNG",
    #  llparams =&gt; {
    #    configStorage =&gt; ...
    #  },
    #  on_reject =&gt; \&amp;on_reject;
    $app;
  };
  # Or through OO Interface
  my $builder = Plack::Builder-&gt;new();
  $builder-&gt;add_middleware(
      "Auth::LemonldapNG",
      llparams =&gt; {
        configStorage =&gt; ...
      },
      on_reject =&gt; \&amp;on_reject
  );
  $protected_app = $builder-&gt;wrap($app);</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG is a modular Web-SSO based on Apache::Session modules. It simplifies the build of a protected area with a few changes in the application.</p>
<p>It manages both authentication and authorization and provides headers for accounting. So you can have a full AAA protection for your web space as described below.</p>
<p>Plack::Middleware::Auth::LemonldapNG provides the module to protect a Plack family server.</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org&gt;, Plack, Plack::Middleware</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
