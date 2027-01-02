---
title: "ZMQ::FFI::Util(3)"
name: "zmq-ffi-util"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq-ffi-util/"
description: "ZMQ::FFI::Util – zmq convenience functions"
---

<p>ZMQ::FFI::Util – zmq convenience functions</p> <h2>VERSION</h2>
<p>version 1.19</p> <h2>SYNOPSIS</h2>
<pre><code>    use ZMQ::FFI::Util q(zmq_soname zmq_version)
    my $soname = zmq_soname();
    my ($major, $minor, $patch) = zmq_version($soname);</code></pre><h2>FUNCTIONS</h2> <h3>zmq_soname([die =&gt; 0|1])</h3>
<p>Tries to load &quot;libzmq&quot; by looking for platform-specific shared library file using FFI::CheckLib with a fallback to Alien::ZMQ::latest.</p>
<p>Returns the name of the first one that was successful or undef. If you would prefer exceptional behavior pass &quot;die =&gt; 1&quot;</p> <h3>($major, $minor, $patch) = zmq_version([$soname])</h3>
<p>return the libzmq version as the list &quot;($major, $minor, $patch)&quot;. $soname can either be a filename available in the ld cache or the path to a library file. If $soname is not specified it is resolved using &quot;zmq_soname&quot; above</p>
<p>If $soname cannot be resolved undef is returned</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>ZMQ::FFI</dd>
</dl> <h2>AUTHOR</h2>
<p>Dylan Cali &lt;calid1984@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Dylan Cali.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
