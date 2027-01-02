---
title: "PPI::HTML(3)"
name: "ppi-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-html/"
description: "PPI::HTML – Generate syntax-hightlighted HTML for Perl using PPI"
---

<p>PPI::HTML – Generate syntax-hightlighted HTML for Perl using PPI</p> <h2>SYNOPSIS</h2>
<pre><code>  use PPI;
  use PPI::HTML;
  
  # Load your Perl file
  my $Document = PPI::Document-&gt;load( 'script.pl' );
  
  # Create a reusable syntax highlighter
  my $Highlight = PPI::HTML-&gt;new( line_numbers =&gt; 1 );
  
  # Spit out the HTML
  print $Highlight-&gt;html( $Document );</code></pre><h2>DESCRIPTION</h2>
<p>PPI::HTML converts Perl documents into syntax highlighted HTML pages.</p> <h2>HISTORY</h2>
<p>PPI::HTML is the successor to the now-redundant PPI::Format::HTML.</p>
<p>While early on it was thought that the same formatting code might be able to be used for a variety of different types of things (ANSI and HTML for example) later developments with the here-doc code and the need for independently written serializers meant that this idea had to be discarded.</p>
<p>In addition, the old module only made use of the Tokenizer, and had a pretty shit API to boot.</p> <h3>API Overview</h3>
<p>The new module is much cleaner. Simply create an object with the options you want, pass PPI::Document objects to the &quot;html&quot; method, and you get strings of HTML that you can do whatever you want with.</p> <h2>METHODS</h2> <h3>new %args</h3>
<p>The &quot;new&quot; constructor takes a simple set of key/value pairs to define the formatting options for the HTML.</p>
<dl> 
<dt>page</dt> 
<dd>Is the &quot;page&quot; option is enabled, the generator will wrap the generated HTML fragment in a basic but complete page.</dd> 
<dt>line_numbers</dt> 
<dd>At the present time, the only option available. If set to true, line numbers are added to the output.</dd> 
<dt>colors | colours</dt> 
<dd>For cases where you don't want to use an external stylesheet, you can provide &quot;colors&quot; as a hash reference where the keys are CSS classes (generally matching the token name) and the values are colours. <p>This allows basic colouring without the need for a whole stylesheet.</p> </dd> 
<dt>css</dt> 
<dd>The &quot;css&quot; option lets you provide a custom CSS::Tiny object containing any CSS you want to apply to the page (if you are using page mode). <p>If both the &quot;colors&quot; and &quot;css&quot; options are used, the colour CSS entries will overwrite anything contained in the CSS::Tiny object. The object will also be cloned if it to be modified, to prevent destroying any CSS objects passed in.</p> </dd>
</dl>
<p>Returns a new PPI::HTML object</p> <h3>css</h3>
<p>The &quot;css&quot; accessor returns the CSS::Tiny object originally provided to the constructor.</p> <h3>html $Document | $file | \$source</h3>
<p>The main method for the class, the &quot;html&quot; method takes a single PPI::Document object, or anything that can be turned into a PPI::Document via its &quot;new&quot; method, and returns a string of HTML formatted based on the arguments given to the &quot;PPI::HTML&quot; constructor.</p>
<p>Returns a string, or &quot;undef&quot; on error.</p> <h2>SUPPORT</h2>
<p>Bugs should always be submitted via the CPAN bug tracker</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=PPI-HTML&gt;</p>
<p>For other issues, contact the maintainer</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Funding provided by The Perl Foundation</p> <h2>SEE ALSO</h2>
<p>&lt;http://ali.as/&gt;, PPI</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2009 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
