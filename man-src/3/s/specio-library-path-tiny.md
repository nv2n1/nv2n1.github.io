---
title: "Specio::Library::Path::Tiny(3)"
name: "specio-library-path-tiny"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-library-path-tiny/"
description: "Specio::Library::Path::Tiny – Path::Tiny types and coercions for Specio"
---

<p>Specio::Library::Path::Tiny – Path::Tiny types and coercions for Specio</p> <h2>VERSION</h2>
<p>version 0.05</p> <h2>SYNOPSIS</h2>
<pre><code>  use Specio::Library::Path::Tiny;
  has path =&gt; ( isa =&gt; t('Path') );</code></pre><h2>DESCRIPTION</h2>
<p>This library provides a set of Path::Tiny types and coercions for Specio. These types can be used with Moose, Moo, Params::ValidationCompiler, and other modules.</p> <h2>TYPES</h2>
<p>This library provides the following types:</p> <h3>Path</h3>
<p>A Path::Tiny object.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot;.</p> <h3>AbsPath</h3>
<p>A Path::Tiny object where &quot;$path-&gt;is_absolute&quot; returns true.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot; followed by call to &quot;$path-&gt;absolute&quot;.</p> <h3>RealPath</h3>
<p>A Path::Tiny object where &quot;$path-&gt;realpath eq $path&quot;.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot; followed by call to &quot;$path-&gt;realpath&quot;.</p> <h3>File</h3>
<p>A Path::Tiny object which is a file on disk according to &quot;$path-&gt;is_file&quot;.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot;.</p> <h3>AbsFile</h3>
<p>A Path::Tiny object which is a file on disk according to &quot;$path-&gt;is_file&quot; where &quot;$path-&gt;is_absolute&quot; returns true.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot; followed by call to &quot;$path-&gt;absolute&quot;.</p> <h3>RealFile</h3>
<p>A Path::Tiny object which is a file on disk according to &quot;$path-&gt;is_file&quot; where &quot;$path-&gt;realpath eq $path&quot;.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot; followed by call to &quot;$path-&gt;realpath&quot;.</p> <h3>Dir</h3>
<p>A Path::Tiny object which is a directory on disk according to &quot;$path-&gt;is_dir&quot;.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot;.</p> <h3>AbsDir</h3>
<p>A Path::Tiny object which is a directory on disk according to &quot;$path-&gt;is_dir&quot; where &quot;$path-&gt;is_absolute&quot; returns true.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot; followed by call to &quot;$path-&gt;absolute&quot;.</p> <h3>RealDir</h3>
<p>A Path::Tiny object which is a directory on disk according to &quot;$path-&gt;is_dir&quot; where &quot;$path-&gt;realpath eq $path&quot;.</p>
<p>Will be coerced from a string or arrayref via &quot;Path::Tiny::path&quot; followed by call to &quot;$path-&gt;realpath&quot;.</p> <h2>CREDITS</h2>
<p>The vast majority of the code in this distribution comes from David Golden's Types::Path::Tiny distribution.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio-Library-Path-Tiny/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio-Library-Path-Tiny can be found at &lt;https://github.com/houseabsolute/Specio-Library-Path-Tiny&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://www.urth.org/fs-donation.html&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Paulo Custodio &lt;pauloscustodio@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 - 2022 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
