---
title: "Catalyst::Plugin::Log::Dispatch(3)"
name: "catalyst-plugin-log-dispatch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-log-dispatch/"
description: "Catalyst::Plugin::Log::Dispatch – Log module of Catalyst that uses Log::Dispatch"
---

<p>Catalyst::Plugin::Log::Dispatch – Log module of Catalyst that uses Log::Dispatch</p> <h2>VERSION</h2>
<p>This document describes Catalyst::Plugin::Log::Dispatch version 2.15</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use Catalyst qw/Log::Dispatch/;</code></pre><p>configuration in source code</p><pre><code>    MyApp-&gt;config-&gt;{ Log::Dispatch } = [
        {
         class     =&gt; 'File',
         name      =&gt; 'file',
         min_level =&gt; 'debug',
         filename  =&gt; MyApp-&gt;path_to('debug.log'),
         format    =&gt; '[%p] %m %n',
        }];</code></pre><p>in myapp.yml</p><pre><code>    Log::Dispatch:
     - class: File
       name: file
       min_level: debug
       filename: __path_to(debug.log)__
       mode: append
       format: '[%p] %m %n'</code></pre><p>If you use Catalyst::Plugin::ConfigLoader, please load this module after Catalyst::Plugin::ConfigLoader.</p><h2>DESCRIPTION</h2>
<p>Catalyst::Plugin::Log::Dispatch is a plugin to use Log::Dispatch from Catalyst.</p> <h2>CONFIGURATION</h2>
<p>It is same as the configuration of Log::Dispatch excluding &quot;class&quot; and &quot;format&quot;.</p>
<dl> 
<dt>class</dt> 
<dd>The class name to Log::Dispatch::* object. Please specify the name just after &quot;Log::Dispatch::&quot; of the class name.</dd> 
<dt>format</dt> 
<dd>It is the same as the format option of Log::Dispatch::Config.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Catalyst, Log::Dispatch, Log::Dispatch::Config</p> <h2>AUTHOR</h2>
<p>Shota Takayama &quot;&lt;shot[at]bindstorm.jp&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2006, Shota Takayama &quot;&lt;shot[at]bindstorm.jp&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
