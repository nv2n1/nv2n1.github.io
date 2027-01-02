---
title: "NetSDS::Util::String(3)"
name: "netsds-util-string"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-string/"
description: "NetSDS::Util::String – string prcessing routines"
---

<p>NetSDS::Util::String – string prcessing routines</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Util::String qw();
        # Read from standard input
        my $string = &lt;STDIN&gt;;
        # Encode string to internal structure
        $string = string_encode($tring);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Util::String&quot; module contains functions may be used to quickly solve string processing tasks like parsing, recoding, formatting.</p>
<p>As in other NetSDS modules standard encoding is UTF-8.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>str_encode($str[, </b><b>$encoding</b><b>])</b> - encode string to internal UTF-8</dt> 
<dd>By default this function treat first argument as byte string in UTF-8 and return it's internal Unicode representation. <p>In case of external character set isn't UTF-8 it should be added as second argument of function.</p>  <pre>        # Convert UTF-8 byte string to internal Unicode representation
        $uni_string = str_encode($byte_string);
        # Convert KOI8-U byte string to internal
        $uni_string = str_encode($koi8_string, 'KOI8-U');
    </pre> <p>After str_encode() it's possible to process this string correctly including regular expressions. All characters will be understood as UTF-8 symbols instead of byte sequences.</p> </dd> 
<dt><b>str_decode($str[, </b><b>$encoding</b><b>])</b> - decode internal UTF-8 to byte string</dt> 
<dd>By default this function treat first argument as string in internal UTF-8 and return it in byte string (external) representation. <p>In case of external character set isn't UTF-8 it should be added as second argument of function.</p>  <pre>        # Get UTF-8 byte string from internal Unicode representation
        $byte_string = str_decode($uni_string);
        # Convert to KOI8-U byte string from internal Unicode
        $koi8_string = str_encode($uni_string, 'KOI8-U');
    </pre> <p>It's recommended to use str_encode() when preparing data for communication with external systems (especially networking).</p> </dd> 
<dt><b>str_recode($str, </b><b>$FROM_ENC</b><b>[, </b><b>$TO_ENC</b><b>])</b> - recode string</dt> 
<dd>Translate string between different encodings. If target encoding is not set UTF-8 used as default one.</dd> 
<dt><b>str_trim($str)</b> - remove leading/trailing space characters</dt> 
<dd> <pre>        $orig_str = &quot;  string with spaces   &quot;;
        $new_str = str_trim($orig_str);
        # Output: &quot;string with spaces&quot;
        print $new_str;
    </pre> </dd> 
<dt><b>str_trim_left($str)</b> - removes leading whitespaces</dt> 
<dd>This function is similar to str_trim() except of it removes only leading space characters and leave trailing ones.</dd> 
<dt><b>str_trim_right($str)</b> - removes trailing whitespaces</dt> 
<dd>This function is similar to str_trim() except of it removes only trailing space characters and leave leading ones.</dd> 
<dt><b>str_clean($str)</b> - clean string from extra spaces</dt> 
<dd>Function is similar to str_trim() but also changes all spacing chains inside string to single spaces.</dd> 
<dt><b>str_camelize($strin)</b></dt> 
<dd>If pass undef - return undef. If pass '' - return ''. <p>Examples:</p>  <pre>        # returns 'getValue'
        str_camelize( 'get_value' )
        # returns 'addUserAction'
        str_camelize( 'ADD_User_actION' )
    </pre> </dd> 
<dt><b>str_decamelize(...)</b></dt> 
<dd>If pass undef - return undef. If pass '' - return ''. <p>Examples:</p>  <pre>        # returns 'get_value'
        str_decamelize( 'getValue' )
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>None yet</p> <h2>BUGS</h2>
<p>Unknown yet</p> <h2>TODO</h2>
<p>Implement examples and tests.</p> <h2>SEE ALSO</h2>
<p>Encode, perlunicode</p> <h2>AUTHORS</h2>
<p>Valentyn Solomko &lt;pere@pere.org.ua&gt;</p>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p>
