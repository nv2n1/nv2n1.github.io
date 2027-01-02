---
title: "Apache::Session::Serialize::JSON(3)"
name: "apache-session-serialize-json"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-serialize-json/"
description: "Apache::Session::Serialize::JSON – Use JSON to zip up data"
---

<p>Apache::Session::Serialize::JSON – Use JSON to zip up data</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Serialize::JSON;
 $zipped = Apache::Session::Serialize::JSON::serialize($ref);
 $ref = Apache::Session::Serialize::JSON::unserialize($zipped);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the serialization interface of Apache::Session. It serializes the data in the session object by use of JSON &quot;to_json&quot; and &quot;from_json&quot;. The serialized data is UTF-8 text.</p> <h2>SEE ALSO</h2>
<p>JSON, Apache::Session</p> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;http://jira.ow2.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
