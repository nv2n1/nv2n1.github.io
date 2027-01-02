---
title: "NetSDS::Util::Translit(3)"
name: "netsds-util-translit"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-translit/"
description: "NetSDS::Util::Translit – transliteration routines"
---

<p>NetSDS::Util::Translit – transliteration routines</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Const;
        use NetSDS::Util::Translit;
        # Transliterate cyrillic string
        $trans_string = trans_cyr_lat($cyr_string);
        # Reverse transliteration to russian language
        $rus_string = trans_lat_cyr("Vsem privet", LANG_RU);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Util::Translit&quot; module contains routines for bidirectional cyrillic text transliteration. Now it supports russian and ukrainian languages processing.</p> <h2>EXPORTS</h2>
<dl> 
<dt><b>trans_cyr_lat($text[, </b><b>$lang</b><b>])</b> - transliterate string</dt> 
<dd>Convert text from cyrillic to latin encoding. <p>Language may be set if not default one.</p>  <pre>        $lat = trans_cyr_lat($string);
    </pre> </dd> 
<dt><b>trans_lat_cyr($text[, </b><b>$lang</b><b>])</b> - reverse transliteration</dt> 
<dd>This function transliterate string from latin encoding to cyrillic one. <p>Target language may be set if not default one.</p>  <pre>        $cyr = trans_lat_cyr(&quot;Sam baran&quot;, &quot;ru&quot;);
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>None yet</p> <h2>BUGS</h2>
<p>Unknown yet</p> <h2>TODO</h2>
<p>Implement examples and tests.</p> <h2>SEE ALSO</h2>
<p>Encode, perlunicode</p> <h2>AUTHORS</h2>
<p>Valentyn Solomko &lt;pere@pere.org.ua&gt;</p>
