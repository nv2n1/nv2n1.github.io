---
title: "kgb-protocol(7)"
name: "kgb-protocol"
section: "7"
letter: "k"
url: "/docs/linux/man/7-kgb-protocol/"
description: "KGB_protocol – specification of the client-server communication protocol"
---

<p>KGB_protocol – specification of the client-server communication protocol</p> <h2>DESCRIPTION</h2>
<p>The protocol used by the KGB collaboration service is based on JSON-RPC (&lt;http://json-rpc.org/&gt;).</p>
<p>KGB service helps collaboration by relaying notifications about commits in a version control system to IRC. It consists of client, hooked to the version control system which sends information about changes to the server, and a server, listening for client's notifications and relaying them on configured IRC channels.</p> <h2>AUTHENTICATION</h2>
<p>Message content is authenticated by using two HTTP headers. The <b>X-KGB-Project</b> header must contain the project ID, as defined in server's configuration. The <b>X-KGB-Auth</b> header must contain a SHA1 hash (in hexadecimal notation) calculated over the shared secret, the project ID and the JSON-encoded message.</p>
<p>Upon receiving the HTTP request the server calculates the hash using the supplied project ID, the server copy of the shared secret for that project and the content of the HTTP request. If the hash matches the one provided in the <b>X-KGB-Auth</b> header, the authentication succeeds and the request is processed. Otherwise an error is returned.</p> <h2>METHODS</h2> <h3>commit_v4 <i>arguments</i></h3>
<p>This method takes information about a single commit and relays it to IRC. <i>arguments</i> is a map with the members described below. Any additional members are ignored.</p>
<dl> 
<dt><b>commit_id</b> <i>string</i></dt> 
<dd>A string identifying the commit in the version control system. Git (short) hash, Subversion revision number, this kind of thing.</dd> 
<dt><b>rev_prefix</b> <i>string</i></dt> 
<dd>A string to prepend to the commit ID when displaying on IRC. &quot;r&quot; is particularly useful for Subversion repositories.</dd> 
<dt><b>author</b> <i>string</i></dt> 
<dd>A string representing the commit author.</dd> 
<dt><b>branch</b> <i>string</i></dt> 
<dd>A string representing the commit branch.</dd> 
<dt><b>module</b> <i>string</i></dt> 
<dd>A string representing the commit module or sub-project.</dd> 
<dt><b>commit_log</b> <i>string</i></dt> 
<dd>The commit message.</dd> 
<dt><b>changes</b> <i>list of strings</i></dt> 
<dd>List of changes files/directories in the commit. Each string is a path, optionally prepended with &quot;(A)&quot; for added paths, &quot;(M)&quot; for modified paths and &quot;(D)&quot; for deleted paths. If no prefix is given modification is assumed. An additional plus sign flags property changes (Specific to Subversion term), e.g. &quot;(M+)&quot;.</dd> 
<dt><b>extra</b> <i>map</i></dt> 
<dd>A map with additional parameters. Currently supported members are:</dd>
</dl> <dl> 
<dt><b>web_link</b></dt> 
<dd>A URL with commit details (e.g. gitweb or viewvc).</dd> 
<dt><b>use_irc_notices</b></dt> 
<dd>A flag whether to use IRC notices instead of regular messages.</dd> 
<dt><b>use_color</b></dt> 
<dd>A flag whether to use colors when sending commit notifications. Defaults to 1.</dd>
</dl>  <h3>relay_message <i>message</i></h3>
<p>This method takes only one string argument which is the message to relay to IRC. There are no restrictions or requirements to the message content, which is relayed verbatim to project's IRC channels.</p> <h3>ERRORS</h3>
<p><i>Errors reported on HTTP level</i></p>
<p>Authentication errors use HTTP code 401, while other errors -- bad or missing headers and problems with the JSON data use HTTP code 400.</p>
<p>The error text is in the reason phrase of the HTTP status line (see RFC 2616, section 6.1).</p>
<p><i>Errors reported on JSON-RPC level</i></p>
<p>After successful authentication and decoding of the JSON request, all the errors are reported as mandated by the JSON-RPC specification.</p> <h2>AUTHOR</h2>
<dl> 
<dt>Damyan Ivanov dmn@debian.org</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2012 Damyan Ivanov</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
