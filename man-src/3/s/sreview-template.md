---
title: "SReview::Template(3)"
name: "sreview-template"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-template/"
description: "SReview::Template – process a string or a file and apply changes to it"
---

<p>SReview::Template – process a string or a file and apply changes to it</p> <h2>SYNOPSIS</h2>
<pre><code>  use SReview::Template;
  use SReview::Talk;
  my $talk = SReview::Talk-&gt;new(...);
  my $template = SReview::Template-&gt;new(talk =&gt; $talk, vars =&gt; { foo =&gt; "bar" }, regexvars =&gt; {"@FOO@" =&gt; "foo"});
  my $processed = $template-&gt;string("The @FOO@ is &lt;%== $foo %&gt;, and the talk is titled &lt;%== $talk-&gt;title %&gt;");
  # $processed now contains "The foo is bar, and the talk is titled ..."
  # (with the actual talk title there)
  $template-&gt;file("inputfile.txt", "outputfile.txt"</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SReview::Template&quot; is a simple wrapper around Mojo::Template. All the variables that are passed in to the &quot;vars&quot; parameter are passed as named variables to Mojo::Template.</p>
<p>In addition, some bits of SReview previously did some simple sed-like search-and-replace templating. For backwards compatibility, this module also supports such search-and-replace templating (e.g., SReview::Template::SVG has a few of those). These, however, are now deprecated; the $talk variable and Mojo::Template-style templates should be used instead.</p> <h2>ATTRIBUTES</h2>
<p>&quot;SReview::Template&quot; objects support the following attributes:</p> <h3>talk</h3>
<p>An SReview::Talk object for the talk that this template is for. Required. Will be passed on to the template as the $talk variable.</p> <h3>vars</h3>
<p>Additional Mojo::Template variables to be made available to the template.</p> <h3>regexvars</h3>
<p>Variables to be replaced by search-and-replace.</p> <h2>METHODS</h2> <h3>file</h3>
<p>A method to process an input file through the templating engine into an output file.</p>
<p>Takes to arguments: the name of the input file, followed by the name of the output file.</p>
<p>Is implemented in terms of the &quot;string&quot; method.</p> <h3>string</h3>
<p>A function to process a string, passed as the only argument. Returns the result of the template function.</p>
