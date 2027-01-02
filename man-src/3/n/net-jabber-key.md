---
title: "Net::Jabber::Key(3)"
name: "net-jabber-key"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-key/"
description: "Net::Jabber::Key – Jabber Key Library"
---

<p>Net::Jabber::Key – Jabber Key Library</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::Jabber::Key is a module that provides a developer easy access
  to generating, caching, and comparing keys.</code></pre><h2>DESCRIPTION</h2>
<pre>  Key.pm is a helper module for the Net::Jabber::Transport.  When the
  Transport talks to a Client it sends a key and expects to get that
  key back from the Client.  This module provides an API to generate,
  cache, and then compare the key send from the Client.
</pre> <h3>Basic Functions</h3>
<pre>    $Key = new Net::Jabber::Key();
    $key = $Key-&gt;Generate();
    $key = $Key-&gt;Create(&quot;bob\@jabber.org&quot;);
    $test = $Key-&gt;Compare(&quot;bob\@jabber.org&quot;,&quot;some key&quot;);
</pre> <h2>METHODS</h2> <h3>Basic Functions</h3>
<pre>    new(debug=&gt;string,       - creates the Key object.  debug should
        debugfh=&gt;FileHandle,   be set to the path for the debug
        debuglevel=&gt;integer)   log to be written.  If set to &quot;stdout&quot; 
                               then the debug will go there.  Also, you
                               can specify a filehandle that already
                               exists and use that.  debuglevel controls
                               the amount of debug.  0 is none, 1 is
                               normal, 2 is all.
    Generate() - returns a key in Digest SHA1 form based on the current
                 time and the PID.
    Create(cacheString) - generates a key and caches it with the key 
                          of cacheString.  Create returns the key.
    Compare(cacheString, - compares the key stored in the cache under
            keyString)     cacheString with the keyString.  Returns 1
                           if they match, and 0 otherwise.
</pre> <h2>AUTHOR</h2>
<p>By Ryan Eatmon in May of 2000 for http://jabber.org.</p> <h2>COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
