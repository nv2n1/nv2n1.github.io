---
title: "Wiki::Toolkit::Formatter::Multiple(3)"
name: "wiki-toolkit-formatter-multiple"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-formatter-multiple/"
description: "Wiki::Toolkit::Formatter::Multiple – Allows a Wiki::Toolkit wiki to use more than one formatter."
---

<p>Wiki::Toolkit::Formatter::Multiple – Allows a Wiki::Toolkit wiki to use more than one formatter.</p> <h2>DESCRIPTION</h2>
<p>A &quot;dummy&quot; formatter for Wiki::Toolkit. Passes methods through to other Wiki::Toolkit formatters, depending on supplied metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit::Formatter::Multiple;
  use Wiki::Toolkit::Formatter::Pod;
  use Wiki::Toolkit::Formatter::UseMod;
  my $pod_fmtr = Wiki::Toolkit::Formatter::Pod-&gt;new(
      node_prefix =&gt; "wiki.cgi?node=",
  );
  my $usemod_fmtr = Wiki::Toolkit::Formatter::UseMod-&gt;new(
      node_prefix    =&gt; "wiki.cgi?node=",
      extended_links =&gt; 1,
      allowed_tags   =&gt; [ qw( p b i div br ) ],
  );
  my $formatter = Wiki::Toolkit::Formatter::Multiple-&gt;new(
      documentation =&gt; $pod_fmtr,
      discussion    =&gt; $usemod_fmtr,
      _DEFAULT      =&gt; $usemod_fmtr,
  );
  my $wiki = Wiki::Toolkit-&gt;new( store     =&gt; ...,
                                 formatter =&gt; $formatter );
  my $output = $wiki-&gt;format( "This is some discussion.",
                              { formatter =&gt; "discussion" } );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $formatter = Wiki::Toolkit::Formatter::Multiple-&gt;new(
      label_1  =&gt; Formatter1-&gt;new( ... ),
      label_2  =&gt; Formatter2-&gt;new( ... ),
      _DEFAULT =&gt; Wiki::Toolkit::Formatter::Default-&gt;new,
  );
    </pre> <p>You may supply as many formatter objects as you wish. They don't have to be of different classes; you may just wish to, for example, permit different HTML tags to be used on different types of pages.</p> <p>The &quot;labels&quot; supplied as the keys of the parameter hash should be unique. When you write a node, you should store a key-value pair in its metadata where the key is &quot;formatter&quot; and the value is the label of the formatter that should be used to render that node.</p> <p>The &quot;_DEFAULT&quot; label is special - it defines the formatter that will be used for any node that does not have a &quot;formatter&quot; stored in its metadata. The &quot;_DEFAULT&quot; formatter, if not supplied to &quot;-&gt;new&quot;, will default to the very basic Wiki::Toolkit::Formatter::Default.</p> </dd> 
<dt><b>format( </b><b>$raw</b><b>, \%metadata )</b></dt> 
<dd> <pre>    my $output = $formatter-&gt;format( &quot;Here is some text.&quot;, undef,
                                     { formatter =&gt; &quot;discussion&quot; } );
    </pre> <p>Uses the value of &quot;formatter&quot; given in the metadata to decide which of the formatter objects passed on instantiation to use, then uses it to format the provided rawwikitext.</p> <p>The &quot;undef&quot; second element of the parameter array in the example is there because when this is called from a Wiki::Toolkit object, the wiki object passes itself in as the second parameter.</p> </dd> 
<dt><b>find_internal_links( </b><b>$raw</b><b>, </b><b>$metadata</b><b> )</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit</p> <h2>AUTHOR</h2>
<p>Kake Pugh &lt;kake@earth.li&gt;</p> <h2>SUPPORT</h2>
<p>Bug reports, questions and feature requests should go to cgi-wiki-dev@earth.li</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-4 Kake Pugh.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
