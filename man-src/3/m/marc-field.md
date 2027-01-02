---
title: "MARC::Field(3)"
name: "marc-field"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-field/"
description: "MARC::Field – Perl extension for handling MARC fields"
---

<p>MARC::Field – Perl extension for handling MARC fields</p> <h2>SYNOPSIS</h2>
<pre><code>  use MARC::Field;
  # If your system uses wacky control field tags, add them
  MARC::Field-&gt;allow_controlfield_tags('FMT', 'LLE');
  my $field = MARC::Field-&gt;new( 245, '1', '0',
       'a' =&gt; 'Raccoons and ripe corn / ',
       'c' =&gt; 'Jim Arnosky.'
  );
  $field-&gt;add_subfields( "a", "1st ed." );</code></pre><h2>DESCRIPTION</h2>
<p>Defines MARC fields for use in the MARC::Record module. I suppose you could use them on their own, but that wouldn't be very interesting.</p> <h2>EXPORT</h2>
<p>None by default. Any errors are stored in $MARC::Field::ERROR, which $MARC::Record usually bubbles up to $MARC::Record::ERROR.</p> <h2>CLASS VARIABLES</h2>
<p><b>extra_controlfield_tags</b>: Some systems (notably Ex Libris's Aleph) throw extra control fields in their MARC (e.g., Aleph's MARC-XML tends to have a &quot;FMT&quot; control field). We keep a class-level hash to track to track them; it can be manipulated with &quot;allow_controlfield_tags&quot; and c&lt;disallow_controlfield_tags&gt;.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor, which will return a MARC::Field object. Typically you will pass in the tag number, indicator 1, indicator 2, and then a list of any subfield/data pairs. For example:</p>

<pre>  my $field = MARC::Field-&gt;new(
       245, '1', '0',
       'a' =&gt; 'Raccoons and ripe corn / ',
       'c' =&gt; 'Jim Arnosky.'
  );
</pre>
<p>Or if you want to add a control field (&lt; 010) that does not have indicators.</p>

<pre>  my $field = MARC::Field-&gt;new( '001', ' 14919759' );
</pre> <h3><b>tag()</b></h3>
<p>Returns the three digit tag for the field.</p> <h3>set_tag(tag)</h3>
<p>Changes the tag number of this field. Updates the control status accordingly. Will &quot;croak&quot; if an invalid value is passed in.</p> <h3>indicator(indno)</h3>
<p>Returns the specified indicator. Returns &quot;undef&quot; and logs a warning if field is a control field and thus doesn't have indicators. If the field is not a control field, croaks if the <i>indno</i> is not 1 or 2.</p> <h3>set_indicator($indno, $indval)</h3>
<p>Set the indicator position <i></i><i>$indno</i><i></i> to the value specified by <i></i><i>$indval</i><i></i>. Croaks if the indicator position, is invalid, the field is a control field and thus doesn't have indicators, or if the new indicator value is invalid.</p> <h3>allow_controlfield_tags($tag, $tag2, ...)</h3>
<p>Add $tags to class-level list of strings to consider valid control fields tags (in addition to 001 through 009). Tags must have three characters.</p> <h3>disallow_controlfield_tags($tag, $tag2, ...) =head2 disallow_controlfield_tags('*')</h3>
<p>Revoke the validity of a control field tag previously added with allow_controlfield_tags. As a special case, if you pass the string '*' it will clear out all previously-added tags.</p>
<p>NOTE that this will only deal with stuff added with allow_controlfield_tags; you can't disallow '001'.</p> <h3>is_valid_tag($tag) -- is the given tag valid?</h3>
<p>Generally called as a class method (e.g., MARC::Field-&gt;is_valid_tag('001'))</p> <h3>is_valid_indicator($indval) -- is the given indicator value valid?</h3>
<p>Generally called as a class method (e.g., MARC::Field-&gt;is_valid_indicator('4'))</p> <h3>is_controlfield_tag($tag) -- does the given tag denote a control field?</h3>
<p>Generally called as a class method (e.g., MARC::Field-&gt;is_controlfield_tag('001'))</p> <h3><b>is_control_field()</b></h3>
<p>Tells whether this field is one of the control tags from 001-009.</p> <h3>subfield(code)</h3>
<p>When called in a scalar context returns the text from the first subfield matching the subfield code.</p>

<pre>    my $subfield = $field-&gt;subfield( 'a' );
</pre>
<p>Or if you think there might be more than one you can get all of them by calling in a list context:</p>

<pre>    my @subfields = $field-&gt;subfield( 'a' );
</pre>
<p>If no matching subfields are found, &quot;undef&quot; is returned in a scalar context and an empty list in a list context.</p>
<p>If the tag is a control field, &quot;undef&quot; is returned and $MARC::Field::ERROR is set.</p> <h3><b>subfields()</b></h3>
<p>Returns all the subfields in the field. What's returned is a list of list refs, where the inner list is a subfield code and the subfield data.</p>
<p>For example, this might be the subfields from a 245 field:</p>

<pre>        (
          [ 'a', 'Perl in a nutshell :' ],
          [ 'b', 'A desktop quick reference.' ],
        )
</pre> <h3><b>data()</b></h3>
<p>Returns the data part of the field, if the tag number is less than 10.</p> <h3>add_subfields(code,text[,code,text ...])</h3>
<p>Adds subfields to the end of the subfield list.</p>

<pre>    $field-&gt;add_subfields( 'c' =&gt; '1985' );
</pre>
<p>Returns the number of subfields added, or &quot;undef&quot; if there was an error.</p> <h3><b>delete_subfield()</b></h3>
<p><b>delete_subfield()</b> allows you to remove subfields from a field:</p>

<pre>    # delete any subfield a in the field
    $field-&gt;delete_subfield(code =&gt; 'a');
    # delete any subfield a or u in the field
    $field-&gt;delete_subfield(code =&gt; ['a', 'u']);
    # delete any subfield code matching a compiled regular expression
    $field-&gt;delete_subfield(code =&gt; qr/[^a-z0-9]/);
</pre>
<p>If you want to only delete subfields at a particular position you can use the pos parameter:</p>

<pre>    # delete subfield u at the first position
    $field-&gt;delete_subfield(code =&gt; 'u', pos =&gt; 0);
    # delete subfield u at first or second position
    $field-&gt;delete_subfield(code =&gt; 'u', pos =&gt; [0,1]);
    # delete the second subfield, no matter what it is
    $field-&gt;delete_subfield(pos =&gt; 1);
</pre>
<p>You can specify a regex to for only deleting subfields that match:</p>

<pre>   # delete any subfield u that matches zombo.com
   $field-&gt;delete_subfield(code =&gt; 'u', match =&gt; qr/zombo.com/);
   # delete any subfield that matches quux
   $field-&gt;delete_subfield(match =&gt; qr/quux/);
</pre>
<p>You can also pass a single subfield label:</p>

<pre>  # delete all subfield u
  $field-&gt;delete_subfield('u');
</pre> <h3><b>delete_subfields()</b></h3>
<p>Delete all subfields with a given subfield code. This is here for backwards compatibility, you should use the more flexible <b>delete_subfield()</b>.</p> <h3><b>update()</b></h3>
<p>Allows you to change the values of the field. You can update indicators and subfields like this:</p>

<pre>  $field-&gt;update( ind2 =&gt; '4', a =&gt; 'The ballad of Abe Lincoln');
</pre>
<p>If you attempt to update a subfield which does not currently exist in the field, then a new subfield will be appended to the field. If you don't like this auto-vivification you must check for the existence of the subfield prior to update.</p>

<pre>  if ( $field-&gt;subfield( 'a' ) ) {
    $field-&gt;update( 'a' =&gt; 'Cryptonomicon' );
  }
</pre>
<p>If you want to update a field that has no indicators or subfields (000-009) just call <b>update()</b> with one argument, the string that you would like to set the field to.</p>

<pre>  $field = $record-&gt;field( '003' );
  $field-&gt;update('IMchF');
</pre>
<p>Note: when doing subfield updates be aware that &quot;update()&quot; will only update the first occurrence. If you need to do anything more complicated you will probably need to create a new field and use &quot;replace_with()&quot;.</p>
<p>Returns the number of items modified.</p> <h3><b>replace_with()</b></h3>
<p>Allows you to replace an existing field with a new one. You need to pass &quot;replace()&quot; a MARC::Field object to replace the existing field with. For example:</p>

<pre>  $field = $record-&gt;field('245');
  my $new_field = new MARC::Field('245','0','4','The ballad of Abe Lincoln.');
  $field-&gt;replace_with($new_field);
</pre>
<p>Doesn't return a meaningful or reliable value.</p> <h3>as_string( [$subfields] [, $delimiter] )</h3>
<p>Returns a string of all subfields run together. A space is added to the result between each subfield, unless the delimiter parameter is passed. The tag number and subfield character are not included.</p>
<p>Subfields appear in the output string in the order in which they occur in the field.</p>
<p>If $subfields is specified, then only those subfields will be included.</p>

<pre>  my $field = MARC::Field-&gt;new(
                245, '1', '0',
                        'a' =&gt; 'Abraham Lincoln',
                        'h' =&gt; '[videorecording] :',
                        'b' =&gt; 'preserving the union /',
                        'c' =&gt; 'A&amp;E Home Video.'
                );
  print $field-&gt;as_string( 'abh' ); # Only those three subfields
  # prints 'Abraham Lincoln [videorecording] : preserving the union /'.
  print $field-&gt;as_string( 'ab', '--' ); # Only those two subfields, with a delimiter
  # prints 'Abraham Lincoln--preserving the union /'.
</pre>
<p>Note that subfield h comes before subfield b in the output.</p> <h3><b>as_formatted()</b></h3>
<p>Returns a pretty string for printing in a MARC dump.</p> <h3><b>as_usmarc()</b></h3>
<p>Returns a string for putting into a USMARC file. It's really only useful for &quot;MARC::Record::as_usmarc()&quot;.</p> <h3><b>clone()</b></h3>
<p>Makes a copy of the field. Note that this is not just the same as saying</p>

<pre>    my $newfield = $field;
</pre>
<p>since that just makes a copy of the reference. To get a new object, you must</p>

<pre>    my $newfield = $field-&gt;clone;
</pre>
<p>Returns a MARC::Field record.</p> <h3><b>warnings()</b></h3>
<p>Returns the warnings that were created when the record was read. These are things like &quot;Invalid indicators converted to blanks&quot;.</p>
<p>The warnings are items that you might be interested in, or might not. It depends on how stringently you're checking data. If you're doing some grunt data analysis, you probably don't care.</p> <h2>SEE ALSO</h2>
<p>See the &quot;SEE ALSO&quot; section for MARC::Record.</p> <h2>TODO</h2>
<p>See the &quot;TODO&quot; section for MARC::Record.</p> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy@petdance.com&gt;&quot;</p>
