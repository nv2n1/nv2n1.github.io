---
title: "Config::Model::Warper(3)"
name: "config-model-warper"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-warper/"
description: "Config::Model::Warper – Warp tree properties"
---

<p>Config::Model::Warper – Warp tree properties</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> # internal class</code></pre><h2>DESCRIPTION</h2>
<p>Depending on the value of a warp master (In fact a Config::Model::Value or a Config::Model::CheckList object), this class changes the properties of a node (Config::Model::WarpedNode), a hash (Config::Model::HashId), a list (Config::Model::ListId), a checklist (Config::Model::CheckList) or another value.</p> <h2>Warper and warped</h2>
<p>Warping an object means that the properties of the object is changed depending on the value of another object.</p>
<p>The changed object is referred as the <i>warped</i> object.</p>
<p>The other object that holds the important value is referred as the <i>warp master</i> or the <i>warper</i> object.</p>
<p>You can also set up several warp master for one warped object. This means that the properties of the warped object is changed according to a combination of values of the warp masters.</p> <h2>Warp arguments</h2>
<p>Warp arguments are passed in a hash ref whose keys are &quot;follow&quot; and and &quot;rules&quot;:</p> <h3>Warp follow argument</h3>
<p>Grab string leading to the &quot;Config::Model::Value&quot; or Config::Model::CheckList warp master. E.g.:</p>

<pre> follow =&gt; '! tree_macro'
</pre>
<p>In case of several warp master, &quot;follow&quot; is a hash of named parameters. The values are several grab strings:</p>

<pre> follow =&gt; { m1 =&gt; '! macro1', m2 =&gt; '- macro2' }
</pre>
<p>Note: By design &quot;follow&quot; argument of warper module is a plain path to keep warp mechanism (relatively) simple. &quot;follow&quot; argument of Config::Model::ValueComputer has more features and is documented there</p> <h3>Warp rules argument</h3>
<p>&quot;rules&quot; argument is a list of hash refs that specify the warped object property changes. These rules specifies the actual property changes for the warped object depending on the value(s) of the warp master(s).</p>
<p>Use named parameters and a boolean expression to specify the effect. The first match is applied. In this case, rules is an array ref:</p>

<pre>  follow =&gt; { m =&gt; '! macro1' } ,
  rules =&gt; [
    { when =&gt; '$m eq &quot;A&quot;'              , apply =&gt; { &lt;effect for macro1 == A&gt; } },
    { when =&gt; '$m eq &quot;B&quot; or $m eq&quot;C &quot;' , apply =&gt; { &lt;effect for macro1 == B|C&gt; } }
  ]
</pre>
<p>In case of several warp masters, &quot;follow&quot; must use several named parameters:</p>

<pre> follow =&gt; { m1 =&gt; '! macro1', m2 =&gt; '- macro2' } ,
 rules =&gt; [
   { when =&gt; '$m1 eq &quot;A&quot; &amp;&amp; $m2 eq &quot;C&quot;', apply =&gt; { &lt;effect for A C&gt; } },
   { when =&gt; '$m1 eq &quot;A&quot; &amp;&amp; $m2 eq &quot;D&quot;', apply =&gt; { &lt;effect for A D&gt; } },
   { when =&gt; '$m1 eq &quot;B&quot; &amp;&amp; $m2 eq &quot;C&quot;', apply =&gt; { &lt;effect for B C&gt; } },
   { when =&gt; '$m1 eq &quot;B&quot; &amp;&amp; $m2 eq &quot;D&quot;', apply =&gt; { &lt;effect for B D&gt; } },
 ]
</pre>
<p>Of course some combinations of warp master values can have the same effect:</p>

<pre> follow =&gt; { m1 =&gt; '! macro1', m2 =&gt; '- macro2' } ,
 rules =&gt; [
   { when =&gt; '$m1 eq &quot;A&quot; &amp;&amp; $m2 eq &quot;C&quot;', apply =&gt; { &lt;effect X&gt; } },
   { when =&gt; '$m1 eq &quot;A&quot; &amp;&amp; $m2 eq &quot;D&quot;', apply =&gt; { &lt;effect Y&gt; } },
   { when =&gt; '$m1 eq &quot;B&quot; &amp;&amp; $m2 eq &quot;C&quot;', apply =&gt; { &lt;effect Y&gt; } },
   { when =&gt; '$m1 eq &quot;B&quot; &amp;&amp; $m2 eq &quot;D&quot;', apply =&gt; { &lt;effect Y&gt; } },
 ]
</pre>
<p>In this case, you can use different boolean expressions to save typing:</p>

<pre> follow =&gt; { m1 =&gt; '! macro1', m2 =&gt; '- macro2' } ,
 rules =&gt; [
   { when =&gt; '$m1 eq &quot;A&quot; &amp;&amp; $m2 eq &quot;C&quot;', apply =&gt; { &lt;effect X&gt; } },
   { when =&gt; '$m1 eq &quot;A&quot; &amp;&amp; $m2 eq &quot;D&quot;', apply =&gt; { &lt;effect Y&gt; } },
   { when =&gt; '$m1 eq &quot;B&quot; &amp;&amp; ( $m2 eq &quot;C&quot; or $m2 eq &quot;D&quot;) ', apply =&gt; { &lt;effect Y&gt; } },
 ]
</pre>
<p>Note that the boolean expression is sanitized and used in a Perl eval, so you can use most Perl syntax and regular expressions.</p>
<p>Functions (like &amp;foo) are called like &quot;$self-&gt;foo&quot; before evaluation of the boolean expression.</p>
<p>The rules must be declared with a slightly different way when a check_list is used as a warp master: a check_list has not a simple value. The rule must check whether a value is checked or not amongs all the possible items of a check list.</p>
<p>For example, let's say that $cl in the rule below point to a check list whose items are &quot;A&quot; and &quot;B&quot;. The rule must verify if the item is set or not:</p>

<pre> rules =&gt; [
   { when =&gt; '$cl.is_set(A)', apply =&gt; { &lt;effect when A is set&gt; } },
   { when =&gt; '$cl.is_set(B)', apply =&gt; { &lt;effect when B is set&gt; } },
   # can be combined
   { when =&gt; '$cl.is_set(B) and $cl.is_set(A)', apply =&gt; { &lt;effect when A and B are set&gt; } },
 ],
</pre>
<p>With this feature, you can control with a check list whether some element must be shown or not (assuming &quot;FooClass&quot; and &quot;BarClass&quot; classes are declared):</p>

<pre> element =&gt; [
   # warp master
   my_check_list =&gt; {
     type       =&gt; 'check_list',
     choice     =&gt; ['has_foo','has_bar']
   },
   # controlled element that show up only when has_foo is set
   foo =&gt; {
     type =&gt; 'warped_node',
     level =&gt; 'hidden',
     config_class_name =&gt; 'FooClass',
     follow =&gt; {
       selected =&gt; '- my_check_list'
     },
     rules =&gt; [
       {
         when =&gt; '$selected.is_set(has_foo)',
         apply =&gt; { level =&gt; 'normal' }
       }
     ]
   },
   # controlled element that show up only when has_bar is set
   bar =&gt; {
     type =&gt; 'warped_node',
     level =&gt; 'hidden',
     config_class_name =&gt; 'BarClass',
     follow =&gt; {
         selected =&gt; '- my_check_list'
     },
     rules =&gt; [
       {
         when =&gt; '$selected.is_set(has_bar)',
         apply =&gt; { level =&gt; 'normal' }
       }
     ]
   }
 ]
</pre> <h2>Methods</h2> <h3>warp_error</h3>
<p>This method returns a string describing:</p>
<ul> <li>The location(s) of the warp master</li> <li>The current value(s) of the warp master(s)</li> <li>The other values accepted by the warp master that can be tried (if the warp master is an enumerated type)</li>
</ul> <h2>How does this work ?</h2>
<dl> 
<dt>Registration</dt> 

</dl> <ul> <li>When a warped object is created, the constructor registers to the warp masters. The warp master are found by using the special string passed to the &quot;follow&quot; parameter. As explained in grab method, the string provides the location of the warp master in the configuration tree using a symbolic form.</li> <li>Then the warped object retrieve the value(s) of the warp master(s)</li> <li>Then the warped object warps itself using the above value(s). Depending on these value(s), the properties of the warped object are modified.</li>
</ul> 
<dl> 
<dt>Master update</dt> 

</dl> <ul> <li>When a warp master value is updated, the warp master calls <i>all</i> its warped object and pass them the new master value.</li> <li>Then each warped object modifies properties according to the new warp master value.</li>
</ul>  <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model::AnyThing, Config::Model::HashId, Config::Model::ListId, Config::Model::WarpedNode, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
