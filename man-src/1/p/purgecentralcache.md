---
title: "purgeCentralCache(1)"
name: "purgecentralcache"
section: "1"
letter: "p"
url: "/docs/linux/man/1-purgecentralcache/"
description: "purgeCentralCache – Remove expired LemonLDAP::NG sessions from central storage"
---

<p>purgeCentralCache – Remove expired LemonLDAP::NG sessions from central storage</p> <h2>SYNOPSIS</h2>
<pre><code>  purgeCentralCache [options]</code></pre><h2>DESCRIPTION</h2>
<p>This script must be run periodically on at least one LemonLDAP::NG hosts. It will search for expired SSO sessions, as well as secondary (SAML, CAS, OIDC) and utility (Captcha, Token) sessions, and remove them from the session backend.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print a brief help message and exit.</dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd>Print additional diagnostics to STDERR</dd> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Remove sessions if an error happened during their processing</dd> 
<dt><b>--json</b>, <b>-j</b></dt> 
<dd>Log execution stats as JSON instead of human-readable text</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Xavier Guimard, &lt;yadd@debian.org&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright (C) 2024 by Xavier Guimard, &lt;yadd@debian.org&gt;</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
