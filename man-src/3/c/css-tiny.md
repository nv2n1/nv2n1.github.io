---
title: "CSS::Tiny(3)"
name: "css-tiny"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-tiny/"
description: "CSS::Tiny – Read/Write .css files with as little code as possible"
---

<p>CSS::Tiny – Read/Write .css files with as little code as possible</p> <h2>SYNOPSIS</h2>
<pre><code>    # In your .css file
    H1 { color: blue }
    H2 { color: red; font-family: Arial }
    .this, .that { color: yellow }
    
    # In your program
    use CSS::Tiny;
    
    # Create a CSS stylesheet
    my $CSS = CSS::Tiny-&gt;new();
    
    # Open a CSS stylesheet
    $CSS = CSS::Tiny-&gt;read( 'style.css' );
    
    # Reading properties
    my $header_color = $CSS-&gt;{H1}-&gt;{color};
    my $header2_hashref = $CSS-&gt;{H2};
    my $this_color = $CSS-&gt;{'.this'}-&gt;{color};
    my $that_color = $CSS-&gt;{'.that'}-&gt;{color};
    
    # Changing styles and properties
    $CSS-&gt;{'.newstyle'} = { color =&gt; '#FFFFFF' }; # Add a style
    $CSS-&gt;{H1}-&gt;{color} = 'black';                # Change a property
    delete $CSS-&gt;{H2};                            # Delete a style
    
    # Save a CSS stylesheet
    $CSS-&gt;write( 'style.css' );
    
    # Get the CSS as a &lt;style&gt;...&lt;/style&gt; tag
    $CSS-&gt;html;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CSS::Tiny&quot; is a perl class to read and write .css stylesheets with as little code as possible, reducing load time and memory overhead. CSS.pm requires about 2.6 meg or ram to load, which is a large amount of overhead if you only want to do trivial things. Memory usage is normally scoffed at in Perl, but in my opinion should be at least kept in mind.</p>
<p>This module is primarily for reading and writing simple files, and anything we write shouldn't need to have documentation/comments. If you need something with more power, move up to CSS.pm. With the increasing complexity of CSS, this is becoming more common, but many situations can still live with simple CSS files.</p> <h3>CSS Feature Support</h3>
<p>&quot;CSS::Tiny&quot; supports grouped styles of the form &quot;this, that { color: blue }&quot; correctly when reading, ungrouping them into the hash structure. However, it will not restore the grouping should you write the file back out. In this case, an entry in the original file of the form</p>

<pre>    H1, H2 { color: blue }
</pre>
<p>would become</p>

<pre>    H1 { color: blue }
    H2 { color: blue }
</pre>
<p>&quot;CSS::Tiny&quot; handles nested styles of the form &quot;P EM { color: red }&quot; in reads and writes correctly, making the property available in the form</p>

<pre>    $CSS-&gt;{'P EM'}-&gt;{color}
</pre>
<p>&quot;CSS::Tiny&quot; ignores comments of the form &quot;/* comment */&quot; on read correctly, however these comments will not be written back out to the file.</p> <h2>CSS FILE SYNTAX</h2>
<p>Files are written in a relatively human-orientated form, as follows:</p>

<pre>    H1 {
        color: blue;
    }
    .this {
        color: red;
        font-size: 10px;
    }
    P EM {
        color: yellow;
    }
</pre>
<p>When reading and writing, all property descriptors, for example &quot;color&quot; and &quot;font-size&quot; in the example above, are converted to lower case. As an example, take the following CSS.</p>

<pre>    P {
        Font-Family: Verdana;
    }
</pre>
<p>To get the value 'Verdana' from the object $CSS, you should reference the key &quot;$CSS-&gt;{P}-&gt;{font-family}&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor &quot;new&quot; creates and returns an empty &quot;CSS::Tiny&quot; object.</p> <h3>read $filename</h3>
<p>The &quot;read&quot; constructor reads a CSS stylesheet, and returns a new &quot;CSS::Tiny&quot; object containing the properties in the file.</p>
<p>Returns the object on success, or &quot;undef&quot; on error.</p> <h3>read_string $string</h3>
<p>The &quot;read_string&quot; constructor reads a CSS stylesheet from a string.</p>
<p>Returns the object on success, or &quot;undef&quot; on error.</p> <h3>clone</h3>
<p>The &quot;clone&quot; method creates an identical copy of an existing &quot;CSS::Tiny&quot; object.</p> <h3>write_string</h3>
<p>Generates the stylesheet for the object and returns it as a string.</p> <h3>write</h3>
<p>The &quot;write $filename&quot; generates the stylesheet for the properties, and writes it to disk. Returns true on success. Returns &quot;undef&quot; on error.</p> <h3>html</h3>
<p>The &quot;html&quot; method generates the CSS, but wrapped in a &quot;style&quot; HTML tag, so that it can be dropped directly onto a HTML page.</p> <h3>xhtml</h3>
<p>The &quot;html&quot; method generates the CSS, but wrapped in a &quot;style&quot; XHTML tag, so that it can be dropped directly onto an XHTML page.</p> <h3>errstr</h3>
<p>When an error occurs, you can retrieve the error message either from the $CSS::Tiny::errstr variable, or using the &quot;errstr&quot; method.</p> <h2>CAVEATS</h2> <h3>CSS Rule Order</h3>
<p>While the order of rules in CSS is important, this is one of the features that is sacrificed to keep things small and dependency-free. If you need to preserve order yourself, we recommend that you upgrade to the more powerful CSS module.</p>
<p>If this is not possible in your case, alternatively it can be done with the help of another module such as Tie::IxHash:</p>

<pre>    my $css = CSS::Tiny-&gt;new;
    tie %$css, 'Tie::IxHash';
    $css-&gt;read('style.css');
</pre>
<p>Note: You will also need to remember to add the additional dependency to your code or module in this case.</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CSS-Tiny&gt;</p>
<p>For other issues, or commercial enhancement or support, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>CSS, &lt;http://www.w3.org/TR/REC-CSS1&gt;, Config::Tiny, &lt;http://ali.as/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002 - 2010 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
