---
title: "MIME::WordDecoder(3)"
name: "mime-worddecoder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-worddecoder/"
description: "MIME::WordDecoder – decode RFC 2047 encoded words to a local representation"
---

<p>MIME::WordDecoder – decode RFC 2047 encoded words to a local representation</p>
<p>WARNING: Most of this module is deprecated and may disappear. The only function you should use for MIME decoding is &quot;mime_to_perl_string&quot;.</p> <h2>SYNOPSIS</h2>
<p>See MIME::Words for the basics of encoded words. See "DESCRIPTION" for how this class works.</p><pre><code>    use MIME::WordDecoder;
    ### Get the default word-decoder (used by unmime()):
    $wd = default MIME::WordDecoder;
    ### Get a word-decoder which maps to ISO-8859-1 (Latin1):
    $wd = supported MIME::WordDecoder "ISO-8859-1";
    ### Decode a MIME string (e.g., into Latin1) via the default decoder:
    $str = $wd-&gt;decode('To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld&gt;');
    ### Decode a string using the default decoder, non-OO style:
    $str = unmime('To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld&gt;');
    ### Decode a string to an internal Perl string, non-OO style
    ### The result is likely to have the UTF8 flag ON.
    $str = mime_to_perl_string('To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld&gt;');</code></pre><h2>DESCRIPTION</h2>
<p>WARNING: Most of this module is deprecated and may disappear. It duplicates (badly) the function of the standard 'Encode' module. The only function you should rely on is mime_to_perl_string.</p>
<p>A MIME::WordDecoder consists, fundamentally, of a hash which maps a character set name (US-ASCII, ISO-8859-1, etc.) to a subroutine which knows how to take bytes in that character set and turn them into the target string representation. Ideally, this target representation would be Unicode, but we don't want to overspecify the translation that takes place: if you want to convert MIME strings directly to Big5, that's your own decision.</p>
<p>The subroutine will be invoked with two arguments: DATA (the data in the given character set), and CHARSET (the upcased character set name).</p>
<p>For example:</p>

<pre>    ### Keep 7-bit characters as-is, convert 8-bit characters to '#':
    sub keep7bit {
        local $_ = shift;
        tr/\x00-\x7F/#/c;
        $_;
    }
</pre>
<p>Here's a decoder which uses that:</p>

<pre>   ### Construct a decoder:
   $wd = MIME::WordDecoder-&gt;new({'US-ASCII'   =&gt; &quot;KEEP&quot;,   ### sub { $_[0] }
                                 'ISO-8859-1' =&gt; \&amp;keep7bit,
                                 'ISO-8859-2' =&gt; \&amp;keep7bit,
                                 'Big5'       =&gt; &quot;WARN&quot;,
                                 '*'          =&gt; &quot;DIE&quot;});
   ### Convert some MIME text to a pure ASCII string...
   $ascii = $wd-&gt;decode('To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld&gt;');
   ### ...which will now hold: &quot;To: Keld J#rn Simonsen &lt;keld&gt;&quot;
</pre>
<p>The UTF-8 built-in decoder decodes everything into Perl's internal string format, possibly turning on the internal UTF8 flag. Use it like this:</p>

<pre>    $wd = supported MIME::WordDecoder 'UTF-8';
    $perl_string = $wd-&gt;decode('To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld&gt;');
    # perl_string will be a valid UTF-8 string with the &quot;UTF8&quot; flag set.
</pre>
<p>Generally, you should use the UTF-8 decoder in preference to &quot;unmime&quot;.</p> <h2>PUBLIC INTERFACE</h2>
<dl> 
<dt>default [DECODER]</dt> 
<dd><i>Class method.</i> Get/set the default DECODER object.</dd> 
<dt>supported CHARSET, [DECODER]</dt> 
<dd><i>Class method.</i> If just CHARSET is given, returns a decoder object which maps data into that character set (the character set is forced to all-uppercase).  <pre>    $wd = supported MIME::WordDecoder &quot;ISO-8859-1&quot;;
    </pre> <p>If DECODER is given, installs such an object:</p>  <pre>    MIME::WordDecoder-&gt;supported(&quot;ISO-8859-1&quot; =&gt;
                                 (new MIME::WordDecoder::ISO_8859 &quot;1&quot;));
    </pre> <p>You should not override this method.</p> </dd> 
<dt>new [\@HANDLERS]</dt> 
<dd><i>Class method, constructor.</i> If \@HANDLERS is given, then @HANDLERS is passed to <b>handler()</b> to initialize the internal map.</dd> 
<dt>handler CHARSET=&gt;\&amp;SUBREF, ...</dt> 
<dd><i>Instance method.</i> Set the handler SUBREF for a given CHARSET, for as many pairs as you care to supply. <p>When performing the translation of a MIME-encoded string, a given SUBREF will be invoked when translating a block of text in character set CHARSET. The subroutine will be invoked with the following arguments:</p>  <pre>    DATA    - the data in the given character set.
    CHARSET - the upcased character set name, which may prove useful
              if you are using the same SUBREF for multiple CHARSETs.
    DECODER - the decoder itself, if it contains configuration information
              that your handler function needs.
    </pre> <p>For example:</p>  <pre>    $wd = new MIME::WordDecoder;
    $wd-&gt;handler('US-ASCII'   =&gt; &quot;KEEP&quot;);
    $wd-&gt;handler('ISO-8859-1' =&gt; \&amp;handle_latin1,
                 'ISO-8859-2' =&gt; \&amp;handle_latin1,
                 '*'          =&gt; &quot;DIE&quot;);
    </pre> <p>Notice that, much as with %SIG, the SUBREF can also be taken from a set of special keywords:</p>  <pre>   KEEP     Pass data through unchanged.
   IGNORE   Ignore data in this character set, without warning.
   WARN     Ignore data in this character set, with warning.
   DIE      Fatal exception with &quot;can't handle character set&quot; message.
    </pre> <p>The subroutine for the special CHARSET of 'raw' is used for raw (non-MIME-encoded) text, which is supposed to be US-ASCII. The handler for 'raw' defaults to whatever was specified for 'US-ASCII' at the time of construction.</p> <p>The subroutine for the special CHARSET of '*' is used for any unrecognized character set. The default action for '*' is WARN.</p> </dd> 
<dt>decode STRING</dt> 
<dd><i>Instance method.</i> Decode a STRING which might contain MIME-encoded components into a local representation (e.g., UTF-8, etc.).</dd> 
<dt>unmime STRING</dt> 
<dd><i>Function, exported.</i> Decode the given STRING using the <b>default()</b> decoder. See <b>default()</b>. <p>You should consider using the UTF-8 decoder instead. It decodes MIME strings into Perl's internal string format.</p> </dd> 
<dt>mime_to_perl_string</dt> 
<dd><i>Function, exported.</i> Decode the given STRING into an internal Perl Unicode string. You should use this function in preference to all others. <p>The result of mime_to_perl_string is likely to have Perl's UTF8 flag set.</p> </dd>
</dl> <h2>SUBCLASSES</h2>
<dl> 
<dt>MIME::WordDecoder::ISO_8859</dt> 
<dd>A simple decoder which keeps US-ASCII and the 7-bit characters of ISO-8859 character sets and UTF8, and also keeps 8-bit characters from the indicated character set.  <pre>    ### Construct:
    $wd = new MIME::WordDecoder::ISO_8859 2;    ### ISO-8859-2
    ### What to translate unknown characters to (can also use empty):
    ### Default is &quot;?&quot;.
    $wd-&gt;unknown(&quot;?&quot;);
    ### Collapse runs of unknown characters to a single unknown()?
    ### Default is false.
    $wd-&gt;collapse(1);
    </pre> <p>According to <b>http://czyborra.com/charsets/iso8859.html</b> (ca. November 2000):</p> <p>ISO 8859 is a full series of 10 (and soon even more) standardized multilingual single-byte coded (8bit) graphic character sets for writing in alphabetic languages:</p>  <pre>    1. Latin1 (West European)
    2. Latin2 (East European)
    3. Latin3 (South European)
    4. Latin4 (North European)
    5. Cyrillic
    6. Arabic
    7. Greek
    8. Hebrew
    9. Latin5 (Turkish)
   10. Latin6 (Nordic)
    </pre> <p>The ISO 8859 charsets are not even remotely as complete as the truly great Unicode but they have been around and usable for quite a while (first registered Internet charsets for use with MIME) and have already offered a major improvement over the plain 7bit US-ASCII.</p> <p>Characters 0 to 127 are always identical with US-ASCII and the positions 128 to 159 hold some less used control characters: the so-called C1 set from ISO 6429.</p> </dd> 
<dt>MIME::WordDecoder::US_ASCII</dt> 
<dd>A subclass of the ISO-8859-1 decoder which discards 8-bit characters. You're probably better off using ISO-8859-1.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MIME::Tools</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (dianne@skoll.ca)</p>
