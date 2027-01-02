---
title: "Set::Scalar::Valued(3)"
name: "set-scalar-valued"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-scalar-valued/"
description: "Set::Scalar::Valued – valued sets"
---

<p>Set::Scalar::Valued – valued sets</p> <h2>SYNOPSIS</h2>
<pre><code>    use Set::Scalar::Valued;
    $s = Set::Scalar::Valued-&gt;new;
    $s-&gt;insert(a =&gt; 12, 'b c' =&gt; $d);
    $s-&gt;delete('b c' =&gt; $d);
    $t = Set::Scalar-&gt;new(x =&gt; $y, y =&gt; $z);</code></pre><h2>DESCRIPTION</h2>
<p>Valued sets are an extension of the traditional set concept. In addition to a member just existing in the set, the member also has a distinct value. You can think of this a combination of a traditional set and a Perl hash.</p>
<p>The used methods are as for the traditional of Set::Scalar, with the difference that when creating (<b>new()</b>) or modifying (<b>insert()</b>, <b>delete()</b>, <b>invert()</b>), you must supply twice the number of arguments: the member-value pairs, instead of just the members. Note, though, that in the current implementation of <b>delete()</b> the value half is unused, the deletion is by the member. In future implementation this behavior may change so that also the value matters.</p>
<p>There are a couple of additional methods:</p>

<pre>    %ve = $s-&gt;valued_members;
</pre>
<p>which returns the member-value pairs, and</p>

<pre>    @v  = $s-&gt;values;
</pre>
<p>which returns just the values (in the same order as the <b>members()</b> method would return the members), and</p>

<pre>    $v  = $s-&gt;value($member);
</pre>
<p>which returns the value of the member.</p>
<p>The display format of a valued set is the member-value pairs separated by &quot; =&gt; &quot;, the pairs separated by &quot;, &quot; and enclosed in curly brackets {}.</p> <h2>AUTHOR</h2>
<p>Jarkko Hietaniemi &lt;jhi@iki.fi&gt;</p>
