---
title: "dpt-github-oauth(1)"
name: "dpt-github-oauth"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-github-oauth/"
description: "dpt-github-oauth – Generate GitHub OAuth2 token"
---

<p><br/>
OAuth oauth</p><h2>NAME</h2>
<p>dpt-github-oauth - Generate GitHub OAuth2 token</p> <h2>SYNOPSIS</h2>
<pre><code> dpt github-oauth [note-text]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt github-oauth</b> can be used for obtaining an OAuth2 token for authenticating to GitHub services without the need to enter your password on every request. The reason for this script is to allow you to populate the &quot;DPT_GITHUB_OAUTH&quot; setting in <i>dpt.conf</i> or <i>~/.config/dpt.conf</i> easily.</p>
<p>You cannot obtain an OAuth2 token with this script if you have two-factor authentication (2FA) enabled on GitHub.</p>
<p>An alternative method for obtaining the token is to use the GitHub web interface, Applications-&gt;Personal Access Tokens.</p>
<p>The token obtained with this program is authorized only for reporting issues.</p>
<p>The only supported argument, <i>note-text</i>, is a short note associated with the token. It is used for easy distinguishing different tokens and their purpose. If not specified, the string &quot;pkg-perl-tools on host $HOSTNAME&quot; is used, where $HOSTNAME is obtained via Sys::Hostname.</p>
<p>The GitHub user name and password are prompted for and can't be supplied as command-line options.</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright 2014 Damyan Ivanov.</dt> 
 
<dt>Copyright 2016 Alex Muntada.</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
