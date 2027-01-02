---
title: "purgePersistentSessions(1)"
name: "purgepersistentsessions"
section: "1"
letter: "p"
url: "/docs/linux/man/1-purgepersistentsessions/"
description: "purgePersistentSessions – Remove persistent sessions that match a certain filter"
---

<p>purgePersistentSessions – Remove persistent sessions that match a certain filter</p> <h2>SYNOPSIS</h2>
<pre><code>  purgePersistentSessions [options] [filters]</code></pre><h2>DESCRIPTION</h2>
<p>LemonLDAP::NG stores user information in an object called a persistent session. While it is not required to purge them, on larger installations with high user turnover, persistent sessions may end up accumulating and purging them might make sense. This script lets you automatically remove persistent sessions that match one or several filters.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print a brief help message and exit.</dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd>Print additional diagnostics to STDERR</dd> 
<dt><b>--json</b>, <b>-j</b></dt> 
<dd>Log execution stats as JSON instead of human-readable text</dd> 
<dt><b>--audit</b>, <b>-j</b></dt> 
<dd>Emit an audit log for each removed persistent session</dd>
</dl> <h3>FILTERS</h3>
<p>Filters are ways to select which persistent sessions you want to remove. You need to specify at least one filter. If you don't, nothing will be removed.</p>
<p>Multiple filters may be specified, when this is the case, ALL filters must match in order for a persistent session to be deleted.</p>
<dl> 
<dt><b>--creation=</b><b><i>SECONDS</i></b></dt> 
<dd>The persistent session will be deleted if it was created more than SECONDS ago</dd> 
<dt><b>--last-update=</b><b><i>SECONDS</i></b></dt> 
<dd>The persistent session will be deleted if it was last updated more than SECONDS ago</dd> 
<dt><b>--recent-login=</b><b><i>SECONDS</i></b></dt> 
<dd>The persistent session will be deleted if the login history's most recent successful login happened more than SECONDS ago. <p>If there are no successful logins at all, the persistent session will also be deleted.</p> </dd> 
<dt><b>--no-login-success</b></dt> 
<dd>The persistent session will be deleted if its login history does not contain any successful logins. <p>This is useful to remove persistent sessions created when a user inputs an non-existing username in the login form.</p> </dd> 
<dt><b>--no-registered-2fa</b></dt> 
<dd>The persistent session will be deleted if the user has not registered a second factor device.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Maxime Besson, &lt;maxime.besson@worteks.com&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright (C) 2024 by Xavier Guimard, &lt;yadd@debian.org&gt;</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
