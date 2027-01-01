---
title: "Catmandu::Util::Path(3)"
name: "catmandu-util-path"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-util-path/"
description: "Catmandu::Util::Path – Path related utility functions"
---

<p>Catmandu::Util::Path – Path related utility functions</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>looks_like_path($str)</dt> 
<dd>Returns 1 if the given string is a path, 0 otherwise. Only recognizes Catmandu::Path::simple paths prefixed with a dollar sign at the moment.  <pre>    looks_like_path(&quot;$.foo.bar.$append&quot;)
    # =&gt; 1
    looks_like_path(&quot;waffles&quot;)
    # =&gt; 0
    </pre> </dd> 
<dt>as_path($str, $type)</dt> 
<dd>Helper function that returns a Catmandu::Path instance for the given path string. The optional $type argument gives preliminary support for alternative path implementations and defaults to 'simple'.  <pre>    as_path(&quot;$.foo.bar.$append&quot;)
    # is equivalent to
    Catmandu::Path::simple-&gt;new(path =&gt; &quot;$.foo.bar.$append&quot;);
    </pre> </dd>
</dl>
