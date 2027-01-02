---
title: "Software::Copyright::Owner(3)"
name: "software-copyright-owner"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-copyright-owner/"
description: "Software::Copyright::Owner – Copyright owner class"
---

<p>Software::Copyright::Owner – Copyright owner class</p> <h2>VERSION</h2>
<p>version 0.015</p> <h2>SYNOPSIS</h2>
<pre><code> use Software::Copyright::Owner;
 # one owner
 my $owner = Software::Copyright::Owner-&gt;new('Joe &lt;joe@example.com&gt;');
 $owner-&gt;name; # =&gt; is "Joe"
 $owner-&gt;email; # =&gt; is 'joe@example.com'
 $owner-&gt;identifier; # =&gt; is 'Joe'
 # stringification
 my $s = "$owner"; # =&gt; is 'Joe &lt;joe@example.com&gt;'
 # several owners, separated by "and" or ","
 my $owner2 = Software::Copyright::Owner-&gt;new('Joe &lt;joe@example.com&gt;, William, Jack and Averell');
 $owner2-&gt;name; # =&gt; is undef
 $owner2-&gt;email; # =&gt; is undef
 $owner2-&gt;record; # =&gt; is 'Joe &lt;joe@example.com&gt;, William, Jack and Averell'
 $owner2-&gt;identifier; # =&gt; is 'Joe &lt;joe@example.com&gt;, William, Jack and Averell'
 # stringification
 $s = "$owner2"; # =&gt; is 'Joe &lt;joe@example.com&gt;, William, Jack and Averell'</code></pre><h2>DESCRIPTION</h2>
<p>This class holds the name and email of a copyright holder.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor can be called without argument or with a string containing a name and an optional email address. E.g:</p>

<pre> my $owner = Software::Copyright::Owner-&gt;new();
 my $owner = Software::Copyright::Owner-&gt;new('Joe');
 my $owner = Software::Copyright::Owner-&gt;new('Joe &lt;joe@example.com&gt;');
</pre>
<p>It can also be called with copyright assignment involving more than one person. See synopsis for details.</p> <h2>Methods</h2> <h3>name</h3>
<p>Set or get owner's name. Note that names with Unicode characters are normalized to Canonical Composition (NFC). Name can be empty when the copyright owners has more that one name (i.e. &quot;John Doe and Jane Doe&quot;) or if the string passed to new() contains unexpected information (like a year).</p> <h3>record</h3>
<p>Set or get the record of a copyright. The record is set by constructor when the owner contains more than one name or if the owner contains unexpected information.</p> <h3>identifier</h3>
<p>Returns &quot;name&quot; or &quot;record&quot;.</p> <h3>email</h3>
<p>Set or get owner's email</p> <h3>stringify</h3>
<p>Returns a string containing name (or record) and email (if any) of the copyright owner.</p> <h3>Operator overload</h3>
<p>Operator &quot;&quot; is overloaded to call &quot;stringify&quot;.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2022 by Dominique Dumont &lt;dod@debian.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
