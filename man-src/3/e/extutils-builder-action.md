---
title: "ExtUtils::Builder::Action(3)"
name: "extutils-builder-action"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-action/"
description: "ExtUtils::Builder::Action – The ExtUtils::Builder Action role"
---

<p>ExtUtils::Builder::Action – The ExtUtils::Builder Action role</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> $_-&gt;execute for @actions;
 
 open my $script, '&gt;', 'foo.sh';
 print $script shell_quote(@{$_}) for map { $_-&gt;to_command } @actions;</code></pre><h2>DESCRIPTION</h2>
<p>Actions are the cornerstone of the ExtUtils::Builder framework. They provide an interface between build tools (ExtUtils::MakeMaker, Module::Build) and building extensions. This allows both sides to be completely independent from each other. It is a flexible abstraction around pieces of work, this work can be a piece of perl code, an external command, a mix of those or possibly other things.</p> <h2>OVERVIEW</h2>
<p>An action can be consumed in many ways. It can be &quot;execute&quot;d, which is often the simplest way to deal with them. It can be serialized to commands that can be passed on to system or strings that can be &quot;eval&quot;led. If a consumer can deal with multiple of these, the &quot;preference&quot; method can be used to choose between options. On composite actions, &quot;flatten&quot; can be called to retrieve the constituent actions, on primitive actions it's just an identity operator. This is particularly useful before calling preference, because different sub-actions are likely to have different preferences.</p> <h2>METHODS</h2> <h3>execute(%arguments)</h3>
<p>Execute this action immediately. This may throw an exception on errors, but doesn't otherwise return anything. %arguments may be used by the command.</p>
<dl> 
<dt>•</dt> 
<dd>quiet <p>If true, this suppresses logging.</p> </dd>
</dl> <h3>to_command(%options)</h3>
<p>Convert the action into a set of platform appropriate commands. It returns a list of array-refs, each array-ref being an individual command that can be passes to &quot;system&quot; or equivalent. %options can influence how something is serialized in action-type specific ways, but shouldn't fundamentally affect the action that is performed. All options are optional.</p>
<dl> 
<dt>perl</dt> 
<dd>This contains the path to the current perl interpreter.</dd> 
<dt>config</dt> 
<dd>This should contain an ExtUtils::Config object, or equivalent.</dd>
</dl> <h3>to_code(%options)</h3>
<p>This returns a list of strings that can be evalled to sub-refs. %options can influence how something is serialized in action-type specific ways, but shouldn't fundamentally affect the action that is performed.</p> <h3>to_code_hash(%options)</h3>
<p>This returns a list of hashes that can be used to create Action::Code objects.</p> <h3>preference(@possibilities)</h3>
<p>This action returns the favored out of @possibilities. Valid values are &quot;execute&quot;, &quot;code&quot;, &quot;command&quot;, &quot;flatten&quot;. If no arguments are given, the favorite from all valid values is given.</p> <h3>flatten</h3>
<p>This action returns all actions behind this action. It may return itself, it may return a long list of actions, it may even return an empty list.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
