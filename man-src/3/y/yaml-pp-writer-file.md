---
title: "YAML::PP::Writer::File(3)"
name: "yaml-pp-writer-file"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-writer-file/"
description: "YAML::PP::Writer::File – Write YAML output to file or file handle"
---

<p>YAML::PP::Writer::File – Write YAML output to file or file handle</p> <h2>SYNOPSIS</h2>
<pre><code>    my $writer = YAML::PP::Writer::File-&gt;new(output =&gt; $file);</code></pre><h2>DESCRIPTION</h2>
<p>The YAML::PP::Emitter sends its output to the writer.</p>
<p>You can use your own writer. if you want to send the YAML output to somewhere else. See t/44.writer.t for an example.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $writer = YAML::PP::Writer::File-&gt;new(output =&gt; $file);
    my $writer = YAML::PP::Writer::File-&gt;new(output =&gt; $filehandle);
    </pre> <p>Constructor.</p> </dd> 
<dt>write</dt> 
<dd> <pre>    $writer-&gt;write('- ');
    </pre> </dd> 
<dt>init</dt> 
<dd> <pre>    $writer-&gt;init;
    </pre> <p>Initialize</p> </dd> 
<dt>finish</dt> 
<dd> <pre>    $writer-&gt;finish;
    </pre> <p>Gets called when the output ends. If The argument was a filename, the filehandle will be closed. If the argument was a filehandle, the caller needs to close it.</p> </dd> 
<dt>output, set_output</dt> 
<dd>Getter/setter for the YAML output</dd>
</dl>
