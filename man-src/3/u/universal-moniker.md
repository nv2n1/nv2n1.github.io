---
title: "UNIVERSAL::moniker(3)"
name: "universal-moniker"
section: "3"
letter: "u"
url: "/docs/linux/man/3-universal-moniker/"
description: "UNIVERSAL::moniker – Nicer names for your Perl modules/classes"
---

<p>UNIVERSAL::moniker – Nicer names for your Perl modules/classes</p> <h2>SYNOPSIS</h2>
<pre><code>  use UNIVERSAL::moniker;</code></pre><h2>DESCRIPTION</h2>
<p>Class names in Perl often don't sound great when spoken, or look good when written in prose. For this reason, we tend to say things like &quot;customer&quot; or &quot;basket&quot; when we are referring to &quot;My::Site::User::Customer&quot; or &quot;My::Site::Shop::Basket&quot;. We thought it would be nice if our classes knew what we would prefer to call them.</p>
<p>This module will add a &quot;moniker&quot; (and &quot;plural_moniker&quot;) method to &quot;UNIVERSAL&quot;, and so to every class or module.</p> <h3>moniker</h3>
<pre>  $ob-&gt;moniker;
</pre>
<p>Returns the moniker for $ob. So, if $ob-&gt;isa(&quot;Big::Scary::Animal&quot;), &quot;moniker&quot; will return &quot;animal&quot;.</p> <h3>plural_moniker</h3>
<pre>  $ob-&gt;plural_moniker;
</pre>
<p>Returns the plural moniker for $ob. So, if $ob-&gt;isa(&quot;Cephalopod::Octopus&quot;), &quot;plural_moniker&quot; will return &quot;octopuses&quot;.</p>
<p>(You need to install Lingua::EN::Inflect for this to work.)</p> <h2>AUTHORS</h2>
<p>Marty Pauley &lt;marty+perl@kasei.com&gt;, Tony Bowden &lt;tony@kasei.com&gt;, Elizabeth Mattijsen &lt;liz@dijkmat.nl&gt;</p>
<p>(Yes, 3 authors for such a small module!)</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (C) 2004 Kasei
  This program is free software; you can redistribute it under the same terms as
  Perl.
  This program is distributed in the hope that it will be useful, but WITHOUT
  ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
  FOR A PARTICULAR PURPOSE.
</pre>
