---
title: "MIME::Charset(3)"
name: "mime-charset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-charset/"
description: "MIME::Charset – Charset Information for MIME"
---

<p>MIME::Charset – Charset Information for MIME</p> <h2>SYNOPSIS</h2>
<pre><code>    use MIME::Charset:
    $charset = MIME::Charset-&gt;new("euc-jp");</code></pre><p>Getting charset information:</p><pre><code>    $benc = $charset-&gt;body_encoding; # e.g. "Q"
    $cset = $charset-&gt;as_string; # e.g. "US-ASCII"
    $henc = $charset-&gt;header_encoding; # e.g. "S"
    $cset = $charset-&gt;output_charset; # e.g. "ISO-2022-JP"</code></pre><p>Translating text data:</p><pre><code>    ($text, $charset, $encoding) =
        $charset-&gt;header_encode(
           "\xc9\xc2\xc5\xaa\xc0\xde\xc3\xef\xc5\xaa".
           "\xc7\xd1\xca\xaa\xbd\xd0\xce\xcf\xb4\xef",
           Charset =&gt; 'euc-jp');
    # ...returns e.g. (&lt;converted&gt;, "ISO-2022-JP", "B").
    ($text, $charset, $encoding) =
        $charset-&gt;body_encode(
            "Collectioneur path\xe9tiquement ".
            "\xe9clectique de d\xe9chets",
            Charset =&gt; 'latin1');
    # ...returns e.g. (&lt;original&gt;, "ISO-8859-1", "QUOTED-PRINTABLE").
    $len = $charset-&gt;encoded_header_len(
        "Perl\xe8\xa8\x80\xe8\xaa\x9e",
        Charset =&gt; 'utf-8',
        Encoding =&gt; "b");
    # ...returns e.g. 28.</code></pre><p>Manipulating module defaults:</p><pre><code>    MIME::Charset::alias("csEUCKR", "euc-kr");
    MIME::Charset::default("iso-8859-1");
    MIME::Charset::fallback("us-ascii");</code></pre><p>Non-OO functions (may be deprecated in near future):</p><pre><code>    use MIME::Charset qw(:info);
    $benc = body_encoding("iso-8859-2"); # "Q"
    $cset = canonical_charset("ANSI X3.4-1968"); # "US-ASCII"
    $henc = header_encoding("utf-8"); # "S"
    $cset = output_charset("shift_jis"); # "ISO-2022-JP"
    use MIME::Charset qw(:trans);
    ($text, $charset, $encoding) =
        header_encode(
           "\xc9\xc2\xc5\xaa\xc0\xde\xc3\xef\xc5\xaa".
           "\xc7\xd1\xca\xaa\xbd\xd0\xce\xcf\xb4\xef",
           "euc-jp");
    # ...returns (&lt;converted&gt;, "ISO-2022-JP", "B");
    ($text, $charset, $encoding) =
        body_encode(
            "Collectioneur path\xe9tiquement ".
            "\xe9clectique de d\xe9chets",
            "latin1");
    # ...returns (&lt;original&gt;, "ISO-8859-1", "QUOTED-PRINTABLE");
    $len = encoded_header_len(
        "Perl\xe8\xa8\x80\xe8\xaa\x9e", "b", "utf-8"); # 28</code></pre><h2>DESCRIPTION</h2>
<p>MIME::Charset provides information about character sets used for MIME messages on Internet.</p> <h3>Definitions</h3>
<p>The <b>charset</b> is ``character set'' used in MIME to refer to a method of converting a sequence of octets into a sequence of characters. It includes both concepts of ``coded character set'' (CCS) and ``character encoding scheme'' (CES) of ISO/IEC.</p>
<p>The <b>encoding</b> is that used in MIME to refer to a method of representing a body part or a header body as sequence(s) of printable US-ASCII characters.</p> <h3>Constructor</h3>
<dl> 
<dt>$charset = MIME::Charset-&gt;new([CHARSET [, OPTS]])</dt> 
<dd>Create charset object. <p>OPTS may accept following key-value pair. <b>NOTE</b>: When Unicode/multibyte support is disabled (see &quot;USE_ENCODE&quot;), conversion will not be performed. So this option do not have any effects.</p> </dd>
</dl> <dl> 
<dt>Mapping =&gt; MAPTYPE</dt> 
<dd>Whether to extend mappings actually used for charset names or not. &quot;EXTENDED&quot; uses extended mappings. &quot;STANDARD&quot; uses standardized strict mappings. Default is &quot;EXTENDED&quot;.</dd>
</dl>  <h3>Getting Information of Charsets</h3>
<dl> 
<dt>$charset-&gt;body_encoding</dt> 
 
<dt>body_encoding CHARSET</dt> 
<dd>Get recommended transfer-encoding of CHARSET for message body. <p>Returned value will be one of &quot;B&quot; (BASE64), &quot;Q&quot; (QUOTED-PRINTABLE), &quot;S&quot; (shorter one of either) or &quot;undef&quot; (might not be transfer-encoded; either 7BIT or 8BIT). This may not be same as encoding for message header.</p> </dd> 
<dt>$charset-&gt;as_string</dt> 
 
<dt>canonical_charset CHARSET</dt> 
<dd>Get canonical name for charset.</dd> 
<dt>$charset-&gt;decoder</dt> 
<dd>Get &quot;Encode::Encoding&quot; object to decode strings to Unicode by charset. If charset is not specified or not known by this module, undef will be returned.</dd> 
<dt>$charset-&gt;dup</dt> 
<dd>Get a copy of charset object.</dd> 
<dt>$charset-&gt;encoder([CHARSET])</dt> 
<dd>Get &quot;Encode::Encoding&quot; object to encode Unicode string using compatible charset recommended to be used for messages on Internet. <p>If optional CHARSET is specified, replace encoder (and output charset name) of $charset object with those of CHARSET, therefore, $charset object will be a converter between original charset and new CHARSET.</p> </dd> 
<dt>$charset-&gt;header_encoding</dt> 
 
<dt>header_encoding CHARSET</dt> 
<dd>Get recommended encoding scheme of CHARSET for message header. <p>Returned value will be one of &quot;B&quot;, &quot;Q&quot;, &quot;S&quot; (shorter one of either) or &quot;undef&quot; (might not be encoded). This may not be same as encoding for message body.</p> </dd> 
<dt>$charset-&gt;output_charset</dt> 
 
<dt>output_charset CHARSET</dt> 
<dd>Get a charset which is compatible with given CHARSET and is recommended to be used for MIME messages on Internet (if it is known by this module). <p>When Unicode/multibyte support is disabled (see &quot;USE_ENCODE&quot;), this function will simply return the result of &quot;canonical_charset&quot;.</p> </dd>
</dl> <h3>Translating Text Data</h3>
<dl> 
<dt>$charset-&gt;body_encode(STRING [, OPTS])</dt> 
 
<dt>body_encode STRING, CHARSET [, OPTS]</dt> 
<dd>Get converted (if needed) data of STRING and recommended transfer-encoding of that data for message body. CHARSET is the charset by which STRING is encoded. <p>OPTS may accept following key-value pairs. <b>NOTE</b>: When Unicode/multibyte support is disabled (see &quot;USE_ENCODE&quot;), conversion will not be performed. So these options do not have any effects.</p> </dd>
</dl> <dl> 
<dt>Detect7bit =&gt; YESNO</dt> 
<dd>Try auto-detecting 7-bit charset when CHARSET is not given. Default is &quot;YES&quot;.</dd> 
<dt>Replacement =&gt; REPLACEMENT</dt> 
<dd>Specifies error handling scheme. See &quot;Error Handling&quot;.</dd>
</dl> <p>3-item list of (<i>converted string</i>, <i>charset for output</i>, <i>transfer-encoding</i>) will be returned. <i>Transfer-encoding</i> will be either &quot;BASE64&quot;, &quot;QUOTED-PRINTABLE&quot;, &quot;7BIT&quot; or &quot;8BIT&quot;. If <i>charset for output</i> could not be determined and <i>converted string</i> contains non-ASCII byte(s), <i>charset for output</i> will be &quot;undef&quot; and <i>transfer-encoding</i> will be &quot;BASE64&quot;. <i>Charset for output</i> will be &quot;US-ASCII&quot; if and only if string does not contain any non-ASCII bytes.</p> <dl> 
<dt>$charset-&gt;decode(STRING [,CHECK])</dt> 
<dd>Decode STRING to Unicode. <p><b>Note</b>: When Unicode/multibyte support is disabled (see &quot;USE_ENCODE&quot;), this function will die.</p> </dd> 
<dt>detect_7bit_charset STRING</dt> 
<dd>Guess 7-bit charset that may encode a string STRING. If STRING contains any 8-bit bytes, &quot;undef&quot; will be returned. Otherwise, Default Charset will be returned for unknown charset.</dd> 
<dt>$charset-&gt;encode(STRING [, CHECK])</dt> 
<dd>Encode STRING (Unicode or non-Unicode) using compatible charset recommended to be used for messages on Internet (if this module knows it). Note that string will be decoded to Unicode then encoded even if compatible charset was equal to original charset. <p><b>Note</b>: When Unicode/multibyte support is disabled (see &quot;USE_ENCODE&quot;), this function will die.</p> </dd> 
<dt>$charset-&gt;encoded_header_len(STRING [, ENCODING])</dt> 
 
<dt>encoded_header_len STRING, ENCODING, CHARSET</dt> 
<dd>Get length of encoded STRING for message header (without folding). <p>ENCODING may be one of &quot;B&quot;, &quot;Q&quot; or &quot;S&quot; (shorter one of either &quot;B&quot; or &quot;Q&quot;).</p> </dd> 
<dt>$charset-&gt;header_encode(STRING [, OPTS])</dt> 
 
<dt>header_encode STRING, CHARSET [, OPTS]</dt> 
<dd>Get converted (if needed) data of STRING and recommended encoding scheme of that data for message headers. CHARSET is the charset by which STRING is encoded. <p>OPTS may accept following key-value pairs. <b>NOTE</b>: When Unicode/multibyte support is disabled (see &quot;USE_ENCODE&quot;), conversion will not be performed. So these options do not have any effects.</p> </dd>
</dl> <dl> 
<dt>Detect7bit =&gt; YESNO</dt> 
<dd>Try auto-detecting 7-bit charset when CHARSET is not given. Default is &quot;YES&quot;.</dd> 
<dt>Replacement =&gt; REPLACEMENT</dt> 
<dd>Specifies error handling scheme. See &quot;Error Handling&quot;.</dd>
</dl> <p>3-item list of (<i>converted string</i>, <i>charset for output</i>, <i>encoding scheme</i>) will be returned. <i>Encoding scheme</i> will be either &quot;B&quot;, &quot;Q&quot; or &quot;undef&quot; (might not be encoded). If <i>charset for output</i> could not be determined and <i>converted string</i> contains non-ASCII byte(s), <i>charset for output</i> will be &quot;8BIT&quot; (this is <i>not</i> charset name but a special value to represent unencodable data) and <i>encoding scheme</i> will be &quot;undef&quot; (should not be encoded). <i>Charset for output</i> will be &quot;US-ASCII&quot; if and only if string does not contain any non-ASCII bytes.</p> <dl> 
<dt>$charset-&gt;undecode(STRING [,CHECK])</dt> 
<dd>Encode Unicode string STRING to byte string by input charset of $charset. This is equivalent to &quot;$charset-&gt;decoder-&gt;encode()&quot;. <p><b>Note</b>: When Unicode/multibyte support is disabled (see &quot;USE_ENCODE&quot;), this function will die.</p> </dd>
</dl> <h3>Manipulating Module Defaults</h3>
<dl> 
<dt>alias ALIAS [, CHARSET]</dt> 
<dd>Get/set charset alias for canonical names determined by &quot;canonical_charset&quot;. <p>If CHARSET is given and isn't false, ALIAS will be assigned as an alias of CHARSET. Otherwise, alias won't be changed. In both cases, current charset name that ALIAS is assigned will be returned.</p> </dd> 
<dt>default [CHARSET]</dt> 
<dd>Get/set default charset. <p><b>Default charset</b> is used by this module when charset context is unknown. Modules using this module are recommended to use this charset when charset context is unknown or implicit default is expected. By default, it is &quot;US-ASCII&quot;.</p> <p>If CHARSET is given and isn't false, it will be set to default charset. Otherwise, default charset won't be changed. In both cases, current default charset will be returned.</p> <p><b>NOTE</b>: Default charset <i>should not</i> be changed.</p> </dd> 
<dt>fallback [CHARSET]</dt> 
<dd>Get/set fallback charset. <p><b>Fallback charset</b> is used by this module when conversion by given charset is failed and &quot;FALLBACK&quot; error handling scheme is specified. Modules using this module may use this charset as last resort of charset for conversion. By default, it is &quot;UTF-8&quot;.</p> <p>If CHARSET is given and isn't false, it will be set to fallback charset. If CHARSET is &quot;NONE&quot;, fallback charset will be undefined. Otherwise, fallback charset won't be changed. In any cases, current fallback charset will be returned.</p> <p><b>NOTE</b>: It <i>is</i> useful that &quot;US-ASCII&quot; is specified as fallback charset, since result of conversion will be readable without charset information.</p> </dd> 
<dt>recommended CHARSET [, HEADERENC, BODYENC [, ENCCHARSET]]</dt> 
<dd>Get/set charset profiles. <p>If optional arguments are given and any of them are not false, profiles for CHARSET will be set by those arguments. Otherwise, profiles won't be changed. In both cases, current profiles for CHARSET will be returned as 3-item list of (HEADERENC, BODYENC, ENCCHARSET).</p> <p>HEADERENC is recommended encoding scheme for message header. It may be one of &quot;B&quot;, &quot;Q&quot;, &quot;S&quot; (shorter one of either) or &quot;undef&quot; (might not be encoded).</p> <p>BODYENC is recommended transfer-encoding for message body. It may be one of &quot;B&quot;, &quot;Q&quot;, &quot;S&quot; (shorter one of either) or &quot;undef&quot; (might not be transfer-encoded).</p> <p>ENCCHARSET is a charset which is compatible with given CHARSET and is recommended to be used for MIME messages on Internet. If conversion is not needed (or this module doesn't know appropriate charset), ENCCHARSET is &quot;undef&quot;.</p> <p><b>NOTE</b>: This function in the future releases can accept more optional arguments (for example, properties to handle character widths, line folding behavior, ...). So format of returned value may probably be changed. Use &quot;header_encoding&quot;, &quot;body_encoding&quot; or &quot;output_charset&quot; to get particular profile.</p> </dd>
</dl> <h3>Constants</h3>
<dl> 
<dt>USE_ENCODE</dt> 
<dd>Unicode/multibyte support flag. Non-empty string will be set when Unicode and multibyte support is enabled. Currently, this flag will be non-empty on Perl 5.7.3 or later and empty string on earlier versions of Perl.</dd>
</dl> <h3>Error Handling</h3>
<p>&quot;body_encode&quot; and &quot;header_encode&quot; accept following &quot;Replacement&quot; options:</p>
<dl> 
<dt>&quot;DEFAULT&quot;</dt> 
<dd>Put a substitution character in place of a malformed character. For UCM-based encodings, &lt;subchar&gt; will be used.</dd> 
<dt>&quot;FALLBACK&quot;</dt> 
<dd>Try &quot;DEFAULT&quot; scheme using <i>fallback charset</i> (see &quot;fallback&quot;). When fallback charset is undefined and conversion causes error, code will die on error with an error message.</dd> 
<dt>&quot;CROAK&quot;</dt> 
<dd>Code will die on error immediately with an error message. Therefore, you should trap the fatal error with eval{} unless you really want to let it die on error. Synonym is &quot;STRICT&quot;.</dd> 
<dt>&quot;PERLQQ&quot;</dt> 
 
<dt>&quot;HTMLCREF&quot;</dt> 
 
<dt>&quot;XMLCREF&quot;</dt> 
<dd>Use &quot;FB_PERLQQ&quot;, &quot;FB_HTMLCREF&quot; or &quot;FB_XMLCREF&quot; scheme defined by Encode module.</dd> 
<dt>numeric values</dt> 
<dd>Numeric values are also allowed. For more details see &quot;Handling Malformed Data&quot; in Encode.</dd>
</dl>
<p>If error handling scheme is not specified or unknown scheme is specified, &quot;DEFAULT&quot; will be assumed.</p> <h3>Configuration File</h3>
<p>Built-in defaults for option parameters can be overridden by configuration file: <i>MIME/Charset/Defaults.pm</i>. For more details read <i>MIME/Charset/Defaults.pm.sample</i>.</p> <h2>VERSION</h2>
<p>Consult $VERSION variable.</p>
<p>Development versions of this module may be found at &lt;http://hatuka.nezumi.nu/repos/MIME-Charset/&gt;.</p> <h3>Incompatible Changes</h3>
<dl> 
<dt>Release 1.001</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>new()</b> method returns an object when CHARSET argument is not specified.</dd>
</dl> 
<dl> 
<dt>Release 1.005</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Restrict characters in encoded-word according to RFC 2047 section 5 (3). This also affects return value of <b>encoded_header_len()</b> method.</dd>
</dl> 
<dl> 
<dt>Release 1.008.2</dt> 

</dl> <ul> <li><b>body_encoding()</b> method may also returns &quot;S&quot;.</li> <li>Return value of <b>body_encode()</b> method for UTF-8 may include &quot;QUOTED-PRINTABLE&quot; encoding item that in earlier versions was fixed to &quot;BASE64&quot;.</li>
</ul>  <h2>SEE ALSO</h2>
<p>Multipurpose Internet Mail Extensions (MIME).</p> <h2>AUTHOR</h2>
<p>Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2017 Hatuka*nezumi - IKEDA Soji. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
