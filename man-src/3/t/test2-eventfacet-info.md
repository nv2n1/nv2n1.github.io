---
title: "Test2::EventFacet::Info(3)"
name: "test2-eventfacet-info"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-info/"
description: "Test2::EventFacet::Info – Facet for information a developer might care about."
---

<p>Test2::EventFacet::Info – Facet for information a developer might care about.</p> <h2>DESCRIPTION</h2>
<p>This facet represents messages intended for humans that will help them either understand a result, or diagnose a failure.</p> <h2>NOTES</h2>
<p>This facet appears in a list instead of being a single item.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string_or_structure = $info-&gt;{details}</dt> 
 
<dt>$string_or_structure = $info-&gt;<b>details()</b></dt> 
<dd>Human readable string or data structure, this is the information to display. Formatters are free to render the structures however they please. This may contain a blessed object. <p>If the &quot;table&quot; attribute (see below) is set then a renderer may choose to display the table instead of the details.</p> </dd> 
<dt>$structure = $info-&gt;{table}</dt> 
 
<dt>$structure = $info-&gt;<b>table()</b></dt> 
<dd>If the data the &quot;info&quot; facet needs to convey can be represented as a table then the data may be placed in this attribute in a more raw form for better display. The data must also be represented in the &quot;details&quot; attribute for renderers which do not support rendering tables directly. <p>The table structure:</p>  <pre>    my %table = {
        header =&gt; [ 'column 1 header', 'column 2 header', ... ], # Optional
        rows =&gt; [
            ['row 1 column 1', 'row 1, column 2', ... ],
            ['row 2 column 1', 'row 2, column 2', ... ],
            ...
        ],
        # Allow the renderer to hide empty columns when true, Optional
        collapse =&gt; $BOOL,
        # List by name or number columns that should never be collapsed
        no_collapse =&gt; \@LIST,
    }
    </pre> </dd> 
<dt>$short_string = $info-&gt;{tag}</dt> 
 
<dt>$short_string = $info-&gt;<b>tag()</b></dt> 
<dd>Short tag to categorize the info. This is usually 10 characters or less, formatters may truncate longer tags.</dd> 
<dt>$bool = $info-&gt;{debug}</dt> 
 
<dt>$bool = $info-&gt;<b>debug()</b></dt> 
<dd>Set this to true if the message is critical, or explains a failure. This is info that should be displayed by formatters even in less-verbose modes. <p>When false the information is not considered critical and may not be rendered in less-verbose modes.</p> </dd> 
<dt>$bool = $info-&gt;{important}</dt> 
 
<dt>$bool = $info-&gt;important</dt> 
<dd>This should be set for non debug messages that are still important enough to show when a formatter is in quiet mode. A formatter should send these to STDOUT not STDERR, but should show them even in non-verbose mode.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
