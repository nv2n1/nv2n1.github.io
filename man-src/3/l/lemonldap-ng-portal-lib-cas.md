---
title: "Lemonldap::NG::Portal::Lib::CAS(3)"
name: "lemonldap-ng-portal-lib-cas"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-lib-cas/"
description: "Lemonldap::NG::Portal::Lib::CAS – Common CAS functions"
---

<p>Lemonldap::NG::Portal::Lib::CAS – Common CAS functions</p> <h2>SYNOPSIS</h2>
<pre><code>use Lemonldap::NG::Portal::Lib::CAS;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains common methods for CAS</p> <h2>METHODS</h2> <h3>getCasSession</h3>
<p>Try to recover the CAS session corresponding to id and return session data If id is set to undef, return a new session</p> <h3>returnCasValidateError</h3>
<p>Return an error for CAS VALIDATE request</p> <h3>returnCasValidateSuccess</h3>
<p>Return success for CAS VALIDATE request</p> <h3>deleteCasSecondarySessions</h3>
<p>Find and delete CAS sessions bounded to a primary session</p> <h3>returnCasServiceValidateError</h3>
<p>Return an error for CAS SERVICE VALIDATE request</p> <h3>returnCasServiceValidateSuccess</h3>
<p>Return success for CAS SERVICE VALIDATE request</p> <h3>returnCasProxyError</h3>
<p>Return an error for CAS PROXY request</p> <h3>returnCasProxySuccess</h3>
<p>Return success for CAS PROXY request</p> <h3>deleteCasSession</h3>
<p>Delete an opened CAS session</p> <h3>callPgtUrl</h3>
<p>Call proxy granting URL on CAS client</p> <h2>SEE ALSO</h2>
<p>Lemonldap::NG::Portal::IssuerDBCAS</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
