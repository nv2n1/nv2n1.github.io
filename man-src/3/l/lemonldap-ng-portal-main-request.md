---
title: "Lemonldap::NG::Portal::Main::Request(3)"
name: "lemonldap-ng-portal-main-request"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-main-request/"
description: "Lemonldap::NG::Portal::Main::Request – HTTP request object used in LLNG portal methods."
---

<p>Lemonldap::NG::Portal::Main::Request – HTTP request object used in LLNG portal methods.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Somewhere in a plugin...
  sub run {
      my ( $self, $req ) = @_;
      # $req is a Lemonldap::NG::Portal::Main::Request object
      ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Portal::Main::Request extends Lemonldap::NG::Common::PSGI::Request to add all parameters needed to manage portal jobs.</p> <h2>METHODS</h2> <h3>Accessors</h3>
<p><b><i>steps()</i></b><i></i></p>
<p>Stack of methods to call for this requests. It can be modified to change authentication process</p>
<p><b><i>data()</i></b><i></i></p>
<p>Free hash ref where plugins can store their data (during one request). Using it is a LLNG best practice</p>
<p><i>pdata</i></p>
<p>Free hash ref where plugins can store some persistent data: data are kept during auth process and cleaned after successful authentication, except if &quot;$req-&gt;pdata-&gt;{keepPdata}&quot; is set to an array of values. In this case, module that has set these values must remove them after its job ends.</p>
<p><i>User information</i></p>
<p><b>id()</b></p>
<p>Session id (main cookie value).</p>
<p><b>sessionInfo()</b></p>
<p>Hash ref that will be stored in session DB.</p>
<p><b>user()</b></p>
<p>Username given by authentication module, used by userDB module.</p>
<p><b><i>mustRedirect()</i></b><i></i></p>
<p>Boolean to indicate that response must be a redirection (used for example when request is a POST).</p>
<p><i>urlNotBase64</i></p>
<p>Boolean to indicate that url isn't Base64 encoded.</p> <h3>Other methods</h3>
<p><b><i>info()</i></b><i></i></p>
<p>Store info to display in response.</p>
<p><b><i>menuError()</i></b><i></i></p>
<p><b><i>notification()</i></b><i></i></p>
<p>see notification plugin.</p>
<p><b><i>errorType()</i></b><i></i></p>
<p>Returns positive/warning/negative depending on value stored in error property.</p> <h3>Cookie methods</h3>
<dl> 
<dt>addCookie(string $cookie): add cookie in $req response headers. String is a complete cookie string, ex: &quot;lemonldap=xxx&quot;</dt> 
 
<dt>delCookie(string $cookieName): remove cookie from $req response headers. It doesn't remove navigator cookie but remove a &quot;Set-Cookie&quot; header if value match &quot;ltcookieNamegt=...&quot;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;, Lemonldap::NG::Common::PSGI::Request</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
