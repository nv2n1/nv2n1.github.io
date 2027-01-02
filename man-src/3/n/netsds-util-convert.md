---
title: "NetSDS::Util::Convert(3)"
name: "netsds-util-convert"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-convert/"
description: "NetSDS::Util::Convert – data formats conversion functions"
---

<p>NetSDS::Util::Convert – data formats conversion functions</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Util::Convert qw(...);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Util::Convert&quot; module contains miscelaneous functions.</p>
<ul> <li>CLI parameters processing</li> <li>types validation</li> <li>HEX, Base64, URI, BCD encondig</li> <li>UUID processing</li>
</ul> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>conv_conv_str_bcd($str)</b> - convert string to little-endian BCD</dt> 
<dd>This function converts string to little-endian BCD encoding filled with F16 value.</dd> 
<dt><b>conv_chr_hex($char)</b> - encode char to hexadecimal string</dt> 
<dd> <pre>        $hex = conv_chr_hex('a'); # return 61
    </pre> </dd> 
<dt><b>conv_hex_chr($hex)</b> - convert hexadecimal string to character</dt> 
<dd> <pre>        $chr = conv_hex_chr('4A'); # return 'J'
    </pre> </dd> 
<dt><b>conv_str_hex($str)</b> - convert byte string to hexadecimal</dt> 
<dd> <pre>        $str = 'Want hex dump!';
        $hex = conv_hex_str($str);
        print &quot;Hex string: &quot; . $hex;
    </pre> </dd> 
<dt><b>conv_hex_str($string)</b> - convert hex to byte string</dt> 
<dd> <pre>        $hex = '7A686F7061';
        $string = conv_hex_str($hex);
        print &quot;String from hex: &quot; . $string;
    </pre> </dd> 
<dt><b>conv_str_base64($str)</b> - convert string to Base64</dt> 
<dd> <pre>        my $b64 = str_base64(&quot;Hallo, people!&quot;);
    </pre> </dd> 
<dt><b>conv_base64_str($b64)</b> - convert Base64 to string</dt> 
<dd> <pre>        my $str = base64_str($base64_string);
    </pre> </dd> 
<dt><b>conv_str_uri($str)</b> - convert string to URI encoded</dt> 
<dd>Example:  <pre>        my $uri = str_uri(&quot;http://www.google.com/?q=what&quot;);
    </pre> </dd> 
<dt><b>conv_uri_str($uri)</b> - decode URI encoded string</dt> 
<dd>Example:  <pre>        my $str = uri_str($uri_string);
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>None</p> <h2>BUGS</h2>
<p>None</p> <h2>TODO</h2>
<p>1. Add other encodings support</p> <h2>SEE ALSO</h2>
<p>Pod::Usage, Data::UUID</p> <h2>AUTHORS</h2>
<p>Valentyn Solomko &lt;pere@pere.org.ua&gt;</p>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p>
