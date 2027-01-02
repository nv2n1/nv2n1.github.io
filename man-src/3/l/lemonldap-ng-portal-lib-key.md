---
title: "Lemonldap::NG::Portal::Lib::Key(3)"
name: "lemonldap-ng-portal-lib-key"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-lib-key/"
description: "Lemonldap::NG::Portal::Lib::Key – A role for private key management in Portal plugins"
---

<p>Lemonldap::NG::Portal::Lib::Key – A role for private key management in Portal plugins</p> <h2>SYNOPSIS</h2>
<pre><code>use Mouse;
with 'Lemonldap::NG::Portal::Lib::Key';</code></pre><h2>DESCRIPTION</h2>
<p>This role is meant to be composed into portal modules to give them the ability to lookup private/public keys from the General parameters &gt; Keys interface</p>
<p>All asymetric key retrieval should be performed through the functions provided here</p> <h2>METHODS</h2> <h3>get_private_key</h3>
<p>This method returns a private key structure containing the following fields</p>
<dl> 
<dt>private: PEM private key</dt> 
 
<dt>password: optional password for key decryption</dt> 
 
<dt>public: PEM public key or certificate</dt> 
 
<dt>external_id: optional external key identified (kid)</dt> 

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
