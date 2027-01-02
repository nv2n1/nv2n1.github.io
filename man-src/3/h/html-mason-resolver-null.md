---
title: "HTML::Mason::Resolver::Null(3)"
name: "html-mason-resolver-null"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-resolver-null/"
description: "HTML::Mason::Resolver::Null – a do-nothing resolver"
---

<p>HTML::Mason::Resolver::Null – a do-nothing resolver</p> <h2>SYNOPSIS</h2>
<pre><code>  my $resolver = HTML::Mason::Resolver::Null-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This HTML::Mason::Resolver subclass is useful if you want to create components via the &quot;HTML::Mason::Interp-&gt;make_component&quot; method and you never plan to interact with the filesystem.</p>
<p>Basically, it provides all of the necessary resolver methods but none of them do anything.</p>
<p>This means that if you use this method things like &quot;$interp-&gt;exec&quot; will simply not work at all.</p>
<p>However, if you just want to make a component with an interpreter and execute that component it can be useful. For example:</p>

<pre>  my $interp = HTML::Mason::Interp-&gt;new( resolver_class =&gt; 'HTML::Mason::Resolver::Null',
                                         data_dir =&gt; '/tmp' );
  my $comp = $interp-&gt;make_component( comp_source =&gt; &lt;&lt;'EOF' );
% my $var = 'World';
Hello, &lt;% $var %&gt;!
EOF
  my $buffer;
  my $request = $interp-&gt;make_request( out_method =&gt; \$buffer, comp =&gt; $comp );
  $request-&gt;exec;
  print $buffer;
</pre>
