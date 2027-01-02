---
title: "Ace::Model(3)"
name: "ace-model"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-model/"
description: "Ace::Model – Get information about AceDB models"
---

<p>Ace::Model – Get information about AceDB models</p> <h2>SYNOPSIS</h2>
<pre><code>  use Ace;
  my $db = Ace-&gt;connect(-path=&gt;'/usr/local/acedb/elegans');
  my $model = $db-&gt;model('Author');
  print $model;
  $name = $model-&gt;name;
  @tags = $model-&gt;tags;
  print "Paper is a valid tag" if $model-&gt;valid_tag('Paper');</code></pre><h2>DESCRIPTION</h2>
<p>This class is provided for access to AceDB class models. It provides the model in human-readable form, and does some limited but useful parsing on your behalf.</p>
<p>Ace::Model objects are obtained either by calling an Ace database handle's <b>model()</b> method to retrieve the model of a named class, or by calling an Ace::Object's <b>model()</b> method to retrieve the object's particular model.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  $model = Ace::Model-&gt;new($model_data);
</pre>
<p>This is a constructor intended only for use by Ace and Ace::Object classes. It constructs a new Ace::Model object from the raw string data in models.wrm.</p> <h3><b>name()</b></h3>
<pre>  $name = $model-&gt;name;
</pre>
<p>This returns the class name for the model.</p> <h3><b>tags()</b></h3>
<pre>   @tags = $model-&gt;tags;
</pre>
<p>This returns a list of all the valid tags in the model.</p> <h3><b>valid_tag()</b></h3>
<pre>   $boolean  = $model-&gt;valid_tag($tag);
</pre>
<p>This returns true if the given tag is part of the model.</p> <h3><b>path()</b></h3>
<pre>   @path = $model-&gt;path($tag)
</pre>
<p>Returns the path to the indicated tag, returning a list of intermediate tags. For example, in the C elegans ?Locus model, the path for 'Compelementation_data&quot; will return the list ('Type','Gene').</p> <h3><b>asString()</b></h3>
<pre>   print $model-&gt;asString;
</pre>
<p><b>asString()</b> returns the human-readable representation of the model with comments stripped out. Internally this method is called to automatically convert the model into a string when appropriate. You need only to start performing string operations on the model object in order to convert it into a string automatically:</p>

<pre>   print &quot;Paper is unique&quot; if $model=~/Paper ?Paper UNIQUE/;
</pre> <h2>SEE ALSO</h2>
<p>Ace</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@w3.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1997-1998, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
