---
title: "autouse(3)"
name: "autouse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autouse/"
description: "autouse – postpone load of modules until a function is used"
---

<p>autouse – postpone load of modules until a function is used</p> <h2>SYNOPSIS</h2>
<pre><code>  use autouse 'Carp' =&gt; qw(carp croak);
  carp "this carp was predeclared and autoused ";</code></pre><h2>DESCRIPTION</h2>
<p>If the module &quot;Module&quot; is already loaded, then the declaration</p>

<pre>  use autouse 'Module' =&gt; qw(func1 func2($;$));
</pre>
<p>is equivalent to</p>

<pre>  use Module qw(func1 func2);
</pre>
<p>if &quot;Module&quot; defines <b>func2()</b> with prototype &quot;($;$)&quot;, and <b>func1()</b> has no prototypes. (At least if &quot;Module&quot; uses &quot;Exporter&quot;'s &quot;import&quot;, otherwise it is a fatal error.)</p>
<p>If the module &quot;Module&quot; is not loaded yet, then the above declaration declares functions <b>func1()</b> and <b>func2()</b> in the current package. When these functions are called, they load the package &quot;Module&quot; if needed, and substitute themselves with the correct definitions.</p> <h2>WARNING</h2>
<p>Using &quot;autouse&quot; will move important steps of your program's execution from compile time to runtime. This can</p>
<ul> <li>Break the execution of your program if the module you &quot;autouse&quot;d has some initialization which it expects to be done early.</li> <li>hide bugs in your code since important checks (like correctness of prototypes) is moved from compile time to runtime. In particular, if the prototype you specified on &quot;autouse&quot; line is wrong, you will not find it out until the corresponding function is executed. This will be very unfortunate for functions which are not always called (note that for such functions &quot;autouse&quot;ing gives biggest win, for a workaround see below).</li>
</ul>
<p>To alleviate the second problem (partially) it is advised to write your scripts like this:</p>

<pre>  use Module;
  use autouse Module =&gt; qw(carp($) croak(&amp;$));
  carp &quot;this carp was predeclared and autoused &quot;;
</pre>
<p>The first line ensures that the errors in your argument specification are found early. When you ship your application you should comment out the first line, since it makes the second one useless.</p> <h2>AUTHOR</h2>
<p>Ilya Zakharevich (ilya@math.ohio-state.edu)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
