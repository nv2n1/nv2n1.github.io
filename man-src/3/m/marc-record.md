---
title: "MARC::Record(3)"
name: "marc-record"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-record/"
description: "MARC::Record – Perl extension for handling MARC records"
---

<p>MARC::Record – Perl extension for handling MARC records</p> <h2>VERSION</h2>
<p>Version 2.0.7</p> <h2>DESCRIPTION</h2>
<p>Module for handling MARC records as objects. The file-handling stuff is in MARC::File::*.</p> <h2>ERROR HANDLING</h2>
<p>Any errors generated are stored in $MARC::Record::ERROR. Warnings are kept with the record and accessible in the &quot;warnings()&quot; method.</p> <h2>CONSTRUCTORS</h2> <h3><b>new()</b></h3>
<p>Base constructor for the class. It just returns a completely empty record. To get real data, you'll need to populate it with fields, or use one of the MARC::File::* modules to read from a file.</p> <h3>new_from_usmarc( $marcblob [, \&amp;filter_func($tagno,$tagdata)] )</h3>
<p>This is a wrapper around &quot;MARC::File::USMARC::decode()&quot; for compatibility with older versions of MARC::Record.</p>
<p>The &quot;wanted_func()&quot; is optional. See MARC::File::USMARC::decode for details.</p> <h2>COMMON FIELD RETRIEVAL METHODS</h2>
<p>Following are a number of convenience methods for commonly-retrieved data fields. Please note that they each return strings, not MARC::Field objects. They return empty strings if the appropriate field or subfield is not found. This is as opposed to the &quot;field()&quot;/&quot;subfield()&quot; methods which return &quot;undef&quot; if something's not found. My assumption is that these methods are used for quick &amp; dirty reports and you don't want to mess around with noting if something is undef.</p>
<p>Also note that no punctuation cleanup is done. If the 245a is &quot;Programming Perl / &quot;, then that's what you'll get back, rather than &quot;Programming Perl&quot;.</p> <h3><b>title()</b></h3>
<p>Returns the title from the 245 tag.</p> <h3><b>title_proper()</b></h3>
<p>Returns the title proper from the 245 tag, subfields a, n and p.</p> <h3><b>author()</b></h3>
<p>Returns the author from the 100, 110 or 111 tag.</p> <h3><b>edition()</b></h3>
<p>Returns the edition from the 250 tag, subfield a.</p> <h3><b>publication_date()</b></h3>
<p>Returns the publication date from the 260 tag, subfield c.</p> <h2>FIELD &amp; SUBFIELD ACCESS METHODS</h2> <h3><b>fields()</b></h3>
<p>Returns a list of all the fields in the record. The list contains a MARC::Field object for each field in the record.</p> <h3>field( <i>tagspec(s)</i> )</h3>
<p>Returns a list of tags that match the field specifier, or an empty list if nothing matched. In scalar context, returns the first matching tag, or undef if nothing matched.</p>
<p>The field specifier can be a simple number (i.e. &quot;245&quot;), or use the &quot;.&quot; notation of wildcarding (i.e. subject tags are &quot;6..&quot;).</p> <h3>subfield( $tag, $subfield )</h3>
<p>Shortcut method for getting just a subfield for a tag. These are equivalent:</p>

<pre>  my $title = $marc-&gt;field('245')-&gt;subfield(&quot;a&quot;);
  my $title = $marc-&gt;subfield('245',&quot;a&quot;);
</pre>
<p>If either the field or subfield can't be found, &quot;undef&quot; is returned.</p> <h3>append_fields( @fields )</h3>
<p>Appends the field specified by $field to the end of the record. @fields need to be MARC::Field objects.</p>

<pre>    my $field = MARC::Field-&gt;new('590','','','a' =&gt; 'My local note.');
    $record-&gt;append_fields($field);
</pre>
<p>Returns the number of fields appended.</p> <h3>insert_fields_before( $before_field, @new_fields )</h3>
<p>Inserts the field specified by $new_field before the field $before_field. Returns the number of fields inserted, or undef on failures. Both $before_field and all @new_fields need to be MARC::Field objects. If they are not an exception will be thrown.</p>

<pre>    my $before_field = $record-&gt;field('260');
    my $new_field = MARC::Field-&gt;new('250','','','a' =&gt; '2nd ed.');
    $record-&gt;insert_fields_before($before_field,$new_field);
</pre> <h3>insert_fields_after( $after_field, @new_fields )</h3>
<p>Identical to &quot;insert_fields_before()&quot;, but fields are added after $after_field. Remember, $after_field and any new fields must be valid MARC::Field objects or else an exception will be thrown.</p> <h3>insert_fields_ordered( @new_fields )</h3>
<p>Will insert fields in strictly numerical order. So a 008 will be filed after a 001 field. See &quot;insert_grouped_field()&quot; for an additional ordering.</p> <h3>insert_grouped_field( $field )</h3>
<p>Will insert the specified MARC::Field object into the record in grouped order and return true (1) on success, and false (undef) on failure.</p>

<pre>    my $field = MARC::Field-&gt;new( '510', 'Indexed by Google.' );
    $record-&gt;insert_grouped_field( $field );
</pre>
<p>For example, if a '650' field is inserted with &quot;insert_grouped_field()&quot; it will be inserted at the end of the 6XX group of tags. After discussion most people wanted the ability to add a new field to the end of the hundred group where it belonged. The reason is that according to the MARC format, fields within a record are supposed to be grouped by block (hundred groups). This means that fields may not necessarily be in tag order.</p> <h3>delete_fields( $field )</h3>
<p>Deletes a given list of MARC::Field objects from the the record.</p>

<pre>    # delete all note fields
    my @notes = $record-&gt;field('5..');
    $record-&gt;delete_fields(@notes);
</pre>
<p><b>delete_fields()</b> will return the number of fields that were deleted.</p> <h3><b>delete_field()</b></h3>
<p>Same thing as <b>delete_fields()</b> but only expects a single MARC::Field to be passed in. Mainly here for backwards compatibility.</p> <h3><b>as_usmarc()</b></h3>
<p>This is a wrapper around &quot;MARC::File::USMARC::encode()&quot; for compatibility with older versions of MARC::Record.</p> <h3><b>as_formatted()</b></h3>
<p>Returns a pretty string for printing in a MARC dump.</p> <h3><b>leader()</b></h3>
<p>Returns the leader for the record. Sets the leader if <i>text</i> is defined. No error checking is done on the validity of the leader.</p> <h3><b>encoding()</b></h3>
<p>A method for getting/setting the encoding for a record. The encoding for a record is determined by position 09 in the leader, which is blank for MARC-8 encoding, and 'a' for UCS/Unicode. <b>encoding()</b> will return a string, either 'MARC-8' or 'UTF-8' appropriately.</p>
<p>If you want to set the encoding for a MARC::Record object you can use the string values:</p>

<pre>    $record-&gt;encoding( 'UTF-8' );
</pre>
<p>NOTE: MARC::Record objects created from scratch have an a default encoding of MARC-8, which has been the standard for years...but many online catlogs and record vendors are migrating to UTF-8.</p>
<p>WARNING: you should be sure your record really does contain valid UTF-8 data when you manually set the encoding.</p> <h3>set_leader_lengths( $reclen, $baseaddr )</h3>
<p>Internal function for updating the leader's length and base address.</p> <h3><b>clone()</b></h3>
<p>The &quot;clone()&quot; method makes a copy of an existing MARC record and returns the new version. Note that you cannot just say:</p>

<pre>    my $newmarc = $oldmarc;
</pre>
<p>This just makes a copy of the reference, not a new object. You must use the &quot;clone()&quot; method like so:</p>

<pre>    my $newmarc = $oldmarc-&gt;clone;
</pre>
<p>You can also specify field specs to filter down only a certain subset of fields. For instance, if you only wanted the title and ISBN tags from a record, you could do this:</p>

<pre>    my $small_marc = $marc-&gt;clone( 245, '020' );
</pre>
<p>The order of the fields is preserved as it was in the original record.</p> <h3><b>warnings()</b></h3>
<p>Returns the warnings (as a list) that were created when the record was read. These are things like &quot;Invalid indicators converted to blanks&quot;.</p>

<pre>    my @warnings = $record-&gt;warnings();
</pre>
<p>The warnings are items that you might be interested in, or might not. It depends on how stringently you're checking data. If you're doing some grunt data analysis, you probably don't care.</p>
<p>A side effect of calling <b>warnings()</b> is that the warning buffer will be cleared.</p> <h3><b>add_fields()</b></h3>
<p>&quot;add_fields()&quot; is now deprecated, and users are encouraged to use &quot;append_fields()&quot;, &quot;insert_fields_after()&quot;, and &quot;insert_fields_before()&quot; since they do what you want probably. It is still here though, for backwards compatibility.</p>
<p>&quot;add_fields()&quot; adds MARC::Field objects to the end of the list. Returns the number of fields added, or &quot;undef&quot; if there was an error.</p>
<p>There are three ways of calling &quot;add_fields()&quot; to add data to the record.</p>
<dl> 
<dt>1 Create a MARC::Field object and add it</dt> 
<dd> <pre>  my $author = MARC::Field-&gt;new(
                100, &quot;1&quot;, &quot; &quot;, a =&gt; &quot;Arnosky, Jim.&quot;
                );
  $marc-&gt;add_fields( $author );
    </pre> </dd> 
<dt>2 Add the data fields directly, and let &quot;add_fields()&quot; take care of the objectifying.</dt> 
<dd> <pre>  $marc-&gt;add_fields(
        245, &quot;1&quot;, &quot;0&quot;,
                a =&gt; &quot;Raccoons and ripe corn /&quot;,
                c =&gt; &quot;Jim Arnosky.&quot;,
                );
    </pre> </dd> 
<dt>3 Same as #2 above, but pass multiple fields of data in anonymous lists</dt> 
<dd> <pre>  $marc-&gt;add_fields(
        [ 250, &quot; &quot;, &quot; &quot;, a =&gt; &quot;1st ed.&quot; ],
        [ 650, &quot;1&quot;, &quot; &quot;, a =&gt; &quot;Raccoons.&quot; ],
        );
    </pre> </dd>
</dl> <h2>DESIGN NOTES</h2>
<p>A brief discussion of why MARC::Record is done the way it is:</p>
<ul> <li>It's built for quick prototyping <p>One of the areas Perl excels is in allowing the programmer to create easy solutions quickly. MARC::Record is designed along those same lines. You want a program to dump all the 6XX tags in a file? MARC::Record is your friend.</p> </li> <li>It's built for extensibility <p>Currently, I'm using MARC::Record for analyzing bibliographic data, but who knows what might happen in the future? MARC::Record needs to be just as adept at authority data, too.</p> </li> <li>It's designed around accessor methods <p>I use method calls everywhere, and I expect calling programs to do the same, rather than accessing internal data directly. If you access an object's hash fields on your own, future releases may break your code.</p> </li> <li>It's not built for speed <p>One of the tradeoffs in using accessor methods is some overhead in the method calls. Is this slow? I don't know, I haven't measured. I would suggest that if you're a cycle junkie that you use Benchmark.pm to check to see where your bottlenecks are, and then decide if MARC::Record is for you.</p> </li>
</ul> <h2>RELATED MODULES</h2>
<p>MARC::Field, MARC::Batch, MARC::File::XML, MARC::Charset, MARC::Lint</p> <h2>SEE ALSO</h2>
<ul> <li>perl4lib (&lt;http://perl4lib.perl.org/&gt;) <p>A mailing list devoted to the use of Perl in libraries.</p> </li> <li>Library Of Congress MARC pages (&lt;http://www.loc.gov/marc/&gt;) <p>The definitive source for all things MARC.</p> </li> <li><i>Understanding MARC Bibliographic</i> (&lt;http://lcweb.loc.gov/marc/umb/&gt;) <p>Online version of the free booklet. An excellent overview of the MARC format. Essential.</p> </li> <li>Tag Of The Month (&lt;http://www.follettsoftware.com/sub/tag_of_the_month/&gt;) <p>Follett Software Company's (&lt;http://www.fsc.follett.com/&gt;) monthly discussion of various MARC tags.</p> </li>
</ul> <h2>TODO</h2>
<ul> <li>Incorporate MARC.pm in the distribution. <p>Combine MARC.pm and MARC::* into one distribution.</p> </li> <li>Podify MARC.pm</li> <li>Allow regexes across the entire tag <p>Imagine something like this:</p>  <pre>  my @sears_headings = $marc-&gt;tag_grep( qr/Sears/ );
    </pre> <p>(from Mike O'Regan)</p> </li> <li>Insert a field in an arbitrary place in the record</li> <li>Modifying an existing field</li>
</ul> <h2>BUGS, WISHES AND CORRESPONDENCE</h2>
<p>Please feel free to email me at &quot;&lt;mrylander@gmail.com&gt;&quot;. I'm glad to help as best I can, and I'm always interested in bugs, suggestions and patches.</p>
<p>An excellent place to look for information, and get quick help, is from the perl4lib mailing list. See &lt;http://perl4lib.perl.org&gt; for more information about this list, and other helpful MARC information.</p>
<p>The MARC::Record development team uses the RT bug tracking system at &lt;http://rt.cpan.org&gt;. If your email is about a bug or suggestion, please report it through the RT system. This is a huge help for the team, and you'll be notified of progress as things get fixed or updated. If you prefer not to use the website, you can send your bug to &quot;&lt;bug-MARC-Record@rt.cpan.org&gt;&quot;</p> <h2>IDEAS</h2>
<p>Ideas are things that have been considered, but nobody's actually asked for.</p>
<dl> 
<dt>•</dt> 
<dd>Create multiple output formats. <p>These could be ASCII or MarcMaker.</p> </dd>
</dl> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHORS</h2>
<ul> <li>Andy Lester</li> <li>Mike O'Regan</li> <li>Ed Summers</li> <li>Mike Rylander</li> <li>Galen Charlton</li>
</ul>
