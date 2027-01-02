---
title: "Dancer::Engine(3)"
name: "dancer-engine"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-engine/"
description: "Dancer::Engine – base class for Dancer engines"
---

<p>Dancer::Engine – base class for Dancer engines</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    my $engine = Dancer::Engine-&gt;build( Serializer =&gt; 'JSON', $configuration );</code></pre><h2>DESCRIPTION</h2>
<p>Dancer has various engines such Serializer engines, Template engines, Logger engines and Session handlers engines. This is the base class for all Dancer engines.</p>
<p>If you're writing an engine of a common type (such as those mentioned above), you probably want to simply use their base class, which in turn use Dancer::Engine. For example, Template engines inherit from Dancer::Template::Abstract and Serializer engines inherit from Dancer::Serializer::Abstract. Those <i>Abstract</i> base classes inherit from Dancer::Engine.</p>
<p>If a new type of Dancer engine is created, it is best it inherits from this class.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The name of the engine, such as <i>JSON</i>, or <i>Simple</i>.</p> <h3>type</h3>
<p>The type of the engine, such as <i>Serializer</i>, or <i>Session</i>.</p> <h2>METHODS/SUBROUTINES</h2> <h3>config</h3>
<p>Fetches the configuration of the engine.</p>

<pre>    my $configuration = $engine-&gt;config;
</pre>
<p>You can <b>only</b> set the configuration at initialization time, not after.</p> <h3>build</h3>
<p>Builds and returns the engine.</p>

<pre>    my $engine = Dancer::Engine-&gt;build( $type =&gt; $name, $config );
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
