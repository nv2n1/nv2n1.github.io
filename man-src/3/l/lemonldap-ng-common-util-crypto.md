---
title: "Lemonldap::NG::Common::Util::Crypto(3)"
name: "lemonldap-ng-common-util-crypto"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-util-crypto/"
description: "Lemonldap::NG::Common::Util::Crypto – Crypto utilities for LemonLDAP::NG"
---

<p>Lemonldap::NG::Common::Util::Crypto – Crypto utilities for LemonLDAP::NG</p> <h2>DESCRIPTION</h2>
<p>This package contains various cryptography-related functions</p> <h2>METHODS</h2>
<p><i>genCertKey($key_len, </i><i>$password</i><i>, </i><i>$cn</i><i>)</i></p>
<p>This method generates a RSA private key and a self-signed certificate, and returns a hashref of</p>
<dl> 
<dt>public: certificate in PEM format, subject is built from given $cn</dt> 
 
<dt>private: private key in PEM format, optionnaly encrypted with supplied password</dt> 
 
<dt>hash: unique identifier for the key</dt> 

</dl>
<p><i>genEcKey($curve_name)</i></p>
<p>This method generates an ECDSA key pair and returns a hashref of</p>
<dl> 
<dt>public: public key in PEM format</dt> 
 
<dt>private: private key in PEM format</dt> 
 
<dt>hash: unique identifier for the key</dt> 

</dl>
<p><i>genRsaKey($key_len, </i><i>$password</i><i>)</i></p>
<p>This method generates a RSA key pair and returns a hashref of</p>
<dl> 
<dt>public: public key in PEM format</dt> 
 
<dt>private: private key in PEM format, optionnaly encrypted with supplied password</dt> 
 
<dt>hash: unique identifier for the key</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
