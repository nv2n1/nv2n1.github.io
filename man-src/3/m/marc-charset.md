---
title: "MARC::Charset(3)"
name: "marc-charset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-charset/"
description: "MARC::Charset – convert MARC-8 encoded strings to UTF-8"
---

<p>MARC::Charset – convert MARC-8 encoded strings to UTF-8</p> <h2>SYNOPSIS</h2>
<pre><code>    # import the marc8_to_utf8 function
    use MARC::Charset 'marc8_to_utf8';
   
    # prepare STDOUT for utf8
    binmode(STDOUT, 'utf8');
    # print out some marc8 as utf8
    print marc8_to_utf8($marc8_string);</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Charset allows you to turn MARC-8 encoded strings into UTF-8 strings. MARC-8 is a single byte character encoding that predates unicode, and allows you to put non-Roman scripts in MARC bibliographic records.</p>

<pre>    http://www.loc.gov/marc/specifications/spechome.html
</pre> <h2>EXPORTS</h2> <h3><b>ignore_errors()</b></h3>
<p>Tells MARC::Charset whether or not to ignore all encoding errors, and returns the current setting. This is helpful if you have records that contain both MARC8 and UNICODE characters.</p>

<pre>    my $ignore = MARC::Charset-&gt;ignore_errors();
    
    MARC::Charset-&gt;ignore_errors(1); # ignore errors
    MARC::Charset-&gt;ignore_errors(0); # DO NOT ignore errors
</pre> <h3><b>assume_unicode()</b></h3>
<p>Tells MARC::Charset whether or not to assume UNICODE when an error is encountered in ignore_errors mode and returns the current setting. This is helpful if you have records that contain both MARC8 and UNICODE characters.</p>

<pre>    my $setting = MARC::Charset-&gt;assume_unicode();
    
    MARC::Charset-&gt;assume_unicode(1); # assume characters are unicode (utf-8)
    MARC::Charset-&gt;assume_unicode(0); # DO NOT assume characters are unicode
</pre> <h3><b>assume_encoding()</b></h3>
<p>Tells MARC::Charset whether or not to assume a specific encoding when an error is encountered in ignore_errors mode and returns the current setting. This is helpful if you have records that contain both MARC8 and other characters.</p>

<pre>    my $setting = MARC::Charset-&gt;assume_encoding();
    
    MARC::Charset-&gt;assume_encoding('cp850'); # assume characters are cp850
    MARC::Charset-&gt;assume_encoding(''); # DO NOT assume any encoding
</pre> <h3><b>marc8_to_utf8()</b></h3>
<p>Converts a MARC-8 encoded string to UTF-8.</p>

<pre>    my $utf8 = marc8_to_utf8($marc8);
</pre>
<p>If you'd like to ignore errors pass in a true value as the 2nd parameter or call MARC::Charset-&gt;<b>ignore_errors()</b> with a true value:</p>

<pre>    my $utf8 = marc8_to_utf8($marc8, 'ignore-errors');
  or
  
    MARC::Charset-&gt;ignore_errors(1);
    my $utf8 = marc8_to_utf8($marc8);
</pre> <h3><b>utf8_to_marc8()</b></h3>
<p>Will attempt to translate utf8 into marc8.</p>

<pre>    my $marc8 = utf8_to_marc8($utf8);
</pre>
<p>If you'd like to ignore errors, or characters that can't be converted to marc8 then pass in a true value as the second parameter:</p>

<pre>    my $marc8 = utf8_to_marc8($utf8, 'ignore-errors');
  or
  
    MARC::Charset-&gt;ignore_errors(1);
    my $utf8 = marc8_to_utf8($marc8);
</pre> <h2>DEFAULT CHARACTER SETS</h2>
<p>If you need to alter the default character sets you can set the $MARC::Charset::DEFAULT_G0 and $MARC::Charset::DEFAULT_G1 variables to the appropriate character set code:</p>

<pre>    use MARC::Charset::Constants qw(:all);
    $MARC::Charset::DEFAULT_G0 = BASIC_ARABIC;
    $MARC::Charset::DEFAULT_G1 = EXTENDED_ARABIC;
</pre> <h2>SEE ALSO</h2>
<ul> <li>MARC::Charset::Constant</li> <li>MARC::Charset::Table</li> <li>MARC::Charset::Code</li> <li>MARC::Charset::Compiler</li> <li>MARC::Record</li> <li>MARC::XML</li>
</ul> <h2>AUTHOR</h2>
<p>Ed Summers (ehs@pobox.com)</p>
