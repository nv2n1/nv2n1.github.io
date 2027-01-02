---
title: "Catalyst::Helper::Model::Adaptor(3)"
name: "catalyst-helper-model-adaptor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-helper-model-adaptor/"
description: "Catalyst::Helper::Model::Adaptor – helper for the incredibly lazy"
---

<p>Catalyst::Helper::Model::Adaptor – helper for the incredibly lazy</p> <h2>SYNOPSIS</h2>
<p>Running:</p><pre><code>    ./script/myapp_create.pl model SomeClass Adaptor MyApp::Backend::SomeClass create</code></pre><p>Will create "YourApp::Model::SomeClass" that looks like:</p><pre><code>    package YourApp::Model::SomeClass;
    use strict;
    use warnings;
    use base 'Catalyst::Model::Adaptor';
    
    __PACKAGE__-&gt;config( 
        class       =&gt; 'MyApp::Backend::SomeClass',
        constructor =&gt; 'create',
    );
    1;</code></pre><p>Why you need a script to generate that is beyond me, but here it is.</p><h2>ARGUMENTS</h2>
<pre>   ./script/myapp_create.pl model &lt;model_name&gt; Adaptor &lt;class&gt; [&lt;constructor&gt;]
</pre>
<p>You need to sepecify the &quot;model_name&quot; (the name of the model), and &quot;class&quot;, the class being adapted. If &quot;$class-&gt;new&quot; isn't going to do what you want, pass the name of $class's constructor as &quot;constructor&quot;.</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &quot;&lt;jrockway@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
<p>No copyright claim is asserted over the generated code.</p>
