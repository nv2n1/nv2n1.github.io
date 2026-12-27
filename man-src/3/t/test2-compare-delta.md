---
title: "Test2::Compare::Delta(3)"
name: "test2-compare-delta"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-delta/"
description: "Test2::Compare::Delta – Representation of differences between nested data structures."
---

<p>Test2::Compare::Delta – Representation of differences between nested data structures.</p> <h2>DESCRIPTION</h2>
<p>This is used by Test2::Compare. When data structures are compared a delta will be returned. Deltas are a tree data structure that represent all the differences between two other data structures.</p> <h2>METHODS</h2> <h3>CLASS METHODS</h3>
<dl> 
<dt>$class-&gt;add_column($NAME =&gt; sub { ... })</dt> 
 
<dt>$class-&gt;add_column($NAME, %PARAMS)</dt> 
<dd>This can be used to add columns to the table that it produced when a comparison fails. The first argument should always be the column name, which must be unique. <p>The first form simply takes a coderef that produces the value that should be displayed in the column for any given delta. The arguments passed into the sub are the delta, and the row ID.</p>  <pre>    Test2::Compare::Delta-&gt;add_column(
        Foo =&gt; sub {
            my ($delta, $id) = @_;
            return $delta-&gt;... ? 'foo' : 'bar'
        },
    );
    </pre> <p>The second form allows you some extra options. The 'value' key is required, and must be a coderef. All other keys are optional.</p>  <pre>    Test2::Compare::Delta-&gt;add_column(
        'Foo',    # column name
        value =&gt; sub { ... },    # how to get the cell value
        alias       =&gt; 'FOO',    # Display name (used in table header)
        no_collapse =&gt; $bool,    # Show column even if it has no values?
    );
    </pre> </dd> 
<dt>$bool = $class-&gt;remove_column($NAME)</dt> 
<dd>This will remove the specified column. This will return true if the column existed and was removed. This will return false if the column did not exist. No exceptions are thrown. If a missing column is a problem then you need to check the return yourself.</dd> 
<dt>$class-&gt;set_column_alias($NAME, $ALIAS)</dt> 
<dd>This can be used to change the table header, overriding the default column names with new ones.</dd>
</dl> <h3>ATTRIBUTES</h3>
<dl> 
<dt>$bool = $delta-&gt;verified</dt> 
 
<dt>$delta-&gt;set_verified($bool)</dt> 
<dd>This will be true if the delta itself matched, if the delta matched then the problem is in the delta's children, not the delta itself.</dd> 
<dt>$aref = $delta-&gt;id</dt> 
 
<dt>$delta-&gt;set_id([$type, $name])</dt> 
<dd>ID for the delta, used to produce the path into the data structure. An example is &quot;['HASH' =&gt; 'foo']&quot; which means the delta is in the path &quot;...-&gt;{'foo'}&quot;. Valid types are &quot;HASH&quot;, &quot;ARRAY&quot;, &quot;SCALAR&quot;, &quot;META&quot;, and &quot;METHOD&quot;.</dd> 
<dt>$val = $delta-&gt;got</dt> 
 
<dt>$delta-&gt;set_got($val)</dt> 
<dd>Deltas are produced by comparing a received data structure 'got' against a check data structure 'check'. The 'got' attribute contains the value that was received for comparison.</dd> 
<dt>$check = $delta-&gt;chk</dt> 
 
<dt>$check = $delta-&gt;check</dt> 
 
<dt>$delta-&gt;set_chk($check)</dt> 
 
<dt>$delta-&gt;set_check($check)</dt> 
<dd>Deltas are produced by comparing a received data structure 'got' against a check data structure 'check'. The 'check' attribute contains the value that was expected in the comparison. <p>&quot;check&quot; and &quot;chk&quot; are aliases for the same attribute.</p> </dd> 
<dt>$aref = $delta-&gt;children</dt> 
 
<dt>$delta-&gt;set_children([$delta1, $delta2, ...])</dt> 
<dd>A Delta may have child deltas. If it does then this is an arrayref with those children.</dd> 
<dt>$dne = $delta-&gt;dne</dt> 
 
<dt>$delta-&gt;set_dne($dne)</dt> 
<dd>Sometimes a comparison results in one side or the other not existing at all, in which case this is set to the name of the attribute that does not exist. This can be set to 'got' or 'check'.</dd> 
<dt>$e = $delta-&gt;exception</dt> 
 
<dt>$delta-&gt;set_exception($e)</dt> 
<dd>This will be set to the exception in cases where the comparison failed due to an exception being thrown.</dd>
</dl> <h3>OTHER</h3>
<dl> 
<dt>$string = $delta-&gt;render_got</dt> 
<dd>Renders the string that should be used in a table to represent the received value in a comparison.</dd> 
<dt>$string = $delta-&gt;render_check</dt> 
<dd>Renders the string that should be used in a table to represent the expected value in a comparison.</dd> 
<dt>$bool = $delta-&gt;should_show</dt> 
<dd>This will return true if the delta should be shown in the table. This is normally true for any unverified delta. This will also be true for deltas that contain extra useful debug information.</dd> 
<dt>$aref = $delta-&gt;filter_visible</dt> 
<dd>This will produce an arrayref of &quot;[ $path =&gt; $delta ]&quot; for all deltas that should be displayed in the table.</dd> 
<dt>$aref = $delta-&gt;table_header</dt> 
<dd>This returns an array ref of the headers for the table.</dd> 
<dt>$string = $delta-&gt;table_op</dt> 
<dd>This returns the operator that should be shown in the table.</dd> 
<dt>$string = $delta-&gt;table_check_lines</dt> 
<dd>This returns the defined lines (extra debug info) that should be displayed.</dd> 
<dt>$string = $delta-&gt;table_got_lines</dt> 
<dd>This returns the generated lines (extra debug info) that should be displayed.</dd> 
<dt>$aref = $delta-&gt;table_rows</dt> 
<dd>This returns an arrayref of table rows, each row is itself an arrayref.</dd> 
<dt>@table_lines = $delta-&gt;table</dt> 
<dd>Returns all the lines of the table that should be displayed.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
