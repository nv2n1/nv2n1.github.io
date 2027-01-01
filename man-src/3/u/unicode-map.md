---
title: "Unicode::Map(3)"
name: "unicode-map"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-map/"
description: "Unicode::Map – maps charsets from and to utf16 unicode"
---

<p>Unicode::Map – maps charsets from and to utf16 unicode</p> <h2>SYNOPSIS</h2>
<pre><code>use Unicode::Map();
$Map = new Unicode::Map("ISO-8859-1");</code></pre><p>$utf16 = $Map -&gt; to_unicode ("Hello world!"); =&gt; $utf16 == "\0H\0e\0l\0l\0o\0 \0w\0o\0r\0l\0d\0!"</p><p>$locale = $Map -&gt; from_unicode ($utf16); =&gt; $locale == "Hello world!"</p><p>A more detailed description below.</p><p>2do: short note about perl's Unicode perspectives.</p><h2>DESCRIPTION</h2>
<p>This module converts strings from and to 2-byte Unicode UCS2 format. All mappings happen via 2 byte UTF16 encodings, not via 1 byte UTF8 encoding. To transform these use Unicode::String.</p>
<p>For historical reasons this module coexists with Unicode::Map8. Please use Unicode::Map8 unless you need to care for two byte character sets, e.g. chinese GB2312. Anyway, if you stick to the basic functionality (see documentation) you can use both modules equivalently.</p>
<p>Practically this module will disappear from earth sooner or later as Unicode mapping support needs somehow to get into perl's core. If you like to work on this field please don't hesitate contacting Gisle Aas!</p>
<p>This module can't deal directly with utf8. Use Unicode::String to convert utf8 to utf16 and vice versa.</p>
<p>Character mapping is according to the data of binary mapfiles in Unicode::Map hierarchy. Binary mapfiles can also be created with this module, enabling you to install own specific character sets. Refer to mkmapfile or file REGISTRY in the Unicode::Map hierarchy.</p> <h2>CONVERSION METHODS</h2>
<p>Probably these are the only methods you will need from this module. Their usage is compatible with Unicode::Map8.</p>
<dl> 
<dt>new</dt> 
<dd><i>$Map</i><i></i> = new Unicode::Map(&quot;GB2312-80&quot;) <p>Returns a new Map object for GB2312-80 encoding.</p> </dd> 
<dt>from_unicode</dt> 
<dd><i>$dest</i><i></i> = <i></i><i>$Map</i><i></i> -&gt; from_unicode (<i></i><i>$src</i><i></i>) <p>Creates a string in locale charset representation from utf16 encoded string <i>$src</i><i></i>.</p> </dd> 
<dt>to_unicode</dt> 
<dd><i>$dest</i><i></i> = <i></i><i>$Map</i><i></i> -&gt; to_unicode (<i></i><i>$src</i><i></i>) <p>Creates a string in utf16 representation from <i>$src</i><i></i>.</p> </dd> 
<dt>to8</dt> 
<dd>Alias for <i>from_unicode</i>. For compatibility with Unicode::Map8</dd> 
<dt>to16</dt> 
<dd>Alias for <i>to_unicode</i>. For compatibility with Unicode::Map8</dd>
</dl> <h2>WARNINGS</h2>
<p>You can demand Unicode::Map to issue warnings at deprecated or incompatible usage with the constants WARN_DEFAULT, WARN_DEPRECATION or WARN_COMPATIBILITY. The latter both can be ored together.</p>
<dl> 
<dt>No special warnings:</dt> 
<dd>$Unicode::Map::WARNINGS = Unicode::Map::WARN_DEFAULT</dd> 
<dt>Warnings for deprecated usage:</dt> 
<dd>$Unicode::Map::WARNINGS = Unicode::Map::WARN_DEPRECATION</dd> 
<dt>Warnings for incompatible usage:</dt> 
<dd>$Unicode::Map::WARNINGS = Unicode::Map::WARN_COMPATIBILITY</dd>
</dl> <h2>MAINTAINANCE METHODS</h2>
<p><i>Note:</i> These methods are solely for the maintainance of Unicode::Map. Using any of these methods will lead to programs incompatible with Unicode::Map8.</p>
<dl> 
<dt>alias</dt> 
<dd><i>@list</i><i></i> = <i></i><i>$Map</i><i></i> -&gt; alias (<i></i><i>$csid</i><i></i>) <p>Returns a list of alias names of character set <i>$csid</i><i></i>.</p> </dd> 
<dt>mapping</dt> 
<dd><i>$path</i><i></i> = <i></i><i>$Map</i><i></i> -&gt; mapping (<i></i><i>$csid</i><i></i>) <p>Returns the absolute path of binary character mapping for character set <i>$csid</i><i></i> according to REGISTRY file of Unicode::Map.</p> </dd> 
<dt>id</dt> 
<dd><i>$real_id</i><i></i>||&quot;&quot; = <i></i><i>$Map</i><i></i> -&gt; id (<i></i><i>$test_id</i><i></i>) <p>Returns a valid character set identifier <i>$real_id</i><i></i>, if <i></i><i>$test_id</i><i></i> is a valid character set name or alias name according to REGISTRY file of Unicode::Map.</p> </dd> 
<dt>ids</dt> 
<dd><i>@ids</i><i></i> = <i></i><i>$Map</i><i></i> -&gt; <b>ids()</b> <p>Returns a list of all character set names defined in REGISTRY file.</p> </dd> 
<dt>read_text_mapping</dt> 
<dd>1||0 = <i>$Map</i><i></i> -&gt; read_text_mapping (<i></i><i>$csid</i><i></i>, <i></i><i>$path</i><i></i>, <i></i><i>$style</i><i></i>) <p>Read a text mapping of style <i>$style</i><i></i> named <i></i><i>$csid</i><i></i> from filename <i></i><i>$path</i><i></i>. The mapping then can be saved to a file with method: write_binary_mapping. &lt;$style&gt; can be:</p>  <pre> style          description
 &quot;unicode&quot;    A text mapping as of ftp://ftp.unicode.org/MAPPINGS/
 &quot;&quot;           Same as &quot;unicode&quot;
 &quot;reverse&quot;    Similar to unicode, but both columns are switched
 &quot;keld&quot;       A text mapping as of ftp://dkuug.dk/i18n/charmaps/
    </pre> </dd> 
<dt>src</dt> 
<dd><i>$path</i><i></i> = <i></i><i>$Map</i><i></i> -&gt; src (<i></i><i>$csid</i><i></i>) <p>Returns the path of textual character mapping for character set <i>$csid</i><i></i> according to REGISTRY file of Unicode::Map.</p> </dd> 
<dt>style</dt> 
<dd><i>$path</i><i></i> = <i></i><i>$Map</i><i></i> -&gt; style (<i></i><i>$csid</i><i></i>) <p>Returns the style of textual character mapping for character set <i>$csid</i><i></i> according to REGISTRY file of Unicode::Map.</p> </dd> 
<dt>write_binary_mapping</dt> 
<dd>1||0 = <i>$Map</i><i></i> -&gt; write_binary_mapping (<i></i><i>$csid</i><i></i>, <i></i><i>$path</i><i></i>) <p>Stores a mapping that has been loaded via method read_text_mapping in file <i>$path</i><i></i>.</p> </dd>
</dl> <h2>DEPRECATED METHODS</h2>
<p>Some functionality is no longer promoted.</p>
<dl> 
<dt>noise</dt> 
<dd>Deprecated! Don't use any longer.</dd> 
<dt>reverse_unicode</dt> 
<dd>Deprecated! Use Unicode::String::byteswap instead.</dd>
</dl> <h2>BINARY MAPPINGS</h2>
<p>Structure of binary Mapfiles</p>
<p>Unicode character mapping tables have sequences of sequential key and sequential value codes. This property is used to crunch the maps easily. n (0&lt;n&lt;256) sequential characters are represented as a bytecount n and the first character code key_start. For these subsequences the according value sequences are crunched together, also. The value 0 is used to start an extended information block (that is just partially implemented, though).</p>
<p>One could think of two ways to make a binary mapfile. First method would be first to write a list of all key codes, and then to write a list of all value codes. Second method, used here, appends to all partial key code lists the according crunched value code lists. This makes value codes a little bit closer to key codes.</p>
<p><b>Note: the file format is still in a very liquid state. Neither rely on</b> <b>that it will stay as this, nor that the description is bugless, nor that</b> <b>all features are implemented.</b></p>
<p>STRUCTURE:</p>
<dl> 
<dt>&lt;main&gt;:</dt> 
<dd> <pre>   offset  structure     value
   0x00    word          0x27b8   (magic)
   0x02    @(&lt;extended&gt; || &lt;submapping&gt;)
    </pre> <p>The mapfile ends with extended mode &lt;end&gt; in main stream.</p> </dd> 
<dt>&lt;submapping&gt;:</dt> 
<dd> <pre>   0x00    byte != 0     charsize1 (bits)
   0x01    byte          n1 number of chars for one entry
   0x02    byte          charsize2 (bits)
   0x03    byte          n2 number of chars for one entry
   0x04    @(&lt;extended&gt; || &lt;key_seq&gt; || &lt;key_val_seq)
   bs1=int((charsize1+7)/8), bs2=int((charsize2+7)/8)
    </pre> <p>One submapping ends when &lt;mapend&gt; entry occurs.</p> </dd> 
<dt>&lt;key_val_seq&gt;:</dt> 
<dd> <pre>   0x00    size=0|1|2|4  n, number of sequential characters 
   size    bs1           key1
   +bs1    bs2           value1
   +bs2    bs1           key2
   +bs1    bs2           value2
   ...
    </pre> <p>key_val_seq ends, if either file ends (n = infinite mode) or n pairs are read.</p> </dd> 
<dt>&lt;key_seq&gt;:</dt> 
<dd> <pre>   0x00    byte          n, number of sequential characters 
   0x01    bs1           key_start, first character of sequence
   1+bs1   @(&lt;extended&gt; || &lt;val_seq&gt;)
    </pre> <p>A key sequence starts with a byte count telling how long the sequence is. It is followed by the key start code. After this comes a list of value sequences. The list of value sequences ends, if sum(m) equals n.</p> </dd> 
<dt>&lt;val_seq&gt;:</dt> 
<dd> <pre>   0x00    byte          m, number of sequential characters
   0x01    bs2           val_start, first character of sequence
    </pre> </dd> 
<dt>&lt;extended&gt;:</dt> 
<dd> <pre>   0x00    byte          0
   0x01    byte          ftype
   0x02    byte          fsize, size of following structure
   0x03    fsize bytes   something
    </pre> <p>For future extensions or private use one can insert here 1..255 byte long streams. ftype can have values 30..255, values 0..29 are reserved. Modi are not fully defined now and could change. They will be explained later.</p> </dd>
</dl> <h2>TO BE DONE</h2>
<ul> <li>Something clever, when a character has no translation.</li> <li>Direct charset -&gt; charset mapping.</li> <li>Better performance.</li> <li>Support for mappings according to RFC 1345.</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>File &quot;REGISTRY&quot; and binary mappings in directory &quot;Unicode/Map&quot; of your perl library path</li> <li><b><a href="/docs/linux/man/1-recode/">recode</a></b>(1), <b><a href="/docs/linux/man/1-map/">map</a></b>(1), <b><a href="/docs/linux/man/1-mkmapfile/">mkmapfile</a></b>(1), <b>Unicode::Map</b>(3), <b>Unicode::Map8</b>(3), <b>Unicode::String</b>(3), <b>Unicode::CharName</b>(3), <b>mirrorMappings</b>(1)</li> <li>RFC 1345</li> <li>Mappings at Unicode consortium ftp://ftp.unicode.org/MAPPINGS/</li> <li>Registrated Internet character sets ftp://dkuug.dk/i18n/charmaps/</li> <li>2do: more references</li>
</ul> <h2>AUTHOR</h2>
<p>Martin Schwartz &lt;<i>martin@nacho.de</i>&gt;</p>
