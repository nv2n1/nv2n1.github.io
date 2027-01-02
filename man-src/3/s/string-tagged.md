---
title: "String::Tagged(3)"
name: "string-tagged"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-tagged/"
description: "\"String::Tagged\" – string buffers with value tags on extents"
---

<p>&quot;String::Tagged&quot; – string buffers with value tags on extents</p> <h2>SYNOPSIS</h2>
<pre><code>   use String::Tagged;
   my $st = String::Tagged-&gt;new( "An important message" );
   $st-&gt;apply_tag( 3, 9, bold =&gt; 1 );
   $st-&gt;iter_substr_nooverlap(
      sub {
         my ( $substring, %tags ) = @_;
         print $tags{bold} ? "&lt;b&gt;$substring&lt;/b&gt;"
                           : $substring;
      }
   );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements an object class, instances of which store a (mutable) string buffer that supports tags. A tag is a name/value pair that applies to some extent of the underlying string.</p>
<p>The types of tag names ought to be strings, or at least values that are well-behaved as strings, as the names will often be used as the keys in hashes or applied to the &quot;eq&quot; operator.</p>
<p>The types of tag values are not restricted - any scalar will do. This could be a simple integer or string, ARRAY or HASH reference, or even a CODE reference containing an event handler of some kind.</p>
<p>Tags may be arbitrarily overlapped. Any given offset within the string has in effect, a set of uniquely named tags. Tags of different names are independent. For tags of the same name, only the latest, shortest tag takes effect.</p>
<p>For example, consider a string with three tags represented here:</p>

<pre>   Here is my string with tags
   [-------------------------]  foo =&gt; 1
           [-------]            foo =&gt; 2
        [---]                   bar =&gt; 3
</pre>
<p>Every character in this string has a tag named &quot;foo&quot;. The value of this tag is 2 for the words &quot;my&quot; and &quot;string&quot; and the space inbetween, and 1 elsewhere. Additionally, the words &quot;is&quot; and &quot;my&quot; and the space between them also have the tag &quot;bar&quot; with a value 3.</p>
<p>Since &quot;String::Tagged&quot; does not understand the significance of the tag values it therefore cannot detect if two neighbouring tags really contain the same semantic idea. Consider the following string:</p>

<pre>   A string with words
   [-------]            type =&gt; &quot;message&quot;
            [--------]  type =&gt; &quot;message&quot;
</pre>
<p>This string contains two tags. &quot;String::Tagged&quot; will treat this as two different tag values as far as &quot;iter_tags_nooverlap&quot; is concerned, even though &quot;get_tag_at&quot; yields the same value for the &quot;type&quot; tag at any position in the string. The &quot;merge_tags&quot; method may be used to merge tag extents of tags that should be considered as equal.</p> <h2>NAMING</h2>
<p>I spent a lot of time considering the name for this module. It seems that a number of people across a number of languages all created similar functionality, though named very differently. For the benefit of keyword-based search tools and similar, here's a list of some other names this sort of object might be known by:</p>
<ul> <li>Extents</li> <li>Overlays</li> <li>Attribute or attributed strings</li> <li>Markup</li> <li>Out-of-band data</li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $st = String::Tagged-&gt;new( $str );
</pre>
<p>Returns a new instance of a &quot;String::Tagged&quot; object. It will contain no tags. If the optional $str argument is supplied, the string buffer will be initialised from this value.</p>
<p>If $str is a &quot;String::Tagged&quot; object then it will be cloned, as if calling the &quot;clone&quot; method on it.</p> <h3>new_tagged</h3>
<pre>   $st = String::Tagged-&gt;new_tagged( $str, %tags );
</pre>
<p>Shortcut for creating a new &quot;String::Tagged&quot; object with the given tags applied to the entire length. The tags will not be anchored at either end.</p> <h3>clone (class)</h3>
<pre>   $new = String::Tagged-&gt;clone( $orig, %opts );
</pre>
<p>Returns a new instance of &quot;String::Tagged&quot; made by cloning the original, subject to the options provided. The returned instance will be in the requested class, which need not match the class of the original.</p>
<p>The following options are recognised:</p>
<dl> 
<dt>only_tags =&gt; ARRAY</dt> 
<dd>If present, gives an ARRAY reference containing tag names. Only those tags named here will be copied; others will be ignored.</dd> 
<dt>except_tags =&gt; ARRAY</dt> 
<dd>If present, gives an ARRAY reference containing tag names. All tags will be copied except those named here.</dd> 
<dt>convert_tags =&gt; HASH</dt> 
<dd>If present, gives a HASH reference containing tag conversion functions. For any tags in the original to be copied whose names appear in the hash, the name and value are passed into the corresponding function, which should return an even-sized key/value list giving a tag, or a list of tags, to apply to the new clone.  <pre>   my @new_tags = $convert_tags-&gt;{$orig_name}-&gt;( $orig_name, $orig_value );
   # Where @new_tags is ( $new_name, $new_value, $new_name_2, $new_value_2, ... );
    </pre> <p>As a further convenience, if the value for a given tag name is a plain string instead of a code reference, it gives the new name for the tag, and will be applied with its existing value.</p> <p>If &quot;only_tags&quot; is being used too, then the source names of any tags to be converted must also be listed there, or they will not be copied.</p> </dd> 
<dt>start =&gt; INT</dt> 
<dd><i>Since version 0.22.</i> <p>Start at the given position; defaults to 0.</p> </dd> 
<dt>end =&gt; INT</dt> 
<dd><i>Since version 0.22.</i> <p>End after the given position; defaults to end of string. This option overrides &quot;len&quot;.</p> </dd> 
<dt>len =&gt; INT</dt> 
<dd>End after the given length beyond the start position; defaults to end of string. This option only applies if &quot;end&quot; is not given.</dd>
</dl> <h3>clone (instance)</h3>
<pre>   $new = $orig-&gt;clone( %args );
</pre>
<p>Called as an instance (rather than a class) method, the newly-cloned instance is returned in the same class as the original.</p> <h3>from_sprintf</h3>
<pre>   $str = String::Tagged-&gt;from_sprintf( $format, @args );
</pre>
<p><i>Since version 0.15.</i></p>
<p>Returns a new instance of a &quot;String::Tagged&quot; object, initialised by formatting the supplied arguments using the supplied format.</p>
<p>The $format string is similar to that supported by the core &quot;sprintf&quot; operator, though a few features such as out-of-order argument indexing and vector formatting are missing. This format string may be a plain perl string, or an instance of &quot;String::Tagged&quot;. In the latter case, any tags within it are preserved in the result.</p>
<p>In the case of a %s conversion, the value of the argument consumed may itself be a &quot;String::Tagged&quot; instance. In this case it will be appended to the returned object, preserving any tags within it.</p>
<p>All other conversions are handled individually by the core &quot;sprintf&quot; operator and appended to the result.</p> <h3>join</h3>
<pre>   $str = String::Tagged-&gt;join( $sep, @parts );
</pre>
<p><i>Since version 0.17.</i></p>
<p>Returns a new instance of a &quot;String::Tagged&quot; object, formed by concatenating each of the component piece together, joined with the separator string.</p>
<p>The result will be much like the core &quot;join&quot; function, except that it will preserve tags in the resulting string.</p> <h2>METHODS</h2> <h3>str</h3>
<pre>   $str = $st-&gt;str;
   $str = &quot;$st&quot;;
</pre>
<p>Returns the plain string contained within the object.</p>
<p>This method is also called for stringification; so the &quot;String::Tagged&quot; object can be used in a plain string interpolation such as</p>

<pre>   my $message = String::Tagged-&gt;new( &quot;Hello world&quot; );
   print &quot;My message is $message\n&quot;;
</pre> <h3>length</h3>
<pre>   $len = $st-&gt;length;
   $len = length( $st );
</pre>
<p>Returns the length of the plain string. Because stringification works on this object class, the normal core &quot;length&quot; function works correctly on it.</p> <h3>substr</h3>
<pre>   $str = $st-&gt;substr( $start, $len );
</pre>
<p>Returns a &quot;String::Tagged&quot; instance representing a section from within the given string, containing all the same tags at the same conceptual positions.</p> <h3>plain_substr</h3>
<pre>   $str = $st-&gt;plain_substr( $start, $len );
</pre>
<p>Returns as a plain perl string, the substring at the given position. This will be the same string data as returned by &quot;substr&quot;, only as a plain string without the tags</p> <h3>apply_tag</h3>
<pre>   $st-&gt;apply_tag( $start, $len, $name, $value );
</pre>
<p>Apply the named tag value to the given extent. The tag will start on the character at the $start index, and continue for the next $len characters.</p>
<p>If $start is given as -1, the tag will be considered to start &quot;before&quot; the actual string. If $len is given as -1, the tag will be considered to end &quot;after&quot; end of the actual string. These special limits are used by &quot;set_substr&quot; when deciding whether to move a tag boundary. The start of any tag that starts &quot;before&quot; the string is never moved, even if more text is inserted at the beginning. Similarly, a tag which ends &quot;after&quot; the end of the string, will continue to the end even if more text is appended.</p>
<p>This method returns the $st object.</p>

<pre>   $st-&gt;apply_tag( $e, $name, $value )
</pre>
<p>Alternatively, an existing String::Tagged::Extent object can be passed as the first argument instead of two integers. The new tag will apply at the given extent.</p> <h3>unapply_tag</h3>
<pre>   $st-&gt;unapply_tag( $start, $len, $name );
</pre>
<p>Unapply the named tag value from the given extent. If the tag extends beyond this extent, then any partial fragment of the tag will be left in the string.</p>
<p>This method returns the $st object.</p>

<pre>   $st-&gt;unapply_tag( $e, $name );
</pre>
<p>Alternatively, an existing String::Tagged::Extent object can be passed as the first argument instead of two integers.</p> <h3>delete_tag</h3>
<pre>   $st-&gt;delete_tag( $start, $len, $name );
</pre>
<p>Delete the named tag within the given extent. Entire tags are removed, even if they extend beyond this extent.</p>
<p>This method returns the $st object.</p>

<pre>   $st-&gt;delete_tag( $e, $name );
</pre>
<p>Alternatively, an existing String::Tagged::Extent object can be passed as the first argument instead of two integers.</p> <h3>delete_all_tag</h3>
<pre>   $st-&gt;delete_all_tag( $name );
</pre>
<p><i>Since version 0.21.</i></p>
<p>Deletes every tag with the given name. This is more efficient than calling &quot;iter_extents&quot; to list the tags then &quot;delete_tag&quot; on each one individually in the case of a simple name match.</p>
<p>This method returns the $st object.</p> <h3>merge_tags</h3>
<pre>   $st-&gt;merge_tags( $eqsub );
</pre>
<p>Merge neighbouring or overlapping tags of the same name and equal values.</p>
<p>For each pair of tags of the same name that apply on neighbouring or overlapping extents, the $eqsub callback is called, as</p>

<pre>   $equal = $eqsub-&gt;( $name, $value_a, $value_b );
</pre>
<p>If this function returns true then the tags are merged.</p>
<p>The equallity test function is free to perform any comparison of the values that may be relevant to the application; for example it may deeply compare referred structures and check for equivalence in some application-defined manner. In this case, the first tag of a pair is retained, the second is deleted. This may be relevant if the tag value is a reference to some object.</p> <h3>iter_extents</h3>
<pre>   $st-&gt;iter_extents( $callback, %opts );
</pre>
<p>Iterate the tags stored in the string. For each tag, the CODE reference in $callback is invoked once, being passed a String::Tagged::Extent object that represents the extent of the tag.</p>

<pre>   $callback-&gt;( $extent, $tagname, $tagvalue );
</pre>
<p>Options passed in %opts may include:</p>
<dl> 
<dt>start =&gt; INT</dt> 
<dd>Start at the given position; defaults to 0.</dd> 
<dt>end =&gt; INT</dt> 
<dd>End after the given position; defaults to end of string. This option overrides &quot;len&quot;.</dd> 
<dt>len =&gt; INT</dt> 
<dd>End after the given length beyond the start position; defaults to end of string. This option only applies if &quot;end&quot; is not given.</dd> 
<dt>only =&gt; ARRAY</dt> 
<dd>Select only the tags named in the given ARRAY reference.</dd> 
<dt>except =&gt; ARRAY</dt> 
<dd>Select all the tags except those named in the given ARRAY reference.</dd>
</dl>
<p><i>Since version 0.21</i> it is safe to call &quot;delete_tag&quot; from within the callback function to remove the tag currently being iterated on.</p>

<pre>   $str-&gt;iter_extents( sub {
      my ( $e, $n, $v ) = @_;
      $str-&gt;delete_tag( $e, $n ) if $n =~ m/^tmp_/;
   } );
</pre>
<p>Apart from this scenario, the tags in the string should not otherwise be added or removed while the iteration is occurring.</p> <h3>iter_tags</h3>
<pre>   $st-&gt;iter_tags( $callback, %opts );
</pre>
<p>Iterate the tags stored in the string. For each tag, the CODE reference in $callback is invoked once, being passed the start point and length of the tag.</p>

<pre>   $callback-&gt;( $start, $length, $tagname, $tagvalue );
</pre>
<p>Options passed in %opts are the same as for &quot;iter_extents&quot;.</p> <h3>iter_extents_nooverlap</h3>
<pre>   $st-&gt;iter_extents_nooverlap( $callback, %opts );
</pre>
<p>Iterate non-overlapping extents of tags stored in the string. The CODE reference in $callback is invoked for each extent in the string where no tags change. The entire set of tags active in that extent is given to the callback. Because the extent covers possibly-multiple tags, it will not define the &quot;anchor_before&quot; and &quot;anchor_after&quot; flags.</p>

<pre>   $callback-&gt;( $extent, %tags );
</pre>
<p>The callback will be invoked over the entire length of the string, including any extents with no tags applied.</p>
<p>Options may be passed in %opts to control the range of the string iterated over, in the same way as the &quot;iter_extents&quot; method.</p>
<p>If the &quot;only&quot; or &quot;except&quot; filters are applied, then only the tags that survive filtering will be present in the %tags hash. Tags that are excluded by the filtering will not be present, nor will their bounds be used to split the string into extents.</p> <h3>iter_tags_nooverlap</h3>
<pre>   $st-&gt;iter_tags_nooverlap( $callback, %opts );
</pre>
<p>Iterate extents of the string using &quot;iter_extents_nooverlap&quot;, but passing the start and length of each extent to the callback instead of the extent object.</p>

<pre>   $callback-&gt;( $start, $length, %tags );
</pre>
<p>Options may be passed in %opts to control the range of the string iterated over, in the same way as the &quot;iter_extents&quot; method.</p> <h3>iter_substr_nooverlap</h3>
<pre>   $st-&gt;iter_substr_nooverlap( $callback, %opts );
</pre>
<p>Iterate extents of the string using &quot;iter_extents_nooverlap&quot;, but passing the substring of data instead of the extent object.</p>

<pre>   $callback-&gt;( $substr, %tags );
</pre>
<p>Options may be passed in %opts to control the range of the string iterated over, in the same way as the &quot;iter_extents&quot; method.</p> <h3>tagnames</h3>
<pre>   @names = $st-&gt;tagnames;
</pre>
<p>Returns the set of tag names used in the string, in no particular order.</p> <h3>get_tags_at</h3>
<pre>   $tags = $st-&gt;get_tags_at( $pos );
</pre>
<p>Returns a HASH reference of all the tag values active at the given position.</p> <h3>get_tag_at</h3>
<pre>   $value = $st-&gt;get_tag_at( $pos, $name );
</pre>
<p>Returns the value of the named tag at the given position, or &quot;undef&quot; if the tag is not applied there.</p> <h3>get_tag_extent</h3>
<pre>   $extent = $st-&gt;get_tag_extent( $pos, $name );
</pre>
<p>If the named tag applies to the given position, returns a String::Tagged::Extent object to represent the extent of the tag at that position. If it does not, &quot;undef&quot; is returned. If an extent is returned it will define the &quot;anchor_before&quot; and &quot;anchor_after&quot; flags if appropriate.</p> <h3>get_tag_missing_extent</h3>
<pre>   $extent = $st-&gt;get_tag_missing_extent( $pos, $name );
</pre>
<p>If the named tag does not apply at the given position, returns the extent of the string around that position that does not have the tag. If it does exist, &quot;undef&quot; is returned. If an extent is returned it will not define the &quot;anchor_before&quot; and &quot;anchor_after&quot; flags, as these do not make sense for the range in which a tag is absent.</p> <h3>set_substr</h3>
<pre>   $st-&gt;set_substr( $start, $len, $newstr );
</pre>
<p>Modifies a extent of the underlying plain string to that given. The extents of tags in the string are adjusted to cope with the modified region, and the adjustment in length.</p>
<p>Tags entirely before the replaced extent remain unchanged.</p>
<p>Tags entirely within the replaced extent are deleted.</p>
<p>Tags entirely after the replaced extent are moved by appropriate amount to ensure they still apply to the same characters as before.</p>
<p>Tags that start before and end after the extent remain, and have their lengths suitably adjusted.</p>
<p>Tags that span just the start or end of the extent, but not both, are truncated, so as to remove the part of the tag applied on the modified extent but preserving that applied outside.</p>
<p>If $newstr is a &quot;String::Tagged&quot; object, then its tags will be applied to $st as appropriate. Edge-anchored tags in $newstr will not be extended through $st, though they will apply as edge-anchored if they now sit at the edge of the new string. If $newstr is being appended to the end, then any existing edge-anchored tags at the end of $st are <i>not</i> extended through the string; they will instead become bounded to their end position before the append happened.</p>
<p>If $newstr is otherwise treated as a plain string, then any existing edge-anchored tags at the end of $st <i>are</i> extended through the newly added content and will continue to be edge-anchored in the result.</p> <h3>insert</h3>
<pre>   $st-&gt;insert( $start, $newstr );
</pre>
<p>Insert the given string at the given position. A shortcut around &quot;set_substr&quot;.</p>
<p>If $newstr is a &quot;String::Tagged&quot; object, then its tags will be applied to $st as appropriate. If $start is 0, any before-anchored tags in will become before-anchored in $st.</p> <h3>append</h3>
<pre>   $st-&gt;append( $newstr );
   $st .= $newstr;
</pre>
<p>Append to the underlying plain string. A shortcut around &quot;set_substr&quot;.</p>
<p>If $newstr is a &quot;String::Tagged&quot; object, then its tags will be applied to $st as appropriate. Any after-anchored tags in will become after-anchored in $st.</p>
<p>As per &quot;set_substr&quot;, whether any existing edge-anchored tags are extended through the newly-added content or become bounded to their current limit depends on whether $newstr is a &quot;String::Tagged&quot; instance or not.</p> <h3>append_tagged</h3>
<pre>   $st-&gt;append_tagged( $newstr, %tags );
</pre>
<p>Append to the underlying plain string, and apply the given tags to the newly-inserted extent.</p>
<p>Returns $st itself so that the method may be easily chained.</p> <h3>concat</h3>
<pre>   $ret = $st-&gt;concat( $other );
   $ret = $st . $other;
</pre>
<p>Returns a new &quot;String::Tagged&quot; containing the two strings concatenated together, preserving any tags present. This method overloads normal string concatenation operator, so expressions involving &quot;String::Tagged&quot; values retain their tags.</p>
<p>This method or operator tries to respect subclassing; preferring to return a new object of a subclass if either argument or operand is a subclass of &quot;String::Tagged&quot;. If they are both subclasses, it will prefer the type of the invocant or first operand.</p> <h3>matches</h3>
<pre>   @subs = $st-&gt;matches( $regexp );
</pre>
<p>Returns a list of substrings (as &quot;String::Tagged&quot; instances) for every non-overlapping match of the given $regexp.</p>
<p>This could be used, for example, to build a formatted string from a formatted template containing variable expansions:</p>

<pre>   my $template = ...
   my %vars = ...
   my $ret = String::Tagged-&gt;new;
   foreach my $m ( $template-&gt;matches( qr/\$\w+|[^$]+/ ) ) {
      if( $m =~ m/^\$(\w+)$/ ) {
         $ret-&gt;append_tagged( $vars{$1}, %{ $m-&gt;get_tags_at( 0 ) } );
      }
      else {
         $ret-&gt;append( $m );
      }
   }
</pre>
<p>This iterates segments of the template containing variables expansions starting with a &quot;$&quot; symbol, and replaces them with values from the %vars hash, careful to preserve all the formatting tags from the original template string.</p> <h3>match_extents</h3>
<pre>   @extents = $st-&gt;match_extents( $regexp );
</pre>
<p><i>Since version 0.20.</i></p>
<p>Returns a list of extent objects for every non-overlapping match of the given $regexp. This is similar to &quot;matches&quot;, except that the results are returned as extent objects instead of substrings, allowing access to the position information as well.</p>
<p>If using the result of this method to find regions of a string to modify, remember that any length alterations will not update positions in later extent objects. However, since the extents are non-overlapping and in position order, this can be handled by iterating them in reverse order so that the modifications done first are later in the string.</p>

<pre>   foreach my $e ( reverse $st-&gt;match_extents( $pattern ) ) {
      $st-&gt;set_substr( $e-&gt;start, $e-&gt;length, $replacement );
   }
</pre> <h3>split</h3>
<pre>   @parts = $st-&gt;split( $regexp, $limit );
</pre>
<p>Returns a list of substrings by applying the regexp to the string content; similar to the core perl &quot;split&quot; function. If $limit is supplied, the method will stop at that number of elements, returning the entire remainder of the input string as the final element. If the $regexp contains a capture group then the content of the first one will be added to the return list as well.</p> <h3>sprintf</h3>
<pre>   $ret = $st-&gt;sprintf( @args );
</pre>
<p><i>Since version 0.15.</i></p>
<p>Returns a new string by using the given instance as the format string for a &quot;from_sprintf&quot; constructor call. The returned instance will be of the same class as the invocant.</p> <h3>debug_sprintf</h3>
<pre>   $ret = $st-&gt;debug_sprintf;
</pre>
<p>Returns a representation of the string data and all the tags, suitable for debug printing or other similar use. This is a format such as is given in the DESCRIPTION section above.</p>
<p>The output will consist of a number of lines, the first containing the plain underlying string, then one line per tag. The line shows the extent of the tag given by &quot;[---]&quot; markers, or a &quot;|&quot; in the special case of a tag covering only a single character. Special markings of &quot;&lt;&quot; and &quot;&gt;&quot; indicate tags which are &quot;before&quot; or &quot;after&quot; anchored.</p>
<p>For example:</p>

<pre>    Hello, world
    [---]         word       =&gt; 1
   &lt;[----------]&gt; everywhere =&gt; 1
          |       space      =&gt; 1
</pre> <h2>TODO</h2>
<ul> <li>There are likely variations on the rules for &quot;set_substr&quot; that could equally apply to some uses of tagged strings. Consider whether the behaviour of modification is chosen per-method, per-tag, or per-string.</li> <li>Consider how to implement a clone from one tag format to another which wants to merge multiple different source tags together into a single new one.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
