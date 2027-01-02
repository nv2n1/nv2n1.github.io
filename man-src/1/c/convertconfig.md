---
title: "convertConfig(1)"
name: "convertconfig"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertconfig/"
description: "convertConfig – A tool to migrate Lemonldap::NG configuration database to a new backend."
---

<p>convertConfig – A tool to migrate Lemonldap::NG configuration database to a new backend.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>convertConfig</b> [<b>--help</b>] [<b>--current</b> <i>/old/lemonldap-ng.ini</i>] [<b>--new</b> <i>/new/lemonldap-ng.ini</i>] [<b>--latest</b>] [<b>--overwrite</b>] [<b>--force</b>]</dt> 
 
<dt>Convert from default <b>File</b> backend to the currently configured backend</dt> 
<dd><b>convertConfig</b></dd> 
<dt>Convert only the latest config (configuration history is lost)</dt> 
<dd><b>convertConfig</b> <b>--latest</b></dd> 
<dt>Specify different INI config files containing old or new backends</dt> 
<dd><b>convertConfig</b> <b>--current</b> <i>config</i> <b>--new</b> <i>config</i></dd> 
<dt>Continue even if an error occurs</dt> 
<dd><b>convertConfig</b> <b>--force</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>convertConfig is a command line tool to convert all configurations stored in database and initialize a new Lemonldap::NG configuration based on current configuration.</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Clement Oudot, &lt;clem.oudot@gmail.com&gt;</dt> 
 
<dt>Xavier Guimard, &lt;x.guimard@free.fr&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright (C) 2008-2016 by Xavier Guimard, &lt;x.guimard@free.fr&gt;</dt> 
 
<dt>Copyright (C) 2008-2016 by Clément Oudot, &lt;clem.oudot@gmail.com&gt;</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
