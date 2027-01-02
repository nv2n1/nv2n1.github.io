---
title: "Template::Plugin::Number::Format(3)"
name: "template-plugin-number-format"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-number-format/"
description: "Template::Plugin::Number::Format – Plugin/filter interface to Number::Format"
---

<p>Template::Plugin::Number::Format – Plugin/filter interface to Number::Format</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE Number.Format %]
    [% num | format_number %]</code></pre><h2>ABSTRACT</h2>
<p>Template::Plugin::Number::Format makes the number-munging grooviness of Number::Format available to your templates. It is used like a plugin, but installs filters into the current context.</p> <h2>DESCRIPTION</h2>
<p>All filters created by Template::Plugin::Number::Format can be configured by constructor options and options that can be passed to individual filters. See &quot;METHODS&quot; in Number::Format for all the details.</p> <h3>Constructor Parameters</h3>
<p>The USE line accepts the following parameters, all optional, which define the default behavior for filters within the current Context:</p>
<dl> 
<dt>THOUSANDS_SEP</dt> 
<dd>character inserted between groups of 3 digits</dd> 
<dt>DECIMAL_POINT</dt> 
<dd>character separating integer and fractional parts</dd> 
<dt>MON_THOUSANDS_SEP</dt> 
<dd>like THOUSANDS_SEP, but used for format_price</dd> 
<dt>MON_DECIMAL_POINT</dt> 
<dd>like DECIMAL_POINT, but used for format_price</dd> 
<dt>INT_CURR_SYMBOL</dt> 
<dd>character(s) denoting currency (see <b>format_price()</b>)</dd> 
<dt>DECIMAL_DIGITS</dt> 
<dd>number of digits to the right of dec point (def 2)</dd> 
<dt>DECIMAL_FILL</dt> 
<dd>boolean; whether to add zeroes to fill out decimal</dd> 
<dt>NEG_FORMAT</dt> 
<dd>format to display negative numbers (def -x)</dd> 
<dt>KILO_SUFFIX</dt> 
<dd>suffix to add when format_bytes formats kilobytes</dd> 
<dt>MEGA_SUFFIX</dt> 
<dd>suffix to add when format_bytes formats megabytes</dd> 
<dt>GIGA_SUFFIX</dt> 
<dd>suffix to add when format_bytes formats gigabytes</dd>
</dl> <h2>Using Template::Plugin::Number::Format</h2>
<p>When you invoke:</p>

<pre>    [% USE Number.Format(option = value) %]
</pre>
<p>the following filters are installed into the current Context:</p>
<dl> 
<dt><b>round($precision)</b></dt> 
<dd>Rounds the number to the specified precision. If &quot;$precision&quot; is omitted, the value of the &quot;DECIMAL_DIGITS&quot; parameter is used (default value 2).</dd> 
<dt><b>format_number($precision, </b><b>$trailing_zeros</b><b>)</b></dt> 
<dd>Formats a number by adding &quot;THOUSANDS_SEP&quot; between each set of 3 digits to the left of the decimal point, substituting &quot;DECIMAL_POINT&quot; for the decimal point, and rounding to the specified precision using &quot;<b>round()</b>&quot;. Note that &quot;$precision&quot; is a maximum precision specifier; trailing zeroes will only appear in the output if &quot;$trailing_zeroes&quot; is provided, or the parameter &quot;DECIMAL_FILL&quot; is set, with a value that is true (not zero, undef, or the empty string). If &quot;$precision&quot; is omitted, the value of the &quot;DECIMAL_DIGITS&quot; parameter (default value of 2) is used.</dd> 
<dt><b>format_negative($picture)</b></dt> 
<dd>Formats a negative number. Picture should be a string that contains the letter &quot;x&quot; where the number should be inserted. For example, for standard negative numbers you might use &quot;-x&quot;, while for accounting purposes you might use &quot;(x)&quot;. If the specified number begins with a - character, that will be removed before formatting, but formatting will occur whether or not the number is negative.</dd> 
<dt><b>format_picture($picture)</b></dt> 
<dd>Returns a string based on &quot;$picture&quot; with the &quot;#&quot; characters replaced by digits from &quot;$number&quot;. If the length of the integer part of $number is too large to fit, the &quot;#&quot; characters are replaced with asterisks (&quot;*&quot;) instead.</dd> 
<dt><b>format_price($precision)</b></dt> 
<dd>Returns a string containing &quot;$number&quot; formatted similarly to &quot;<b>format_number()</b>&quot;, except that the decimal portion may have trailing zeroes added to make it be exactly &quot;$precision&quot; characters long, and the currency string will be prefixed. <p>If the &quot;INT_CURR_SYMBOL&quot; attribute of the object is the empty string, no currency will be added.</p> <p>If &quot;$precision&quot; is not provided, the default of 2 will be used.</p> </dd> 
<dt><b>format_bytes($precision)</b></dt> 
<dd>Returns a string containing &quot;$number&quot; formatted similarly to &quot;<b>format_number()</b>&quot;, except that if the number is over 1024, it will be divided by 1024 and the value of KILO_SUFFIX appended to the end; or if it is over 1048576 (1024*1024), it will be divided by 1048576 and MEGA_SUFFIX appended to the end. Negative values will result in an error. <p>If &quot;$precision&quot; is not provided, the default of 2 will be used.</p> </dd> 
<dt><b>unformat_number</b></dt> 
<dd>Converts a string as returned by &quot;<b>format_number()</b>&quot;, &quot;<b>format_price()</b>&quot;, or &quot;<b>format_picture()</b>&quot;, and returns the corresponding value as a numeric scalar. Returns &quot;undef&quot; if the number does not contain any digits.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Template, Number::Format</p> <h2>AUTHOR</h2>
<p>darren chamberlain &lt;darren@cpan.org&gt;</p>
