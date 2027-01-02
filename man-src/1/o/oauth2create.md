---
title: "oauth2create(1)"
name: "oauth2create"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oauth2create/"
description: "oauth2create – program to obtain and store the oauth2 credential"
---

<p>oauth2create – program to obtain and store the oauth2 credential</p> <h2>SYNOPSIS</h2>
<p>oauth2create {app} {user}</p><p>oauth2create [{-h | --help}]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>oauth2create</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>oauth2create</b> is a program to obtain the OAuth2 credential. It will output a link for users to click. The link will authorize the permission to obtain an oauth2 credential. And then the credential will be stored.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><i>app</i></dt> 
<dd>The name of the app.</dd> 
<dt><i>user</i></dt> 
<dd>The name of the user.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>${HOME}/.config/oauth2token/{<i>app</i>}/config.json</dt> 
<dd>The secret and token of the app. This information is needed to talk to the API provider.</dd> 
<dt>${HOME}/.config/oauth2token/{<i>app</i>}/scopes.json</dt> 
<dd>The scope of the API.</dd>
</dl> <h2>BUGS</h2>
<p>The upstream BTS can be found at https://github.com/VannTen/oauth2token/issues</p> <h2>SEE ALSO</h2>
<p><b>oauth2get</b>(1)</p> <h2>AUTHOR</h2>
<p><a href="mailto:paulliu@debian.org">paulliu@debian.org</a>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Ying-Chun Liu (PaulLiu) <a href="mailto:paulliu@debian.org">paulliu@debian.org</a></p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
