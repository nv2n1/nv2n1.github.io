---
title: "Lemonldap::NG::Common::Util(3)"
name: "lemonldap-ng-common-util"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-util/"
description: "Lemonldap::NG::Common::Util – Utility class for LemonLDAP::NG"
---

<p>Lemonldap::NG::Common::Util – Utility class for LemonLDAP::NG</p> <h2>DESCRIPTION</h2>
<p>This package contains various functions that need to be shared between modules.</p> <h2>METHODS</h2>
<p><i>getPSessionID($uid)</i></p>
<p>This method computes the psession ID from the user login</p>
<p><i>genId2F($device)</i></p>
<p>This method computes the unique ID of each 2F device, for use with the API and CLI</p>
<p><i>display2F($device)</i></p>
<p>This method formats device name for logging purpose</p>
<p><i>isHiddenAttr( </i><i>$conf</i><i>, </i><i>$attr</i><i>, </i><i>@extra_hidden_attributes</i><i> )</i></p>
<p>This method tests if the attribute is hidden. @extra_hidden_attributes is an array of additional attributes to hide.</p>
<p><i>getSameSite($conf)</i></p>
<p>Try to find a sensible value for the SameSite cookie attribute. If the user has overridden it, return the forced value</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
