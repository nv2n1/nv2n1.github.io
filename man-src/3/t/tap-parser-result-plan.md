---
title: "TAP::Parser::Result::Plan(3)"
name: "tap-parser-result-plan"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result-plan/"
description: "TAP::Parser::Result::Plan – Plan result token."
---

<p>TAP::Parser::Result::Plan – Plan result token.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of TAP::Parser::Result. A token of this class will be returned if a plan line is encountered.</p>

<pre> 1..1
 ok 1 - woo hooo!
</pre>
<p>1..1 is the plan. Gotta have a plan.</p> <h2>OVERRIDDEN METHODS</h2>
<p>Mainly listed here to shut up the pitiful screams of the pod coverage tests. They keep me awake at night.</p>
<ul> <li>&quot;as_string&quot;</li> <li>&quot;raw&quot;</li>
</ul> <h3>Instance Methods</h3>
<p><i>&quot;plan&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_plan ) {
     print $result-&gt;plan;
  }
</pre>
<p>This is merely a synonym for &quot;as_string&quot;.</p>
<p><i>&quot;tests_planned&quot;</i><i></i></p>

<pre>  my $planned = $result-&gt;tests_planned;
</pre>
<p>Returns the number of tests planned. For example, a plan of 1..17 will cause this method to return '17'.</p>
<p><i>&quot;directive&quot;</i><i></i></p>

<pre> my $directive = $plan-&gt;directive;
</pre>
<p>If a SKIP directive is included with the plan, this method will return it.</p>

<pre> 1..0 # SKIP: why bother?
</pre>
<p><i>&quot;has_skip&quot;</i><i></i></p>

<pre>  if ( $result-&gt;has_skip ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not this test has a SKIP directive.</p>
<p><i>&quot;explanation&quot;</i><i></i></p>

<pre> my $explanation = $plan-&gt;explanation;
</pre>
<p>If a SKIP directive was included with the plan, this method will return the explanation, if any.</p>
<p><i>&quot;todo_list&quot;</i><i></i></p>

<pre>  my $todo = $result-&gt;todo_list;
  for ( @$todo ) {
      ...
  }
</pre>
