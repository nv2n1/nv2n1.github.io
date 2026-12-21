---
title: "HTML::Formatter(3)"
name: "html-formatter"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formatter/"
description: "HTML::Formatter – Base class for HTML formatters"
---

<p>HTML::Formatter – Base class for HTML formatters</p> <h2>VERSION</h2>
<p>version 2.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::FormatSomething;
  my $infile  = "whatever.html";
  my $outfile = "whatever.file";
  open OUT, "&gt;$outfile"
   or die "Can't write-open $outfile: $!\n";
  print OUT HTML::FormatSomething-&gt;format_file(
    $infile,
      'option1' =&gt; 'value1',
      'option2' =&gt; 'value2',
      ...
  );
  close(OUT);</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Formatter is a base class for classes that take HTML and format it to some output format. When you take an object of such a base class and call &quot;$formatter-&quot;format( $tree )&gt; with an HTML::TreeBuilder (or HTML::Element) object, they return the appropriately formatted string for the input HTML.</p>
<p>HTML formatters are able to format a HTML syntax tree into various printable formats. Different formatters produce output for different output media. Common for all formatters are that they will return the formatted output when the <b>format()</b> method is called. The <b>format()</b> method takes a HTML::Element object (usually the HTML::TreeBuilder root object) as parameter.</p>
<p>The distribution name has been changed to &quot;HTML-Formatter&quot; as detailed in &quot;DISTRIBUTION NAME&quot;</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $formatter = FormatterClass-&gt;new(
        option1 =&gt; value1, option2 =&gt; value2, ...
    );
</pre>
<p>This creates a new formatter object with the given options.</p> <h3>format_file</h3> <h3>format_from_file</h3>
<pre>    $string = FormatterClass-&gt;format_file(
        $html_source,
        option1 =&gt; value1, option2 =&gt; value2, ...
        );
</pre>
<p>Return a string consisting of the result of using the given class to format the given HTML file according to the given (optional) options. Internally it calls &quot;SomeClass-&gt;new( ... )-&gt;format( ... )&quot; on a new HTML::TreeBuilder object based on the given HTML file.</p> <h3>format_string</h3> <h3>format_from_string</h3>
<pre>    $string = FormatterClass-&gt;format_string(
        $html_source,
        option1 =&gt; value1, option2 =&gt; value2, ...
        );
</pre>
<p>Return a string consisting of the result of using the given class to format the given HTML source according to the given (optional) options. Internally it calls &quot;SomeClass-&gt;new( ... )-&gt;format( ... )&quot; on a new HTML::TreeBuilder object based on the given source.</p> <h3>format</h3>
<pre>    my $render_string = $formatter-&gt;format( $html_tree_object );
</pre>
<p>This renders the given HTML object according to the options set for $formatter.</p>
<p>After you've used a particular formatter object to format a particular HTML tree object, you probably should not use either again.</p> <h2>DISTRIBUTION NAME</h2>
<p>This module was originally named &quot;HTML-Format&quot; despite not containing a &quot;HTML::Format&quot; module within it. As rules on naming have been taken more seriously, and the PAUSE &lt;https://pause.perl.org/&gt; toolchain adapted so that getting the distribution indexed was more difficult, it became obvious that I should rename the distribution to &quot;HTML-Formatter&quot; matching the base HTML::Formatter module.</p>
<p>As of release 2.13 this is released as the &quot;HTML-Formatter&quot; distribution with corresponding changes to the git repository name and associated items.</p>
<p>Due to the way that the module is put together this should have no effect on code using the module. The only issues will be where the distribution name was used within dependancies.</p> <h2>SEE ALSO</h2>
<p>The three specific formatters:-</p>
<dl> 
<dt>HTML::FormatText</dt> 
<dd>Format HTML into plain text</dd> 
<dt>HTML::FormatPS</dt> 
<dd>Format HTML into postscript</dd> 
<dt>HTML::FormatRTF</dt> 
<dd>Format HTML into Rich Text Format</dd>
</dl>
<p>Also the HTML manipulation libraries used - HTML::TreeBuilder, HTML::Element and HTML::Tree</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=HTML-Formatter&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/nigelm/html-formatter&gt;</p>

<pre>  git clone https://github.com/nigelm/html-formatter.git
</pre> <h2>AUTHORS</h2>
<ul> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>Sean M Burke &lt;sburke@cpan.org&gt;</li> <li>Gisle Aas &lt;gisle@ActiveState.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Nigel Metheringham, 2002-2005 Sean M Burke, 1999-2002 Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
