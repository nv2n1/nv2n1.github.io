---
title: "Lemonldap::NG::Common::Apache::Session::Serialize::JSON(3)"
name: "lemonldap-ng-common-apache-session-serialize-json"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-apache-session-serialize-json/"
description: "Lemonldap::NG::Common::Apache::Session::Serialize::JSON – Use JSON to zip up data"
---

<p>Lemonldap::NG::Common::Apache::Session::Serialize::JSON – Use JSON to zip up data</p> <h2>SYNOPSIS</h2>
<pre><code> use Lemonldap::NG::Common::Apache::Session::Serialize::JSON;
 $zipped = Lemonldap::NG::Common::Apache::Session::Serialize::JSON::serialize($ref);
 $ref = Lemonldap::NG::Common::Apache::Session::Serialize::JSON::unserialize($zipped);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the serialization interface of Apache::Session. It serializes the data in the session object by use of JSON &quot;to_json&quot; and &quot;from_json&quot;. The serialized data is UTF-8 text.</p> <h2>SEE ALSO</h2>
<p>JSON, Apache::Session</p> <h2>AUTHORS</h2>
<dl> 
<dt>Clement Oudot, &lt;clem.oudot@gmail.com&gt;</dt> 
 
<dt>François-Xavier Deltombe, &lt;fxdeltombe@gmail.com.&gt;</dt> 
 
<dt>Xavier Guimard, &lt;x.guimard@free.fr&gt;</dt> 
 
<dt>Thomas Chemineau, &lt;thomas.chemineau@gmail.com&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright (C) 2015-2016 by Clément Oudot, &lt;clem.oudot@gmail.com&gt;</dt> 
 
<dt>Copyright (C) 2015-2016 by Xavier Guimard, &lt;x.guimard@free.fr&gt;</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
