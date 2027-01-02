---
title: "Rex::Group::Lookup::File(3)"
name: "rex-group-lookup-file"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-group-lookup-file/"
description: "Rex::Group::Lookup::File – read hostnames from a file."
---

<p>Rex::Group::Lookup::File – read hostnames from a file.</p> <h2>DESCRIPTION</h2>
<p>With this module you can define hostgroups out of a file.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Group::Lookup::File;
 group "webserver" =&gt; lookup_file("./hosts.lst");</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>lookup_file($file)</h3>
<p>With this function you can read hostnames from a file. Every hostname in one line.</p>

<pre> group &quot;webserver&quot;  =&gt; lookup_file(&quot;./webserver.lst&quot;);
 group &quot;mailserver&quot; =&gt; lookup_file(&quot;./mailserver.lst&quot;);
</pre>
