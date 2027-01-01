---
title: "App::KGB::API(3)"
name: "app-kgb-api"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-api/"
description: "App::KGB::API – KGB bot API documentation"
---

<p>App::KGB::API -- KGB bot API documentation</p> <h2>VERSION 4 (JSON)</h2> <h3>General, authentication</h3>
<p>Version 4 uses JSON-RPC as described in &lt;http://http://json-rpc.org/wiki/specification&gt; with one extension. Since all requests are authenticated, two HTTP headers need to be included:</p>
<dl> 
<dt>X-KGB-Project: project-name</dt> 
 
<dt>X-KGB-Auth: hash</dt> 

</dl>
<p>The project name is the string identifying the project on the server side, and the hash is the hexadecimal representation of the SHA-1 hash calculated over the following data:</p>
<dl> 
<dt>Project password</dt> 
<dd>This is the shared password known to the client and the server.</dd> 
<dt>project-name</dt> 
 
<dt>request-text</dt> 
<dd>This is the JSON-encoded request text. The same that is sent in the HTTP body.</dd>
</dl> <h3>Commit notification</h3>
<p>Request is a JSON-RPC call to a method called <b>commit_v4</b> with a single argument, which is a map with the following possible keys:</p>
<dl> 
<dt>repo_id <i>project-name</i></dt> 
 
<dt>rev_prefix <i>revision-prefix</i></dt> 
<dd>Usually &quot;r&quot; for Subversion commits</dd> 
<dt>commit_id <i>commit id</i></dt> 
<dd>Subversion revision, Git hash or just empty (for CVS).</dd> 
<dt>changes <i>changes list</i></dt> 
<dd>A list of changes, encoded as strings. It is simple file name prepended with &quot;(A)&quot; for added, &quot;(M)&quot; (or nothing) for modified and &quot;(D)&quot; for deleted. See App::KGB::Change.</dd> 
<dt>commit_log <i>log message</i></dt> 
 
<dt>author <i>user/name</i></dt> 
 
<dt>branch <i>branch name</i></dt> 
 
<dt>module <i>module name</i></dt> 
 
<dt>extra <i>additional information</i></dt> 
<dd>A map with extra information. Currently &quot;web_link&quot; is the only member that the server recognises.</dd>
</dl> <h3>Plain message relay</h3>
<p>The message relay calls are to the <b>relay_message</b> method, with the only argument the message to be relayed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kgb-client/">kgb-client</a></b>(1), <b><a href="/docs/linux/man/1-kgb-bot/">kgb-bot</a></b>(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Damyan Ivanov dmn@debian.org</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2012 Damyan Ivanov</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
