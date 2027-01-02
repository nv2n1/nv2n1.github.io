---
title: "Data::Structure::Util(3)"
name: "data-structure-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-structure-util/"
description: "Data::Structure::Util – Change nature of data within a structure"
---

<p>Data::Structure::Util – Change nature of data within a structure</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Structure::Util qw(
      has_utf8 utf8_off utf8_on unbless get_blessed get_refs
      has_circular_ref circular_off signature
    );
    # get the objects in the data structure
    my $objects_arrayref = get_blessed( $data );
    # unbless all objects
    unbless( $data );
    if ( has_circular_ref( $data ) ) {
        print "Removing circular ref!\n";
        circular_off( $data );
    }
    # convert back to latin1 if needed and possible
    utf8_off( $data ) if defined has_utf8( $data );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Data::Structure::Util&quot; is a toolbox to manipulate the data inside a data structure. It can process an entire tree and perform the operation requested on each appropriate element.</p>
<p>For example: It can transform all strings within a data structure to utf8 or transform any utf8 string back to the default encoding. It can remove the blessing on any reference. It can collect all the objects or detect if there is a circular reference.</p>
<p>It is written in C for decent speed.</p> <h2>FUNCTIONS</h2>
<p>All Data::Structure::Util functions operate on a whole tree. If you pass them a simple scalar then they will operate on that one scalar. However, if you pass them a reference to a hash, array, or scalar then they will iterate though that structure and apply the manipulation to all elements, and in turn if they are references to hashes, arrays or scalars to all their elements and so on, recursively.</p>
<p>For speed reasons all manipulations that alter the data structure do in- place manipulation meaning that rather than returning an altered copy of the data structure the passed data structure which has been altered.</p> <h3>Manipulating Data Structures</h3>
<dl> 
<dt>has_circular_ref($ref)</dt> 
<dd>This function detects if the passed data structure has a circular reference, that is to say if it is possible by following references contained in the structure to return to a part of the data structure you have already visited. Data structures that have circular references will not be automatically reclaimed by Perl's garbage collector. <p>If a circular reference is detected the function returns a reference to an element within circuit, otherwise the function will return a false value.</p> <p>If the version of perl that you are using supports weak references then any weak references found within the data structure will not be traversed, meaning that circular references that have had links successfully weakened will not be returned by this function.</p> </dd> 
<dt>circular_off($ref)</dt> 
<dd>Detects circular references in $ref (as above) and weakens a link in each so that they can be properly garbage collected when no external references to the data structure are left. <p>This means that one (or more) of the references in the data structure will be told that the should not count towards reference counting. You should be aware that if you later modify the data structure and leave parts of it only 'accessible' via weakened references that those parts of the data structure will be immediately garbage collected as the weakened references will not be strong enough to maintain the connection on their own.</p> <p>The number of references weakened is returned.</p> </dd> 
<dt>get_refs($ref)</dt> 
<dd>Examine the data structure and return a reference to flat array that contains one copy of every reference in the data structure you passed. <p>For example:</p>  <pre>    my $foo = {
        first  =&gt; [ &quot;inner&quot;, &quot;array&quot;, { inmost =&gt; &quot;hash&quot; } ],
        second =&gt; \&quot;refed scalar&quot;,
    };
    use Data::Dumper;
    # tell Data::Dumper to show nodes multiple times
    $Data::Dumper::Deepcopy = 1;
    print Dumper get_refs( $foo );
    $VAR1 = [
        { 'inmost' =&gt; 'hash' },
        [ 'inner', 'array', { 'inmost' =&gt; 'hash' } ],
        \'refed scalar',
        {
            'first'  =&gt; [ 'inner', { 'inmost' =&gt; 'hash' }, 'array' ],
            'second' =&gt; \'refed scalar'
        }
    ];
    </pre> <p>As you can see, the data structure is traversed depth first, so the top most references should be the last elements of the array. See get_blessed($ref) below for a similar function for blessed objects.</p> </dd> 
<dt>signature($ref)</dt> 
<dd>Returns a md5 of the passed data structure. Any change at all to the data structure will cause a different md5 to be returned. <p>The function examines the structure, addresses, value types and flags to generate the signature, meaning that even data structures that would look identical when dumped with Data::Dumper produce different signatures:</p>  <pre>    $ref1 = { key1 =&gt; [] };
    $ref2 = $ref1;
    $ref2-&gt;{key1} = [];
    # this produces the same result, as they look the same
    # even though they are different data structures
    use Data::Dumper;
    use Digest::MD5 qw(md5_hex);
    print md5_hex( Dumper( $ref1 ) ), &quot; &quot;, md5_hex( Dumper( $ref2 ) ), &quot;\n&quot;;
    # cb55d41da284a5869a0401bb65ab74c1 cb55d41da284a5869a0401bb65ab74c1
    # this produces differing results
    use Data::Structure::Util qw(signature);
    print signature( $ref1 ), &quot; &quot;, signature( $ref2 ), &quot;\n&quot;;
    # 5d20c5e81a53b2be90521167aefed9db 8b4cba2cbae0fec4bab263e9866d3911
    </pre> </dd>
</dl> <h3>Object Blessing</h3>
<dl> 
<dt>unbless($ref)</dt> 
<dd>Remove the blessing from any objects found within the passed data structure. For example:  <pre>    my $foo = {
        'a' =&gt; bless( { 'b' =&gt; bless( {}, &quot;c&quot; ), }, &quot;d&quot; ),
        'e' =&gt; [ bless( [], &quot;f&quot; ), bless( [], &quot;g&quot; ), ]
    };
    use Data::Dumper;
    use Data::Structure::Util qw(unbless);
    print Dumper( unbless( $foo ) );
    $VAR1 = {
        'a' =&gt; { 'b' =&gt; {} },
        'e' =&gt; [ [], [] ]
    };
    </pre> <p>Note that the structure looks inside blessed objects for other objects to unbless.</p> </dd> 
<dt>get_blessed($ref)</dt> 
<dd>Examine the data structure and return a reference to flat array that contains every object in the data structure you passed. For example:  <pre>    my $foo = {
        'a' =&gt; bless( { 'b' =&gt; bless( {}, &quot;c&quot; ), }, &quot;d&quot; ),
        'e' =&gt; [ bless( [], &quot;f&quot; ), bless( [], &quot;g&quot; ), ]
    };
    use Data::Dumper;
    # tell Data::Dumper to show nodes multiple times
    $Data::Dumper::Deepcopy = 1;
    use Data::Structure::Util qw(get_blessed);
    print Dumper( get_blessed( $foo ) );
    $VAR1 = [
        bless( {}, 'c' ),
        bless( { 'b' =&gt; bless( {}, 'c' ) }, 'd' ),
        bless( [], 'f' ),
        bless( [], 'g' )
    ];
    </pre> <p>This function is essentially the same as &quot;get_refs&quot; but only returns blessed objects rather than all objects. As with that function the data structure is traversed depth first, so the top most objects should be the last elements of the array. Note also (as shown in the above example shows) that objects within objects are returned.</p> </dd>
</dl> <h3>utf8 Manipulation Functions</h3>
<p>These functions allow you to manipulate the state of the utf8 flags in the scalars contained in the data structure. Information on the utf8 flag and it's significance can be found in Encode.</p>
<dl> 
<dt>has_utf8($var)</dt> 
<dd>Returns $var if the utf8 flag is enabled for $var or any scalar that a data structure passed in $var contains.  <pre>    print &quot;this will be printed&quot;  if defined has_utf8( &quot;\x{1234}&quot; );
    print &quot;this won't be printed&quot; if defined has_utf8( &quot;foo bar&quot; );
    </pre> <p>Note that you should not check the truth of the return value of this function when calling it with a single scalar as it is possible to have a string &quot;0&quot; or &quot;&quot; for which the utf8 flag set; Since &quot;undef&quot; can never have the utf8 flag set the function will never return a defined value if the data structure does not contain a utf8 flagged scalar.</p> </dd> 
<dt>_utf8_off($var)</dt> 
<dd>Recursively disables the utf8 flag on all scalars within $var. This is the same the &quot;_utf8_off&quot; function of Encode but applies to any string within $var. The data structure is converted in-place, and as a convenience the passed variable is returned from the function. <p>This function makes no attempt to do any character set conversion to the strings stored in any of the scalars in the passed data structure. This means that if perl was internally storing any character as sequence of bytes in the utf8 encoding each byte in that sequence will then be henceforth treated as a character in it's own right.</p> <p>For example:</p>  <pre>    my $emoticons = { smile =&gt; &quot;\x{236a}&quot; };
    use Data::Structure::Util qw(_utf8_on);
    print length( $emoticons-&gt;{smile} ), &quot;\n&quot;;    # prints 1
    _utf8_off( $emoticons );
    print length( $emoticons-&gt;{smile} ), &quot;\n&quot;;    # prints 3
    </pre> </dd> 
<dt>_utf8_on($var)</dt> 
<dd>Recursively enables the utf8 flag on all scalars within $var. This is the same the &quot;_utf8_on&quot; function of Encode but applies to any string within $var. The data structure is converted in-place and as a convenience the passed variable is returned from the function. <p>As above, this makes no attempt to do any character set conversion meaning that unless your string contains the valid utf8 byte sequences for the characters you want you are in trouble. <b>In some cases</b> <b>incorrect byte sequences can segfault perl</b>. In particular, the regular expression engine has significant problems with invalid utf8 that has been incorrectly marked as utf8. You should know what you are doing if you are using this function; Consider using the Encode module as an alternative.</p> <p>Contrary example to the above:</p>  <pre>    my $emoticons = { smile =&gt; &quot;\342\230\272&quot; };
    use Data::Structure::Util qw(_utf8_on);
    print length( $emoticons-&gt;{smile} ), &quot;\n&quot;;    # prints 3
    _utf8_on( $emoticons );
    print length( $emoticons-&gt;{smile} ), &quot;\n&quot;;    # prints 1
    </pre> </dd> 
<dt>utf8_on($var)</dt> 
<dd>This routine performs a &quot;sv_utf8_upgrade&quot; on each scalar string in the passed data structure that does not have the utf8 flag turned on. This will cause the perl to change the method it uses internally to store the string from the native encoding (normally Latin-1 unless locales come into effect) into a utf8 encoding and set the utf8 flag for that scalar. This means that single byte letters will now be represented by multi-byte sequences. However, as long as the &quot;use bytes&quot; pragma is not in effect the string will be the same length as because as far as perl is concerned the string still contains the same number of characters (but not bytes). <p>This routine is significantly different from &quot;_utf8_on&quot;; That routine assumes that your string is encoded in utf8 but was marked (wrongly) in the native encoding. This routine assumes that your string is encoded in the native encoding and is marked that way, but you'd rather it be encoded and marked as utf8.</p> </dd> 
<dt>utf8_off($var)</dt> 
<dd>This routine performs a &quot;sv_utf8_downgrade&quot; on each scalar string in the passed data structure that has the utf8 flag turned on. This will cause the perl to change the method it uses internally to store the string from the utf8 encoding into a the native encoding (normally Latin-1 unless locales are used) and disable the utf8 flag for that scalar. This means that multiple byte sequences that represent a single character will be replaced by one byte per character. However, as long as the &quot;use bytes&quot; pragma is not in effect the string will be the same length as because as far as perl is concerned the string still contains the same number of characters (but not bytes). <p>Please note that not all strings can be converted from utf8 to the native encoding; In the case that the utf8 character has no corresponding character in the native encoding Perl will die with &quot;Wide character in subroutine entry&quot; exception.</p> <p>This routine is significantly different from &quot;_utf8_off&quot;; That routine assumes that your string is encoded in utf8 and that you want to simply mark it as being in the native encoding so that perl will treat every byte that makes up the character sequences as a character in it's own right in the native encoding. This routine assumes that your string is encoded in utf8, but you want it each character that is currently represented by multi-byte strings to be replaced by the single byte representation of the same character.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Encode, Scalar::Util, Devel::Leak, Devel::LeakTrace</p>
<p>See the excellent article http://www.perl.com/pub/a/2002/08/07/proxyobject.html from Matt Sergeant for more info on circular references.</p> <h2>REPOSITORY</h2>
<p>https://github.com/AndyA/Data--Structure--Util</p> <h2>BUGS</h2>
<p>signature() is sensitive to the hash randomisation algorithm</p>
<p>This module only recurses through basic hashes, lists and scalar references. It doesn't attempt anything more complicated.</p> <h2>THANKS TO</h2>
<p>James Duncan and Arthur Bergman who helped me and found a name for this module. Leon Brocard and Richard Clamp have provided invaluable help to debug this module. Mark Fowler rewrote large chunks of the documentation and patched a few bugs.</p> <h2>AUTHOR</h2>
<p>This release by Andy Armstrong &lt;andy@hexten.net&gt;</p>
<p>Originally by Pierre Denis &lt;pdenis@fotango.com&gt;</p>
<p>http://opensource.fotango.com/</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, 2004 Fotango - All Rights Reserved.</p>
<p>This module is released under the same license as Perl itself.</p>
