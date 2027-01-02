---
title: "warnings::illegalproto(3)"
name: "warnings-illegalproto"
section: "3"
letter: "w"
url: "/docs/linux/man/3-warnings-illegalproto/"
description: "warnings::illegalproto – Disable illegal prototype warnings on old Perls"
---

<p>warnings::illegalproto – Disable illegal prototype warnings on old Perls</p> <h2>VERSION</h2>
<p>version 0.001003</p> <h2>SYNOPSIS</h2>
<pre><code> use strictures 1;
 use signatures;
 no warnings::illegalproto;
 sub ($foo) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This module was implemented so that people can &quot;use strictures&quot; and &quot;use signatures&quot; at the same time. Thanks to mst, in Perl 5.12 and greater this is trivial, but before that a strange dance had to be done.</p>
<p>This module will do the right thing for both before and after 5.12, but if you want to use the native 5.12 and greater without this module, feel free to cargo cult the following:</p>

<pre> no if $[ &gt;= 5.012, warnings =&gt; 'illegalproto';
 no if $[ &lt; 5.012, 'warnings::illegalproto';
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
