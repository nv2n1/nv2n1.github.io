---
title: "Number::Format(3)"
name: "number-format"
section: "3"
letter: "n"
url: "/docs/linux/man/3-number-format/"
description: "Number::Format – Perl extension for formatting numbers"
---

<p>Number::Format – Perl extension for formatting numbers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Number::Format;
  my $x = new Number::Format %args;
  $formatted = $x-&gt;round($number, $precision);
  $formatted = $x-&gt;format_number($number, $precision, $trailing_zeroes);
  $formatted = $x-&gt;format_negative($number, $picture);
  $formatted = $x-&gt;format_picture($number, $picture);
  $formatted = $x-&gt;format_price($number, $precision, $symbol);
  $formatted = $x-&gt;format_bytes($number, $precision);
  $number    = $x-&gt;unformat_number($formatted);
  use Number::Format qw(:subs);
  $formatted = round($number, $precision);
  $formatted = format_number($number, $precision, $trailing_zeroes);
  $formatted = format_negative($number, $picture);
  $formatted = format_picture($number, $picture);
  $formatted = format_price($number, $precision, $symbol);
  $formatted = format_bytes($number, $precision);
  $number    = unformat_number($formatted);</code></pre><h2>REQUIRES</h2>
<p>Perl, version 5.8 or higher.</p>
<p>POSIX.pm to determine locale settings.</p>
<p>Carp.pm is used for some error reporting.</p> <h2>DESCRIPTION</h2>
<p>These functions provide an easy means of formatting numbers in a manner suitable for displaying to the user.</p>
<p>There are two ways to use this package. One is to declare an object of type Number::Format, which you can think of as a formatting engine. The various functions defined here are provided as object methods. The constructor &quot;new()&quot; can be used to set the parameters of the formatting engine. Valid parameters are:</p>

<pre>  THOUSANDS_SEP     - character inserted between groups of 3 digits
  DECIMAL_POINT     - character separating integer and fractional parts
  MON_THOUSANDS_SEP - like THOUSANDS_SEP, but used for format_price
  MON_DECIMAL_POINT - like DECIMAL_POINT, but used for format_price
  INT_CURR_SYMBOL   - character(s) denoting currency (see format_price())
  DECIMAL_DIGITS    - number of digits to the right of dec point (def 2)
  DECIMAL_FILL      - boolean; whether to add zeroes to fill out decimal
  NEG_FORMAT        - format to display negative numbers (def ``-x'')
  KILO_SUFFIX       - suffix to add when format_bytes formats kilobytes (trad)
  MEGA_SUFFIX       -    &quot;    &quot;  &quot;    &quot;        &quot;         &quot;    megabytes (trad)
  GIGA_SUFFIX       -    &quot;    &quot;  &quot;    &quot;        &quot;         &quot;    gigabytes (trad)
  KIBI_SUFFIX       - suffix to add when format_bytes formats kibibytes (iec)
  MEBI_SUFFIX       -    &quot;    &quot;  &quot;    &quot;        &quot;         &quot;    mebibytes (iec)
  GIBI_SUFFIX       -    &quot;    &quot;  &quot;    &quot;        &quot;         &quot;    gibibytes (iec)
</pre>
<p>They may be specified in upper or lower case, with or without a leading hyphen ( - ).</p>
<p>If &quot;THOUSANDS_SEP&quot; is set to the empty string, format_number will not insert any separators.</p>
<p>The defaults for &quot;THOUSANDS_SEP&quot;, &quot;DECIMAL_POINT&quot;, &quot;MON_THOUSANDS_SEP&quot;, &quot;MON_DECIMAL_POINT&quot;, and &quot;INT_CURR_SYMBOL&quot; come from the POSIX locale information (see perllocale). If your POSIX locale does not provide &quot;MON_THOUSANDS_SEP&quot; and/or &quot;MON_DECIMAL_POINT&quot; fields, then the &quot;THOUSANDS_SEP&quot; and/or &quot;DECIMAL_POINT&quot; values are used for those parameters. Formerly, POSIX was optional but this caused problems in some cases, so it is now required. If this causes you hardship, please contact the author of this package at &lt;SwPrAwM@cpan.org&gt; (remove &quot;SPAM&quot; to get correct email address) for help.</p>
<p>If any of the above parameters are not specified when you invoke &quot;new()&quot;, then the values are taken from package global variables of the same name (e.g. $DECIMAL_POINT is the default for the &quot;DECIMAL_POINT&quot; parameter). If you use the &quot;:vars&quot; keyword on your &quot;use Number::Format&quot; line (see non-object-oriented example below) you will import those variables into your namesapce and can assign values as if they were your own local variables. The default values for all the parameters are:</p>

<pre>  THOUSANDS_SEP     = ','
  DECIMAL_POINT     = '.'
  MON_THOUSANDS_SEP = ','
  MON_DECIMAL_POINT = '.'
  INT_CURR_SYMBOL   = 'USD'
  DECIMAL_DIGITS    = 2
  DECIMAL_FILL      = 0
  NEG_FORMAT        = '-x'
  KILO_SUFFIX       = 'K'
  MEGA_SUFFIX       = 'M'
  GIGA_SUFFIX       = 'G'
  KIBI_SUFFIX       = 'KiB'
  MEBI_SUFFIX       = 'MiB'
  GIBI_SUFFIX       = 'GiB'
</pre>
<p>Note however that when you first call one of the functions in this module <i>without</i> using the object-oriented interface, further setting of those global variables will have no effect on non-OO calls. It is recommended that you use the object-oriented interface instead for fewer headaches and a cleaner design.</p>
<p>The &quot;DECIMAL_FILL&quot; and &quot;DECIMAL_DIGITS&quot; values are not set by the Locale system, but are definable by the user. They affect the output of &quot;format_number()&quot;. Setting &quot;DECIMAL_DIGITS&quot; is like giving that value as the $precision argument to that function. Setting &quot;DECIMAL_FILL&quot; to a true value causes &quot;format_number()&quot; to append zeroes to the right of the decimal digits until the length is the specified number of digits.</p>
<p>&quot;NEG_FORMAT&quot; is only used by &quot;format_negative()&quot; and is a string containing the letter 'x', where that letter will be replaced by a positive representation of the number being passed to that function. &quot;format_number()&quot; and &quot;format_price()&quot; utilize this feature by calling &quot;format_negative()&quot; if the number was less than 0.</p>
<p>&quot;KILO_SUFFIX&quot;, &quot;MEGA_SUFFIX&quot;, and &quot;GIGA_SUFFIX&quot; are used by &quot;format_bytes()&quot; when the value is over 1024, 1024*1024, or 1024*1024*1024, respectively. The default values are &quot;K&quot;, &quot;M&quot;, and &quot;G&quot;. These apply in the default &quot;traditional&quot; mode only. Note: TERA or higher are not implemented because of integer overflows on 32-bit systems.</p>
<p>&quot;KIBI_SUFFIX&quot;, &quot;MEBI_SUFFIX&quot;, and &quot;GIBI_SUFFIX&quot; are used by &quot;format_bytes()&quot; when the value is over 1024, 1024*1024, or 1024*1024*1024, respectively. The default values are &quot;KiB&quot;, &quot;MiB&quot;, and &quot;GiB&quot;. These apply in the &quot;iso60027&quot;&quot; mode only. Note: TEBI or higher are not implemented because of integer overflows on 32-bit systems.</p>
<p>The only restrictions on &quot;DECIMAL_POINT&quot; and &quot;THOUSANDS_SEP&quot; are that they must not be digits and must not be identical. There are no restrictions on &quot;INT_CURR_SYMBOL&quot;.</p>
<p>For example, a German user might include this in their code:</p>

<pre>  use Number::Format;
  my $de = new Number::Format(-thousands_sep   =&gt; '.',
                              -decimal_point   =&gt; ',',
                              -int_curr_symbol =&gt; 'DEM');
  my $formatted = $de-&gt;format_number($number);
</pre>
<p>Or, if you prefer not to use the object oriented interface, you can do this instead:</p>

<pre>  use Number::Format qw(:subs :vars);
  $THOUSANDS_SEP   = '.';
  $DECIMAL_POINT   = ',';
  $INT_CURR_SYMBOL = 'DEM';
  my $formatted = format_number($number);
</pre> <h2>EXPORTS</h2>
<p>Nothing is exported by default. To export the functions or the global variables defined herein, specify the function name(s) on the import list of the &quot;use Number::Format&quot; statement. To export all functions defined herein, use the special tag &quot;:subs&quot;. To export the variables, use the special tag &quot;:vars&quot;; to export both subs and vars you can use the tag &quot;:all&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>new( %args )</dt> 
<dd>Creates a new Number::Format object. Valid keys for %args are any of the parameters described above. Keys may be in all uppercase or all lowercase, and may optionally be preceded by a hyphen (-) character. Example:  <pre>  my $de = new Number::Format(-thousands_sep   =&gt; '.',
                              -decimal_point   =&gt; ',',
                              -int_curr_symbol =&gt; 'DEM');
    </pre> </dd> 
<dt>round($number, $precision)</dt> 
<dd>Rounds the number to the specified precision. If $precision is omitted, the value of the &quot;DECIMAL_DIGITS&quot; parameter is used (default value 2). Both input and output are numeric (the function uses math operators rather than string manipulation to do its job), The value of $precision may be any integer, positive or negative. Examples:  <pre>  round(3.14159)       yields    3.14
  round(3.14159, 4)    yields    3.1416
  round(42.00, 4)      yields    42
  round(1234, -2)      yields    1200
    </pre> <p>Since this is a mathematical rather than string oriented function, there will be no trailing zeroes to the right of the decimal point, and the &quot;DECIMAL_POINT&quot; and &quot;THOUSANDS_SEP&quot; variables are ignored. To format your number using the &quot;DECIMAL_POINT&quot; and &quot;THOUSANDS_SEP&quot; variables, use &quot;format_number()&quot; instead.</p> </dd> 
<dt>format_number($number, $precision, $trailing_zeroes)</dt> 
<dd>Formats a number by adding &quot;THOUSANDS_SEP&quot; between each set of 3 digits to the left of the decimal point, substituting &quot;DECIMAL_POINT&quot; for the decimal point, and rounding to the specified precision using &quot;round()&quot;. Note that $precision is a <i>maximum</i> precision specifier; trailing zeroes will only appear in the output if $trailing_zeroes is provided, or the parameter &quot;DECIMAL_FILL&quot; is set, with a value that is true (not zero, undef, or the empty string). If $precision is omitted, the value of the &quot;DECIMAL_DIGITS&quot; parameter (default value of 2) is used. <p>If the value is too large or great to work with as a regular number, but instead must be shown in scientific notation, returns that number in scientific notation without further formatting.</p> <p>Examples:</p>  <pre>  format_number(12345.6789)             yields   '12,345.68'
  format_number(123456.789, 2)          yields   '123,456.79'
  format_number(1234567.89, 2)          yields   '1,234,567.89'
  format_number(1234567.8, 2)           yields   '1,234,567.8'
  format_number(1234567.8, 2, 1)        yields   '1,234,567.80'
  format_number(1.23456789, 6)          yields   '1.234568'
  format_number(&quot;0.000020000E+00&quot;, 7);' yields   '2e-05'
    </pre> <p>Of course the output would have your values of &quot;THOUSANDS_SEP&quot; and &quot;DECIMAL_POINT&quot; instead of ',' and '.' respectively.</p> </dd> 
<dt>format_negative($number, $picture)</dt> 
<dd>Formats a negative number. Picture should be a string that contains the letter &quot;x&quot; where the number should be inserted. For example, for standard negative numbers you might use ``&quot;-x&quot;'', while for accounting purposes you might use ``&quot;(x)&quot;''. If the specified number begins with a ``-'' character, that will be removed before formatting, but formatting will occur whether or not the number is negative.</dd> 
<dt>format_picture($number, $picture)</dt> 
<dd>Returns a string based on $picture with the &quot;#&quot; characters replaced by digits from $number. If the length of the integer part of $number is too large to fit, the &quot;#&quot; characters are replaced with asterisks (&quot;*&quot;) instead. Examples:  <pre>  format_picture(100.023, 'USD ##,###.##')   yields   'USD    100.02'
  format_picture(1000.23, 'USD ##,###.##')   yields   'USD  1,000.23'
  format_picture(10002.3, 'USD ##,###.##')   yields   'USD 10,002.30'
  format_picture(100023,  'USD ##,###.##')   yields   'USD **,***.**'
  format_picture(1.00023, 'USD #.###,###')   yields   'USD 1.002,300'
    </pre> <p>The comma (,) and period (.) you see in the picture examples should match the values of &quot;THOUSANDS_SEP&quot; and &quot;DECIMAL_POINT&quot;, respectively, for proper operation. However, the &quot;THOUSANDS_SEP&quot; characters in $picture need not occur every three digits; the <i>only</i> use of that variable by this function is to remove leading commas (see the first example above). There may not be more than one instance of &quot;DECIMAL_POINT&quot; in $picture.</p> <p>The value of &quot;NEG_FORMAT&quot; is used to determine how negative numbers are displayed. The result of this is that the output of this function my have unexpected spaces before and/or after the number. This is necessary so that positive and negative numbers are formatted into a space the same size. If you are only using positive numbers and want to avoid this problem, set NEG_FORMAT to &quot;x&quot;.</p> </dd> 
<dt>format_price($number, $precision, $symbol)</dt> 
<dd>Returns a string containing $number formatted similarly to &quot;format_number()&quot;, except that the decimal portion may have trailing zeroes added to make it be exactly $precision characters long, and the currency string will be prefixed. <p>The $symbol attribute may be one of &quot;INT_CURR_SYMBOL&quot; or &quot;CURRENCY_SYMBOL&quot; (case insensitive) to use the value of that attribute of the object, or a string containing the symbol to be used. The default is &quot;INT_CURR_SYMBOL&quot; if this argument is undefined or not given; if set to the empty string, or if set to undef and the &quot;INT_CURR_SYMBOL&quot; attribute of the object is the empty string, no currency will be added.</p> <p>If $precision is not provided, the default of 2 will be used. Examples:</p>  <pre>  format_price(12.95)   yields   'USD 12.95'
  format_price(12)      yields   'USD 12.00'
  format_price(12, 3)   yields   '12.000'
    </pre> <p>The third example assumes that &quot;INT_CURR_SYMBOL&quot; is the empty string.</p> </dd> 
<dt>format_bytes($number, %options)</dt> 
 
<dt>format_bytes($number, $precision) # deprecated</dt> 
<dd>Returns a string containing $number formatted similarly to &quot;format_number()&quot;, except that large numbers may be abbreviated by adding a suffix to indicate 1024, 1,048,576, or 1,073,741,824 bytes. Suffix may be the traditional K, M, or G (default); or the IEC standard 60027 &quot;KiB,&quot; &quot;MiB,&quot; or &quot;GiB&quot; depending on the &quot;mode&quot; option. <p>Negative values will result in an error.</p> <p>The second parameter can be either a hash that sets options, or a number. Using a number here is deprecated and will generate a warning; early versions of Number::Format only allowed a numeric value. A future release of Number::Format will change this warning to an error. New code should use a hash instead to set options. If it is a number this sets the value of the &quot;precision&quot; option.</p> <p>Valid options are:</p> </dd>
</dl> <dl> 
<dt>precision</dt> 
<dd>Set the precision for displaying numbers. If not provided, a default of 2 will be used. Examples:  <pre>  format_bytes(12.95)                   yields   '12.95'
  format_bytes(12.95, precision =&gt; 0)   yields   '13'
  format_bytes(2048)                    yields   '2K'
  format_bytes(2048, mode =&gt; &quot;iec&quot;)     yields   '2KiB'
  format_bytes(9999999)                 yields   '9.54M'
  format_bytes(9999999, precision =&gt; 1) yields   '9.5M'
    </pre> </dd> 
<dt>unit</dt> 
<dd>Sets the default units used for the results. The default is to determine this automatically in order to minimize the length of the string. In other words, numbers greater than or equal to 1024 (or other number given by the 'base' option, q.v.) will be divided by 1024 and $KILO_SUFFIX or $KIBI_SUFFIX added; if greater than or equal to 1048576 (1024*1024), it will be divided by 1048576 and $MEGA_SUFFIX or $MEBI_SUFFIX appended to the end; etc. <p>However if a value is given for &quot;unit&quot; it will use that value instead. The first letter (case-insensitive) of the value given indicates the threshhold for conversion; acceptable values are G (for giga/gibi), M (for mega/mebi), K (for kilo/kibi), or A (for automatic, the default). For example:</p>  <pre>  format_bytes(1048576, unit =&gt; 'K') yields     '1,024K'
                                     instead of '1M'
    </pre> <p>Note that the valid values to this option do not vary even when the suffix configuration variables have been changed.</p> </dd> 
<dt>base</dt> 
<dd>Sets the number at which the $KILO_SUFFIX is added. Default is 1024. Set to any value; the only other useful value is probably 1000, as hard disk manufacturers use that number to make their disks sound bigger than they really are. <p>If the mode (see below) is set to &quot;iec&quot; or &quot;iec60027&quot; then setting the base option results in an error.</p> </dd> 
<dt>mode</dt> 
<dd>Traditionally, bytes have been given in SI (metric) units such as &quot;kilo&quot; and &quot;mega&quot; even though they represent powers of 2 (1024, etc.) rather than powers of 10 (1000, etc.) This &quot;binary prefix&quot; causes much confusion in consumer products where &quot;GB&quot; may mean either 1,048,576 or 1,000,000, for example. The International Electrotechnical Commission has created standard IEC 60027 to introduce prefixes Ki, Mi, Gi, etc. (&quot;kibibytes,&quot; &quot;mebibytes,&quot; &quot;gibibytes,&quot; etc.) to remove this confusion. Specify a mode option with either &quot;traditional&quot; or &quot;iec60027&quot; (or abbreviate as &quot;trad&quot; or &quot;iec&quot;) to indicate which type of binary prefix you want format_bytes to use. For backward compatibility, &quot;traditional&quot; is the default. See http://en.wikipedia.org/wiki/Binary_prefix for more information.</dd>
</dl> 
<dl> 
<dt>unformat_number($formatted)</dt> 
<dd>Converts a string as returned by &quot;format_number()&quot;, &quot;format_price()&quot;, or &quot;format_picture()&quot;, and returns the corresponding value as a numeric scalar. Returns &quot;undef&quot; if the number does not contain any digits. Examples:  <pre>  unformat_number('USD 12.95')   yields   12.95
  unformat_number('USD 12.00')   yields   12
  unformat_number('foobar')      yields   undef
  unformat_number('1234-567@.8') yields   1234567.8
    </pre> <p>The value of &quot;DECIMAL_POINT&quot; is used to determine where to separate the integer and decimal portions of the input. All other non-digit characters, including but not limited to &quot;INT_CURR_SYMBOL&quot; and &quot;THOUSANDS_SEP&quot;, are removed.</p> <p>If the number matches the pattern of &quot;NEG_FORMAT&quot; <i>or</i> there is a ``-'' character before any of the digits, then a negative number is returned.</p> <p>If the number ends with the &quot;KILO_SUFFIX&quot;, &quot;KIBI_SUFFIX&quot;, &quot;MEGA_SUFFIX&quot;, &quot;MEBI_SUFFIX&quot;, &quot;GIGA_SUFFIX&quot;, or &quot;GIBI_SUFFIX&quot; characters, then the number returned will be multiplied by the appropriate multiple of 1024 (or if the base option is given, by the multiple of that value) as appropriate. Examples:</p>  <pre>  unformat_number(&quot;4K&quot;, base =&gt; 1024)   yields  4096
  unformat_number(&quot;4K&quot;, base =&gt; 1000)   yields  4000
  unformat_number(&quot;4KiB&quot;, base =&gt; 1024) yields  4096
  unformat_number(&quot;4G&quot;)                 yields  4294967296
    </pre> </dd>
</dl> <h2>CAVEATS</h2>
<p>Some systems, notably OpenBSD, may have incomplete locale support. Using this module together with <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3) in OpenBSD may therefore not produce the intended results.</p> <h2>BUGS</h2>
<p>No known bugs at this time. Report bugs using the CPAN request tracker at &lt;https://rt.cpan.org/NoAuth/Bugs.html?Dist=Number-Format&gt; or by email to the author.</p> <h2>AUTHOR</h2>
<p>William R. Ward, SwPrAwM@cpan.org (remove &quot;SPAM&quot; before sending email, leaving only my initials)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
