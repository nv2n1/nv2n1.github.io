---
title: "Data::Phrasebook::Loader::Base(3)"
name: "data-phrasebook-loader-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook-loader-base/"
description: "Data::Phrasebook::Loader::Base – Base loader plugin class."
---

<p>Data::Phrasebook::Loader::Base – Base loader plugin class.</p> <h2>SYNOPSIS</h2>
<pre><code>  $class-&gt;new( %attributes );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Data::Phrasebook::Loader::Base&quot; acts as a base class for phrasebook plugins.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>&quot;new&quot; instantiates the plugin object, creating a blessed hash of any attributes passed as arguments.</p> <h2>INHERITABLE METHODS</h2> <h3>load</h3>
<p>&quot;load&quot; is an abstract method here. You must define your own in your subclass. Loads the phrasebook.</p> <h3>get</h3>
<p>&quot;get&quot; is an abstract method here. You must define your own in your subclass. Gets the phrase.</p> <h3>dicts</h3>
<p>&quot;dicts&quot; is an abstract method here. You must define your own in your subclass. Returns the list of dictionaries available.</p> <h3>keywords</h3>
<p>&quot;keywords&quot; is an abstract method here. You must define your own in your subclass. Returns the list of keywords available.</p> <h3>class</h3>
<p>Returns the current &quot;class&quot; of loader.</p> <h2>SEE ALSO</h2>
<p>Data::Phrasebook, Data::Phrasebook::Loader.</p> <h2>SUPPORT</h2>
<p>Please see the README file.</p> <h2>AUTHOR</h2>
<pre>  Barbie, &lt;barbie@cpan.org&gt;
  for Miss Barbell Productions &lt;http://www.missbarbell.co.uk&gt;.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2004-2013 Barbie for Miss Barbell Productions.
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic License v2.
</pre>
