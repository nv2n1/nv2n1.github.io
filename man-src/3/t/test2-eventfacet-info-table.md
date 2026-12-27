---
title: "Test2::EventFacet::Info::Table(3)"
name: "test2-eventfacet-info-table"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-info-table/"
description: "Test2::EventFacet::Info::Table – Intermediary representation of a table."
---

<p>Test2::EventFacet::Info::Table – Intermediary representation of a table.</p> <h2>DESCRIPTION</h2>
<p>Intermediary representation of a table for use in specialized Test::API::Context methods which generate Test2::EventFacet::Info facets.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::EventFacet::Info::Table;
    use Test2::API qw/context/;
    sub my_tool {
        my $ctx = context();
        ...
        $ctx-&gt;fail(
            $name,
            "failure diag message",
            Test2::EventFacet::Info::Table-&gt;new(
                # Required
                rows =&gt; [['a', 'b'], ['c', 'd'], ...],
                # Strongly Recommended
                as_string =&gt; "... string to print when table cannot be rendered ...",
                # Optional
                header =&gt; ['col1', 'col2'],
                collapse =&gt; $bool,
                no_collapse =&gt; ['col1', ...],
            ),
        );
        ...
        $ctx-&gt;release;
    }
    my_tool();</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>$header_aref = $t-&gt;<b>header()</b></dt> 
 
<dt>$rows_aref = $t-&gt;<b>rows()</b></dt> 
 
<dt>$bool = $t-&gt;<b>collapse()</b></dt> 
 
<dt>$aref = $t-&gt;<b>no_collapse()</b></dt> 
<dd>The above are all directly tied to the table hashref structure described in Test2::EventFacet::Info.</dd> 
<dt>$str = $t-&gt;<b>as_string()</b></dt> 
<dd>This returns the string form of the table if it was set, otherwise it returns the string &quot;&lt;TABLE NOT DISPLAYED&gt;&quot;.</dd> 
<dt>$href = $t-&gt;<b>as_hash()</b></dt> 
<dd>This returns the data structure used for tables by Test2::EventFacet::Info.</dd> 
<dt>%args = $t-&gt;<b>info_args()</b></dt> 
<dd>This returns the arguments that should be used to construct the proper Test2::EventFacet::Info structure.  <pre>    return (table =&gt; $t-&gt;as_hash(), details =&gt; $t-&gt;as_string());
    </pre> </dd>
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
