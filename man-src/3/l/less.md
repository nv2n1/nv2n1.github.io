---
title: "less(3)"
name: "less"
section: "3"
letter: "l"
url: "/docs/linux/man/3-less/"
description: "less – perl pragma to request less of something"
---

<p>less – perl pragma to request less of something</p> <h2>SYNOPSIS</h2>
<pre><code>    use less 'CPU';</code></pre><h2>DESCRIPTION</h2>
<p>This is a user-pragma. If you're very lucky some code you're using will know that you asked for less CPU usage or ram or fat or... we just can't know. Consult your documentation on everything you're currently using.</p>
<p>For general suggestions, try requesting &quot;CPU&quot; or &quot;memory&quot;.</p>

<pre>    use less 'memory';
    use less 'CPU';
    use less 'fat';
</pre>
<p>If you ask for nothing in particular, you'll be asking for less 'please'.</p>

<pre>    use less 'please';
</pre> <h2>FOR MODULE AUTHORS</h2>
<p>less has been in the core as a &quot;joke&quot; module for ages now and it hasn't had any real way to communicating any information to anything. Thanks to Nicholas Clark we have user pragmas (see perlpragma) and now &quot;less&quot; can do something.</p>
<p>You can probably expect your users to be able to guess that they can request less CPU or memory or just &quot;less&quot; overall.</p>
<p>If the user didn't specify anything, it's interpreted as having used the &quot;please&quot; tag. It's up to you to make this useful.</p>

<pre>  # equivalent
  use less;
  use less 'please';
</pre> <h3>&quot;BOOLEAN = less-&gt;of( FEATURE )&quot;</h3>
<p>The class method &quot;less-&gt;of( NAME )&quot; returns a boolean to tell you whether your user requested less of something.</p>

<pre>  if ( less-&gt;of( 'CPU' ) ) {
      ...
  }
  elsif ( less-&gt;of( 'memory' ) ) {
  }
</pre> <h3>&quot;FEATURES = less-&gt;of()&quot;</h3>
<p>If you don't ask for any feature, you get the list of features that the user requested you to be nice to. This has the nice side effect that if you don't respect anything in particular then you can just ask for it and use it like a boolean.</p>

<pre>  if ( less-&gt;of ) {
      ...
  }
  else {
      ...
  }
</pre> <h2>CAVEATS</h2>
<dl> 
<dt>This probably does nothing.</dt> 
 
<dt>This works only on 5.10+</dt> 
<dd>At least it's backwards compatible in not doing much.</dd>
</dl>
