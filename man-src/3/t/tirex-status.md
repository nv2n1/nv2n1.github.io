---
title: "Tirex::Status(3)"
name: "tirex-status"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-status/"
description: "Tirex::Status – Status of running master daemon in shared memory"
---

<p>Tirex::Status – Status of running master daemon in shared memory</p> <h2>SYNOPSIS</h2>
<pre><code>my $status = Tirex::Status-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>This package manages the status of the master daemon in shared memory.</p> <h2>METHODS</h2> <h3>Tirex::Status-&gt;new( master =&gt; 1 );</h3>
<p>If 'master' is true the shared memory is created (and destroyed afterwards). Only the master server should do this.</p> <h3>$status-&gt;<b>destroy()</b></h3>
<p>Destroy shared memory segment.</p> <h3>$status-&gt;update(key1 =&gt; val1, key2 =&gt; val2, ...)</h3>
<p>Update shared memory with current status. Call with key-value pairs that should be added to status.</p> <h3>$status-&gt;write($string)</h3>
<p>Write a string into shared memory.</p> <h3>$status-&gt;<b>read()</b></h3>
<p>Read a string from shared memory.</p>
<p>Returns the string read, or undef if the shared memory was not accessible.</p>
