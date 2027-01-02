---
title: "Dancer::Serializer(3)"
name: "dancer-serializer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-serializer/"
description: "Dancer::Serializer – serializer wrapper for Dancer"
---

<p>Dancer::Serializer – serializer wrapper for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This module is the wrapper that provides support for different serializers.</p> <h2>USAGE</h2> <h3>Configuration</h3>
<p>The <b>serializer</b> configuration variable tells Dancer which serializer to use to deserialize request and serialize response.</p>
<p>You change it either in your config.yml file:</p>

<pre>    serializer: &quot;YAML&quot;
</pre>
<p>Or in the application code:</p>

<pre>    # setting JSON as the default serializer
    set serializer =&gt; 'JSON';
</pre>
<p>In your routes you can access parameters just like any route.</p>
<p>When in a route you return a Perl data structure, it will be serialized automatically to the respective serialized engine (for instance, &quot;JSON&quot;).</p>
<p>For &quot;PUT&quot; and &quot;POST&quot; methods you can access the &quot;request-&gt;body&quot; as a string, and you can unserialize it, if you really need to. If your content type is recognized by the serializer, &quot;request-&gt;body&quot; will be unserialized automatically, and it will be available as a standard parameter.</p>
<p>For instance, if you call</p>

<pre> curl -X POST -H 'Content-Type: application/json' -d '{&quot;id&quot;:&quot;bar&quot;}' /foo
</pre>
<p>your &quot;foo&quot; route can do something like:</p>

<pre>  post &quot;/foo&quot; =&gt; {
     my $id = param('id'); # gets &quot;bar&quot;
     #  ...
  }
</pre> <h2>AUTHORS</h2>
<p>This module has been written by Alexis Sukrieh and Franck Cuny. See the AUTHORS file that comes with this distribution for details.</p> <h2>LICENSE</h2>
<p>This module is free software and is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See Dancer for details about the complete framework.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
