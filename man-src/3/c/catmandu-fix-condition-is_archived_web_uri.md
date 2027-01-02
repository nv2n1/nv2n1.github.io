---
title: "Catmandu::Fix::Condition::is_archived_web_uri(3)"
name: "catmandu-fix-condition-is_archived_web_uri"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-is_archived_web_uri/"
description: "Catmandu::Fix::Condition::is_archived_web_uri – check of a field contains an HTTP or HTTPS URI which is archived in a web archive"
---

<p>Catmandu::Fix::Condition::is_archived_web_uri – check of a field contains an HTTP or HTTPS URI which is archived in a web archive</p> <h2>SYNOPSIS</h2>
<pre><code>   # Check if an archived version is available for any year...
   if is_archived_web_uri(uri_field,'')
     ...
   else
     ...
   end
   # Check if an archived version is available for a year...
   if is_archived_web_uri(uri_field,2013)
     ...
   else
     ...
   end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
