---
title: "Lemonldap::NG::Common::Apache::Session::REST(3)"
name: "lemonldap-ng-common-apache-session-rest"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-apache-session-rest/"
description: "Lemonldap::NG::Common::Apache::Session::REST – Perl extension written to access to Lemonldap::NG Web-SSO sessions via REST."
---

<p>Lemonldap::NG::Common::Apache::Session::REST – Perl extension written to access to Lemonldap::NG Web-SSO sessions via REST.</p> <h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Common::Conf provides a simple interface to access to Lemonldap::NG Web-SSO configuration. It is used by Lemonldap::NG::Handler, Lemonldap::NG::Portal and Lemonldap::NG::Manager.</p>
<p>Lemonldap::NG::Common::Apache::Session::REST used with Lemonldap::NG::Portal provides the ability to access to Lemonldap::NG sessions via REST: the portal act as a proxy to access to the real Apache::Session module (see HTML documentation for more)</p> <h2>PARAMETERS</h2>
<dl> 
<dt>baseUrl (required): remote LLNG portal</dt> 
 
<dt>realm, user and password (optional): AuthBasic parameters if needed</dt> 
 
<dt>lwpOpts: LWP::UserAgent options (hash ref)</dt> 
 
<dt>lwpSlsOpts: LWP::UserAgent SSL options (will be given to LWP::UserAgent constructor in parameter &quot;ssl_opts&quot;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;, Lemonldap::NG::Portal, Apache::Session, LWP::UserAgent</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
