---
title: "Encode(3)"
name: "encode"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode/"
description: "Encode – character encodings in Perl"
---

<p>Encode – character encodings in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw(decode encode);
    $characters = decode('UTF-8', $octets,     Encode::FB_CROAK);
    $octets     = encode('UTF-8', $characters, Encode::FB_CROAK);</code></pre><h3>Table of Contents</h3><p>Encode consists of a collection of modules whose details are too extensive to fit in one document. This one itself explains the top-level APIs and general topics at a glance. For other topics and more details, see the documentation for these modules:</p><dl> 
<dt>Encode::Alias - Alias definitions to encodings</dt> 
 
<dt>Encode::Encoding - Encode Implementation Base Class</dt> 
 
<dt>Encode::Supported - List of Supported Encodings</dt> 
 
<dt>Encode::CN - Simplified Chinese Encodings</dt> 
 
<dt>Encode::JP - Japanese Encodings</dt> 
 
<dt>Encode::KR - Korean Encodings</dt> 
 
<dt>Encode::TW - Traditional Chinese Encodings</dt> 

</dl><h2>DESCRIPTION</h2>
<p>The &quot;Encode&quot; module provides the interface between Perl strings and the rest of the system. Perl strings are sequences of <i>characters</i>.</p>
<p>The repertoire of characters that Perl can represent is a superset of those defined by the Unicode Consortium. On most platforms the ordinal values of a character as returned by ord(<i>S</i>) is the <i>Unicode</i> <i>codepoint</i> for that character. The exceptions are platforms where the legacy encoding is some variant of EBCDIC rather than a superset of ASCII; see perlebcdic.</p>
<p>During recent history, data is moved around a computer in 8-bit chunks, often called &quot;bytes&quot; but also known as &quot;octets&quot; in standards documents. Perl is widely used to manipulate data of many types: not only strings of characters representing human or computer languages, but also &quot;binary&quot; data, being the machine's representation of numbers, pixels in an image, or just about anything.</p>
<p>When Perl is processing &quot;binary data&quot;, the programmer wants Perl to process &quot;sequences of bytes&quot;. This is not a problem for Perl: because a byte has 256 possible values, it easily fits in Perl's much larger &quot;logical character&quot;.</p>
<p>This document mostly explains the <i>how</i>. perlunitut and perlunifaq explain the <i>why</i>.</p> <h3>TERMINOLOGY</h3>
<p><i>character</i></p>
<p>A character in the range 0 .. 2**32-1 (or more); what Perl's strings are made of.</p>
<p><i>byte</i></p>
<p>A character in the range 0..255; a special case of a Perl character.</p>
<p><i>octet</i></p>
<p>8 bits of data, with ordinal values 0..255; term for bytes passed to or from a non-Perl context, such as a disk file, standard I/O stream, database, command-line argument, environment variable, socket etc.</p> <h2>THE PERL ENCODING API</h2> <h3>Basic methods</h3>
<p><i>encode</i></p>

<pre>  $octets  = encode(ENCODING, STRING[, CHECK])
</pre>
<p>Encodes the scalar value <i>STRING</i> from Perl's internal form into <i>ENCODING</i> and returns a sequence of octets. <i>ENCODING</i> can be either a canonical name or an alias. For encoding names and aliases, see &quot;Defining Aliases&quot;. For CHECK, see &quot;Handling Malformed Data&quot;.</p>
<p><b>CAVEAT</b>: the input scalar <i>STRING</i> might be modified in-place depending on what is set in CHECK. See &quot;LEAVE_SRC&quot; if you want your inputs to be left unchanged.</p>
<p>For example, to convert a string from Perl's internal format into ISO-8859-1, also known as Latin1:</p>

<pre>  $octets = encode(&quot;iso-8859-1&quot;, $string);
</pre>
<p><b>CAVEAT</b>: When you run &quot;$octets = encode(&quot;UTF-8&quot;, $string)&quot;, then $octets <i>might not be equal to</i> $string. Though both contain the same data, the UTF8 flag for $octets is <i>always</i> off. When you encode anything, the UTF8 flag on the result is always off, even when it contains a completely valid UTF-8 string. See &quot;The UTF8 flag&quot; below.</p>
<p>If the $string is &quot;undef&quot;, then &quot;undef&quot; is returned.</p>
<p>&quot;str2bytes&quot; may be used as an alias for &quot;encode&quot;.</p>
<p><i>decode</i></p>

<pre>  $string = decode(ENCODING, OCTETS[, CHECK])
</pre>
<p>This function returns the string that results from decoding the scalar value <i>OCTETS</i>, assumed to be a sequence of octets in <i>ENCODING</i>, into Perl's internal form. As with <b>encode()</b>, <i>ENCODING</i> can be either a canonical name or an alias. For encoding names and aliases, see &quot;Defining Aliases&quot;; for <i>CHECK</i>, see &quot;Handling Malformed Data&quot;.</p>
<p><b>CAVEAT</b>: the input scalar <i>OCTETS</i> might be modified in-place depending on what is set in CHECK. See &quot;LEAVE_SRC&quot; if you want your inputs to be left unchanged.</p>
<p>For example, to convert ISO-8859-1 data into a string in Perl's internal format:</p>

<pre>  $string = decode(&quot;iso-8859-1&quot;, $octets);
</pre>
<p><b>CAVEAT</b>: When you run &quot;$string = decode(&quot;UTF-8&quot;, $octets)&quot;, then $string <i>might not be equal to</i> $octets. Though both contain the same data, the UTF8 flag for $string is on. See &quot;The UTF8 flag&quot; below.</p>
<p>If the $string is &quot;undef&quot;, then &quot;undef&quot; is returned.</p>
<p>&quot;bytes2str&quot; may be used as an alias for &quot;decode&quot;.</p>
<p><i>find_encoding</i></p>

<pre>  [$obj =] find_encoding(ENCODING)
</pre>
<p>Returns the <i>encoding object</i> corresponding to <i>ENCODING</i>. Returns &quot;undef&quot; if no matching <i>ENCODING</i> is find. The returned object is what does the actual encoding or decoding.</p>

<pre>  $string = decode($name, $bytes);
</pre>
<p>is in fact</p>

<pre>    $string = do {
        $obj = find_encoding($name);
        croak qq(encoding &quot;$name&quot; not found) unless ref $obj;
        $obj-&gt;decode($bytes);
    };
</pre>
<p>with more error checking.</p>
<p>You can therefore save time by reusing this object as follows;</p>

<pre>    my $enc = find_encoding(&quot;iso-8859-1&quot;);
    while(&lt;&gt;) {
        my $string = $enc-&gt;decode($_);
        ... # now do something with $string;
    }
</pre>
<p>Besides &quot;decode&quot; and &quot;encode&quot;, other methods are available as well. For instance, name() returns the canonical name of the encoding object.</p>

<pre>  find_encoding(&quot;latin1&quot;)-&gt;name; # iso-8859-1
</pre>
<p>See Encode::Encoding for details.</p>
<p><i>find_mime_encoding</i></p>

<pre>  [$obj =] find_mime_encoding(MIME_ENCODING)
</pre>
<p>Returns the <i>encoding object</i> corresponding to <i>MIME_ENCODING</i>. Acts same as find_encoding() but mime_name() of returned object must match to <i>MIME_ENCODING</i>. So as opposite of find_encoding() canonical names and aliases are not used when searching for object.</p>

<pre>    find_mime_encoding(&quot;utf8&quot;); # returns undef because &quot;utf8&quot; is not a valid MIME_ENCODING
    find_mime_encoding(&quot;utf-8&quot;); # returns encode object &quot;utf-8-strict&quot;
    find_mime_encoding(&quot;UTF-8&quot;); # same as &quot;utf-8&quot; because MIME_ENCODING is case insensitive
    find_mime_encoding(&quot;utf-8-strict&quot;); returns undef because &quot;utf-8-strict&quot; is not a valid MIME_ENCODING
</pre>
<p><i>from_to</i></p>

<pre>  [$length =] from_to($octets, FROM_ENC, TO_ENC [, CHECK])
</pre>
<p>Converts <i>in-place</i> data between two encodings. The data in $octets must be encoded as octets and <i>not</i> as characters in Perl's internal format. For example, to convert ISO-8859-1 data into Microsoft's CP1250 encoding:</p>

<pre>  from_to($octets, &quot;iso-8859-1&quot;, &quot;cp1250&quot;);
</pre>
<p>and to convert it back:</p>

<pre>  from_to($octets, &quot;cp1250&quot;, &quot;iso-8859-1&quot;);
</pre>
<p>Because the conversion happens in place, the data to be converted cannot be a string constant: it must be a scalar variable.</p>
<p>from_to() returns the length of the converted string in octets on success, and &quot;undef&quot; on error.</p>
<p><b>CAVEAT</b>: The following operations may look the same, but are not:</p>

<pre>  from_to($data, &quot;iso-8859-1&quot;, &quot;UTF-8&quot;); #1
  $data = decode(&quot;iso-8859-1&quot;, $data);  #2
</pre>
<p>Both #1 and #2 make $data consist of a completely valid UTF-8 string, but only #2 turns the UTF8 flag on. #1 is equivalent to:</p>

<pre>  $data = encode(&quot;UTF-8&quot;, decode(&quot;iso-8859-1&quot;, $data));
</pre>
<p>See &quot;The UTF8 flag&quot; below.</p>
<p>Also note that:</p>

<pre>  from_to($octets, $from, $to, $check);
</pre>
<p>is equivalent to:</p>

<pre>  $octets = encode($to, decode($from, $octets), $check);
</pre>
<p>Yes, it does <i>not</i> respect the $check during decoding. It is deliberately done that way. If you need minute control, use &quot;decode&quot; followed by &quot;encode&quot; as follows:</p>

<pre>  $octets = encode($to, decode($from, $octets, $check_from), $check_to);
</pre>
<p><i>encode_utf8</i></p>

<pre>  $octets = encode_utf8($string);
</pre>
<p><b>WARNING</b>: This function can produce invalid UTF-8! Do not use it for data exchange. Unless you want Perl's older &quot;lax&quot; mode, prefer &quot;$octets = encode(&quot;UTF-8&quot;, $string)&quot;.</p>
<p>Equivalent to &quot;$octets = encode(&quot;utf8&quot;, $string)&quot;. The characters in $string are encoded in Perl's internal format, and the result is returned as a sequence of octets. Because all possible characters in Perl have a (loose, not strict) utf8 representation, this function cannot fail.</p>
<p><i>decode_utf8</i></p>

<pre>  $string = decode_utf8($octets [, CHECK]);
</pre>
<p><b>WARNING</b>: This function accepts invalid UTF-8! Do not use it for data exchange. Unless you want Perl's older &quot;lax&quot; mode, prefer &quot;$string = decode(&quot;UTF-8&quot;, $octets [, CHECK])&quot;.</p>
<p>Equivalent to &quot;$string = decode(&quot;utf8&quot;, $octets [, CHECK])&quot;. The sequence of octets represented by $octets is decoded from (loose, not strict) utf8 into a sequence of logical characters. Because not all sequences of octets are valid not strict utf8, it is quite possible for this function to fail. For CHECK, see &quot;Handling Malformed Data&quot;.</p>
<p><b>CAVEAT</b>: the input <i>$octets</i><i></i> might be modified in-place depending on what is set in CHECK. See &quot;LEAVE_SRC&quot; if you want your inputs to be left unchanged.</p> <h3>Listing available encodings</h3>
<pre>  use Encode;
  @list = Encode-&gt;encodings();
</pre>
<p>Returns a list of canonical names of available encodings that have already been loaded. To get a list of all available encodings including those that have not yet been loaded, say:</p>

<pre>  @all_encodings = Encode-&gt;encodings(&quot;:all&quot;);
</pre>
<p>Or you can give the name of a specific module:</p>

<pre>  @with_jp = Encode-&gt;encodings(&quot;Encode::JP&quot;);
</pre>
<p>When &quot;&quot;::&quot;&quot; is not in the name, &quot;&quot;Encode::&quot;&quot; is assumed.</p>

<pre>  @ebcdic = Encode-&gt;encodings(&quot;EBCDIC&quot;);
</pre>
<p>To find out in detail which encodings are supported by this package, see Encode::Supported.</p> <h3>Defining Aliases</h3>
<p>To add a new alias to a given encoding, use:</p>

<pre>  use Encode;
  use Encode::Alias;
  define_alias(NEWNAME =&gt; ENCODING);
</pre>
<p>After that, <i>NEWNAME</i> can be used as an alias for <i>ENCODING</i>. <i>ENCODING</i> may be either the name of an encoding or an <i>encoding object</i>.</p>
<p>Before you do that, first make sure the alias is nonexistent using resolve_alias(), which returns the canonical name thereof. For example:</p>

<pre>  Encode::resolve_alias(&quot;latin1&quot;) eq &quot;iso-8859-1&quot; # true
  Encode::resolve_alias(&quot;iso-8859-12&quot;)   # false; nonexistent
  Encode::resolve_alias($name) eq $name  # true if $name is canonical
</pre>
<p>resolve_alias() does not need &quot;use Encode::Alias&quot;; it can be imported via &quot;use Encode qw(resolve_alias)&quot;.</p>
<p>See Encode::Alias for details.</p> <h3>Finding IANA Character Set Registry names</h3>
<p>The canonical name of a given encoding does not necessarily agree with IANA Character Set Registry, commonly seen as &quot;Content-Type: text/plain; charset=<i>WHATEVER</i>&quot;. For most cases, the canonical name works, but sometimes it does not, most notably with &quot;utf-8-strict&quot;.</p>
<p>As of &quot;Encode&quot; version 2.21, a new method mime_name() is therefore added.</p>

<pre>  use Encode;
  my $enc = find_encoding(&quot;UTF-8&quot;);
  warn $enc-&gt;name;      # utf-8-strict
  warn $enc-&gt;mime_name; # UTF-8
</pre>
<p>See also: Encode::Encoding</p> <h2>Encoding via PerlIO</h2>
<p>If your perl supports &quot;PerlIO&quot; (which is the default), you can use a &quot;PerlIO&quot; layer to decode and encode directly via a filehandle. The following two examples are fully identical in functionality:</p>

<pre>  ### Version 1 via PerlIO
    open(INPUT,  &quot;&lt; :encoding(shiftjis)&quot;, $infile)
        || die &quot;Can't open &lt; $infile for reading: $!&quot;;
    open(OUTPUT, &quot;&gt; :encoding(euc-jp)&quot;,  $outfile)
        || die &quot;Can't open &gt; $output for writing: $!&quot;;
    while (&lt;INPUT&gt;) {   # auto decodes $_
        print OUTPUT;   # auto encodes $_
    }
    close(INPUT)   || die &quot;can't close $infile: $!&quot;;
    close(OUTPUT)  || die &quot;can't close $outfile: $!&quot;;
  ### Version 2 via from_to()
    open(INPUT,  &quot;&lt; :raw&quot;, $infile)
        || die &quot;Can't open &lt; $infile for reading: $!&quot;;
    open(OUTPUT, &quot;&gt; :raw&quot;,  $outfile)
        || die &quot;Can't open &gt; $output for writing: $!&quot;;
    while (&lt;INPUT&gt;) {
        from_to($_, &quot;shiftjis&quot;, &quot;euc-jp&quot;, 1);  # switch encoding
        print OUTPUT;   # emit raw (but properly encoded) data
    }
    close(INPUT)   || die &quot;can't close $infile: $!&quot;;
    close(OUTPUT)  || die &quot;can't close $outfile: $!&quot;;
</pre>
<p>In the first version above, you let the appropriate encoding layer handle the conversion. In the second, you explicitly translate from one encoding to the other.</p>
<p>Unfortunately, it may be that encodings are not &quot;PerlIO&quot;-savvy. You can check to see whether your encoding is supported by &quot;PerlIO&quot; by invoking the &quot;perlio_ok&quot; method on it:</p>

<pre>  Encode::perlio_ok(&quot;hz&quot;);             # false
  find_encoding(&quot;euc-cn&quot;)-&gt;perlio_ok;  # true wherever PerlIO is available
  use Encode qw(perlio_ok);            # imported upon request
  perlio_ok(&quot;euc-jp&quot;)
</pre>
<p>Fortunately, all encodings that come with &quot;Encode&quot; core are &quot;PerlIO&quot;-savvy except for &quot;hz&quot; and &quot;ISO-2022-kr&quot;. For the gory details, see Encode::Encoding and Encode::PerlIO.</p> <h2>Handling Malformed Data</h2>
<p>The optional <i>CHECK</i> argument tells &quot;Encode&quot; what to do when encountering malformed data. Without <i>CHECK</i>, &quot;Encode::FB_DEFAULT&quot; (== 0) is assumed.</p>
<p>As of version 2.12, &quot;Encode&quot; supports coderef values for &quot;CHECK&quot;; see below.</p>
<p><b>NOTE:</b> Not all encodings support this feature. Some encodings ignore the <i>CHECK</i> argument. For example, Encode::Unicode ignores <i>CHECK</i> and it always croaks on error.</p> <h3>List of <i>CHECK</i> values</h3>
<p><i>FB_DEFAULT</i></p>

<pre>  CHECK = Encode::FB_DEFAULT ( == 0)
</pre>
<p>If <i>CHECK</i> is 0, encoding and decoding replace any malformed character with a <i>substitution character</i>. When you encode, <i>SUBCHAR</i> is used. When you decode, the Unicode REPLACEMENT CHARACTER, code point U+FFFD, is used. If the data is supposed to be UTF-8, an optional lexical warning of warning category &quot;utf8&quot; is given.</p>
<p><i>FB_CROAK</i></p>

<pre>  CHECK = Encode::FB_CROAK ( == 1)
</pre>
<p>If <i>CHECK</i> is 1, methods immediately die with an error message. Therefore, when <i>CHECK</i> is 1, you should trap exceptions with &quot;eval{}&quot;, unless you really want to let it &quot;die&quot;.</p>
<p><i>FB_QUIET</i></p>

<pre>  CHECK = Encode::FB_QUIET
</pre>
<p>If <i>CHECK</i> is set to &quot;Encode::FB_QUIET&quot;, encoding and decoding immediately return the portion of the data that has been processed so far when an error occurs. The data argument is overwritten with everything after that point; that is, the unprocessed portion of the data. This is handy when you have to call &quot;decode&quot; repeatedly in the case where your source data may contain partial multi-byte character sequences, (that is, you are reading with a fixed-width buffer). Here's some sample code to do exactly that:</p>

<pre>    my($buffer, $string) = (&quot;&quot;, &quot;&quot;);
    while (read($fh, $buffer, 256, length($buffer))) {
        $string .= decode($encoding, $buffer, Encode::FB_QUIET);
        # $buffer now contains the unprocessed partial character
    }
</pre>
<p><i>FB_WARN</i></p>

<pre>  CHECK = Encode::FB_WARN
</pre>
<p>This is the same as &quot;FB_QUIET&quot; above, except that instead of being silent on errors, it issues a warning. This is handy for when you are debugging.</p>
<p><b>CAVEAT</b>: All warnings from Encode module are reported, independently of pragma warnings settings. If you want to follow settings of lexical warnings configured by pragma warnings then append also check value &quot;ENCODE::ONLY_PRAGMA_WARNINGS&quot;. This value is available since Encode version 2.99.</p>
<p><i>FB_PERLQQ FB_HTMLCREF FB_XMLCREF</i></p>
<dl> 
<dt>perlqq mode (<i>CHECK</i> = Encode::FB_PERLQQ)</dt> 
 
<dt>HTML charref mode (<i>CHECK</i> = Encode::FB_HTMLCREF)</dt> 
 
<dt>XML charref mode (<i>CHECK</i> = Encode::FB_XMLCREF)</dt> 

</dl>
<p>For encodings that are implemented by the &quot;Encode::XS&quot; module, &quot;CHECK&quot; &quot;==&quot; &quot;Encode::FB_PERLQQ&quot; puts &quot;encode&quot; and &quot;decode&quot; into &quot;perlqq&quot; fallback mode.</p>
<p>When you decode, &quot;\x<i>HH</i>&quot; is inserted for a malformed character, where <i>HH</i> is the hex representation of the octet that could not be decoded to utf8. When you encode, &quot;\x{<i>HHHH</i>}&quot; will be inserted, where <i>HHHH</i> is the Unicode code point (in any number of hex digits) of the character that cannot be found in the character repertoire of the encoding.</p>
<p>The HTML/XML character reference modes are about the same. In place of &quot;\x{<i>HHHH</i>}&quot;, HTML uses &quot;&amp;#<i>NNN</i>;&quot; where <i>NNN</i> is a decimal number, and XML uses &quot;&amp;#x<i>HHHH</i>;&quot; where <i>HHHH</i> is the hexadecimal number.</p>
<p>In &quot;Encode&quot; 2.10 or later, &quot;LEAVE_SRC&quot; is also implied.</p>
<p><i>The bitmask</i></p>
<p>These modes are all actually set via a bitmask. Here is how the &quot;FB_<i>XXX</i>&quot; constants are laid out. You can import the &quot;FB_<i>XXX</i>&quot; constants via &quot;use Encode qw(:fallbacks)&quot;, and you can import the generic bitmask constants via &quot;use Encode qw(:fallback_all)&quot;.</p>

<pre>                     FB_DEFAULT FB_CROAK FB_QUIET FB_WARN  FB_PERLQQ
 DIE_ON_ERR    0x0001             X
 WARN_ON_ERR   0x0002                               X
 RETURN_ON_ERR 0x0004                      X        X
 LEAVE_SRC     0x0008                                        X
 PERLQQ        0x0100                                        X
 HTMLCREF      0x0200
 XMLCREF       0x0400
</pre>
<p><i>LEAVE_SRC</i></p>

<pre>  Encode::LEAVE_SRC
</pre>
<p>If the &quot;Encode::LEAVE_SRC&quot; bit is <i>not</i> set but <i>CHECK</i> is set, then the source string to <b>encode()</b> or <b>decode()</b> will be overwritten in place. If you're not interested in this, then bitwise-OR it with the bitmask.</p> <h3>coderef for CHECK</h3>
<p>As of &quot;Encode&quot; 2.12, &quot;CHECK&quot; can also be a code reference which takes the ordinal value of the unmapped character as an argument and returns octets that represent the fallback character. For instance:</p>

<pre>  $ascii = encode(&quot;ascii&quot;, $utf8, sub{ sprintf &quot;&lt;U+%04X&gt;&quot;, shift });
</pre>
<p>Acts like &quot;FB_PERLQQ&quot; but U+<i>XXXX</i> is used instead of &quot;\x{<i>XXXX</i>}&quot;.</p>
<p>Fallback for &quot;decode&quot; must return decoded string (sequence of characters) and takes a list of ordinal values as its arguments. So for example if you wish to decode octets as UTF-8, and use ISO-8859-15 as a fallback for bytes that are not valid UTF-8, you could write</p>

<pre>    $str = decode 'UTF-8', $octets, sub {
        my $tmp = join '', map chr, @_;
        return decode 'ISO-8859-15', $tmp;
    };
</pre> <h2>Defining Encodings</h2>
<p>To define a new encoding, use:</p>

<pre>    use Encode qw(define_encoding);
    define_encoding($object, CANONICAL_NAME [, alias...]);
</pre>
<p><i>CANONICAL_NAME</i> will be associated with <i>$object</i><i></i>. The object should provide the interface described in Encode::Encoding. If more than two arguments are provided, additional arguments are considered aliases for <i></i><i>$object</i><i></i>.</p>
<p>See Encode::Encoding for details.</p> <h2>The UTF8 flag</h2>
<p>Before the introduction of Unicode support in Perl, the &quot;eq&quot; operator just compared the strings represented by two scalars. Beginning with Perl 5.8, &quot;eq&quot; compares two strings with simultaneous consideration of <i>the UTF8 flag</i>. To explain why we made it so, I quote from page 402 of <i>Programming Perl, 3rd ed.</i></p>
<dl> 
<dt>Goal #1:</dt> 
<dd>Old byte-oriented programs should not spontaneously break on the old byte-oriented data they used to work on.</dd> 
<dt>Goal #2:</dt> 
<dd>Old byte-oriented programs should magically start working on the new character-oriented data when appropriate.</dd> 
<dt>Goal #3:</dt> 
<dd>Programs should run just as fast in the new character-oriented mode as in the old byte-oriented mode.</dd> 
<dt>Goal #4:</dt> 
<dd>Perl should remain one language, rather than forking into a byte-oriented Perl and a character-oriented Perl.</dd>
</dl>
<p>When <i>Programming Perl, 3rd ed.</i> was written, not even Perl 5.6.0 had been born yet, many features documented in the book remained unimplemented for a long time. Perl 5.8 corrected much of this, and the introduction of the UTF8 flag is one of them. You can think of there being two fundamentally different kinds of strings and string-operations in Perl: one a byte-oriented mode for when the internal UTF8 flag is off, and the other a character-oriented mode for when the internal UTF8 flag is on.</p>
<p>This UTF8 flag is not visible in Perl scripts, exactly for the same reason you cannot (or rather, you <i>don't have to</i>) see whether a scalar contains a string, an integer, or a floating-point number. But you can still peek and poke these if you will. See the next section.</p> <h3>Messing with Perl's Internals</h3>
<p>The following API uses parts of Perl's internals in the current implementation. As such, they are efficient but may change in a future release.</p>
<p><i>is_utf8</i></p>

<pre>  is_utf8(STRING [, CHECK])
</pre>
<p>[INTERNAL] Tests whether the UTF8 flag is turned on in the <i>STRING</i>. If <i>CHECK</i> is true, also checks whether <i>STRING</i> contains well-formed UTF-8. Returns true if successful, false otherwise.</p>
<p>Typically only necessary for debugging and testing. Don't use this flag as a marker to distinguish character and binary data, that should be decided for each variable when you write your code.</p>
<p><b>CAVEAT</b>: If <i>STRING</i> has UTF8 flag set, it does <b>NOT</b> mean that <i>STRING</i> is UTF-8 encoded and vice-versa.</p>
<p>As of Perl 5.8.1, utf8 also has the &quot;utf8::is_utf8&quot; function.</p>
<p><i>_utf8_on</i></p>

<pre>  _utf8_on(STRING)
</pre>
<p>[INTERNAL] Turns the <i>STRING</i>'s internal UTF8 flag <b>on</b>. The <i>STRING</i> is <i>not</i> checked for containing only well-formed UTF-8. Do not use this unless you <i>know with absolute certainty</i> that the STRING holds only well-formed UTF-8. Returns the previous state of the UTF8 flag (so please don't treat the return value as indicating success or failure), or &quot;undef&quot; if <i>STRING</i> is not a string.</p>
<p><b>NOTE</b>: For security reasons, this function does not work on tainted values.</p>
<p><i>_utf8_off</i></p>

<pre>  _utf8_off(STRING)
</pre>
<p>[INTERNAL] Turns the <i>STRING</i>'s internal UTF8 flag <b>off</b>. Do not use frivolously. Returns the previous state of the UTF8 flag, or &quot;undef&quot; if <i>STRING</i> is not a string. Do not treat the return value as indicative of success or failure, because that isn't what it means: it is only the previous setting.</p>
<p><b>NOTE</b>: For security reasons, this function does not work on tainted values.</p> <h2>UTF-8 vs. utf8 vs. UTF8</h2>
<pre>  ....We now view strings not as sequences of bytes, but as sequences
  of numbers in the range 0 .. 2**32-1 (or in the case of 64-bit
  computers, 0 .. 2**64-1) -- Programming Perl, 3rd ed.
</pre>
<p>That has historically been Perl's notion of UTF-8, as that is how UTF-8 was first conceived by Ken Thompson when he invented it. However, thanks to later revisions to the applicable standards, official UTF-8 is now rather stricter than that. For example, its range is much narrower (0 .. 0x10_FFFF to cover only 21 bits instead of 32 or 64 bits) and some sequences are not allowed, like those used in surrogate pairs, the 31 non-character code points 0xFDD0 .. 0xFDEF, the last two code points in <i>any</i> plane (0x<i>XX</i>_FFFE and 0x<i>XX</i>_FFFF), all non-shortest encodings, etc.</p>
<p>The former default in which Perl would always use a loose interpretation of UTF-8 has now been overruled:</p>

<pre>  From: Larry Wall &lt;larry@wall.org&gt;
  Date: December 04, 2004 11:51:58 JST
  To: perl-unicode@perl.org
  Subject: Re: Make Encode.pm support the real UTF-8
  Message-Id: &lt;20041204025158.GA28754@wall.org&gt;
  On Fri, Dec 03, 2004 at 10:12:12PM +0000, Tim Bunce wrote:
  : I've no problem with 'utf8' being perl's unrestricted uft8 encoding,
  : but &quot;UTF-8&quot; is the name of the standard and should give the
  : corresponding behaviour.
  For what it's worth, that's how I've always kept them straight in my
  head.
  Also for what it's worth, Perl 6 will mostly default to strict but
  make it easy to switch back to lax.
  Larry
</pre>
<p>Got that? As of Perl 5.8.7, <b>&quot;UTF-8&quot;</b> means UTF-8 in its current sense, which is conservative and strict and security-conscious, whereas <b>&quot;utf8&quot;</b> means UTF-8 in its former sense, which was liberal and loose and lax. &quot;Encode&quot; version 2.10 or later thus groks this subtle but critically important distinction between &quot;UTF-8&quot; and &quot;utf8&quot;.</p>

<pre>  encode(&quot;utf8&quot;,  &quot;\x{FFFF_FFFF}&quot;, 1); # okay
  encode(&quot;UTF-8&quot;, &quot;\x{FFFF_FFFF}&quot;, 1); # croaks
</pre>
<p>This distinction is also important for decoding. In the following, $s stores character U+200000, which exceeds UTF-8's allowed range. $s thus stores an invalid Unicode code point:</p>

<pre>  $s = decode(&quot;utf8&quot;, &quot;\xf8\x88\x80\x80\x80&quot;);
</pre>
<p>&quot;UTF-8&quot;, by contrast, will either coerce the input to something valid:</p>

<pre>    $s = decode(&quot;UTF-8&quot;, &quot;\xf8\x88\x80\x80\x80&quot;); # U+FFFD
</pre>
<p>.. or croak:</p>

<pre>    decode(&quot;UTF-8&quot;, &quot;\xf8\x88\x80\x80\x80&quot;, FB_CROAK|LEAVE_SRC);
</pre>
<p>In the &quot;Encode&quot; module, &quot;UTF-8&quot; is actually a canonical name for &quot;utf-8-strict&quot;. That hyphen between the &quot;UTF&quot; and the &quot;8&quot; is critical; without it, &quot;Encode&quot; goes &quot;liberal&quot; and (perhaps overly-)permissive:</p>

<pre>  find_encoding(&quot;UTF-8&quot;)-&gt;name # is 'utf-8-strict'
  find_encoding(&quot;utf-8&quot;)-&gt;name # ditto. names are case insensitive
  find_encoding(&quot;utf_8&quot;)-&gt;name # ditto. &quot;_&quot; are treated as &quot;-&quot;
  find_encoding(&quot;UTF8&quot;)-&gt;name  # is 'utf8'.
</pre>
<p>Perl's internal UTF8 flag is called &quot;UTF8&quot;, without a hyphen. It indicates whether a string is internally encoded as &quot;utf8&quot;, also without a hyphen.</p> <h2>SEE ALSO</h2>
<p>Encode::Encoding, Encode::Supported, Encode::PerlIO, encoding, perlebcdic, &quot;open&quot; in perlfunc, perlunicode, perluniintro, perlunifaq, perlunitut utf8, the Perl Unicode Mailing List &lt;http://lists.perl.org/list/perl-unicode.html&gt;</p> <h2>MAINTAINER</h2>
<p>This project was originated by the late Nick Ing-Simmons and later maintained by Dan Kogai <i>&lt;dankogai@cpan.org&gt;</i>. See AUTHORS for a full list of people involved. For any questions, send mail to <i>&lt;perl-unicode@perl.org&gt;</i> so that we can all share.</p>
<p>While Dan Kogai retains the copyright as a maintainer, credit should go to all those involved. See AUTHORS for a list of those who submitted code to the project.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2014 Dan Kogai <i>&lt;dankogai@cpan.org&gt;</i>.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
