---
title: "rgxg_number_greaterequal(3)"
name: "rgxg_number_greaterequal"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rgxg_number_greaterequal/"
description: "rgxg_number_range, rgxg_number_greaterequal – create regex that matches integers in the given range"
---

<p>rgxg_number_range, rgxg_number_greaterequal – create regex that matches integers in the given range</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rgxg/number.h&gt;
int rgxg_number_range (long long first, long long last, int base,
size_t min_length, char *regex, rgxg_options_t options);
int rgxg_number_greaterequal (long long number, int base,
size_t min_length, char *regex, rgxg_options_t options);</code></pre><h2>DESCRIPTION</h2>
<p><b>rgxg_number_range</b>() generates the (extended) regular expression that matches integers in the range between <i>first</i> and <i>last</i>.</p>
<p><b>rgxg_number_greaterequal</b>() generates the (extended) regular expression that matches integers greater than or equal to <i>number</i>.</p>
<p>The base of the matched integers is specified by <i>base</i>, which must be between 2 and 32 inclusive. Note that for bases greater than 16 the &quot;extended hex&quot; alphabet is used (referenced as 'base32hex' in <b>RFC 4648</b>).</p>
<p>If <b>RGXG_LEADINGZERO</b> or <b>RGXG_VARLEADINGZERO</b> is set, then <i>min_length</i> specifies the minimum length of the matched integers (otherwise the argument is ignored). For instance the number 5 with <i>min_length</i> set to 3 and options set to <b>RGXG_LEADINGZERO</b> is matched as '005'. By default the number of leading zeros depends on the length of the <i>last</i> number. If <i>min_length</i> is lesser than or equal to the number of digits of <i>last</i>, the value has no effect.</p>
<p>The generated regular expression is written to the character string <i>regex</i>, including the terminating null byte ('\0'), unless <b>RGXG_NONULLBYTE</b> is set. If <i>regex</i> is NULL the return value is the number of characters (excluding the terminating null byte) that would have been written in case <i>regex</i> has been initialized. Note that the functions assume an arbitrarily long <i>regex</i> string, callers must <b>ensure</b> that the given string is large enough to not overflow the actual space.</p>
<p><i>options</i> is either zero, or the bitwise-<b>or</b> of one or more of the following macros:</p>

<dl> 
<dt><b>RGXG_NOUPPERCASE</b></dt> 
<dd>The generated regular expression only matches lower case letters for <i>base</i> values greater than 10. The default is to match both lower and upper case letters.  </dd> 
<dt><b>RGXG_NOLOWERCASE</b></dt> 
<dd>The generated regular expression only matches upper case letters for <i>base</i> values greater than 10. The default is to match both lower and upper case letters.  </dd> 
<dt><b>RGXG_NOOUTERPARENS</b></dt> 
<dd>Omit the outer parenthesis, if any, of the regular expression.  </dd> 
<dt><b>RGXG_LEADINGZERO</b></dt> 
<dd>The generated regular expression only matches integers with leading zeros (e.g. the integer 5 is only matched as '005'). The number of leading zeros is influenced by the <i>min_length</i> argument (see above). By default no leading zeros are matched.  </dd> 
<dt><b>RGXG_VARLEADINGZERO</b></dt> 
<dd>The generated regular expression matches integers with a variable number of leading zeros (e.g. the number 5 is matched as '5', '05' and '005'). The maximum number of leading zeros is influenced by the <i>min_length</i> argument (see above). By default no leading zeros are matched.  </dd> 
<dt><b>RGXG_NONULLBYTE</b></dt> 
<dd>Do not add the terminating null byte ('\0') to the <i>regex</i> string.  </dd>
</dl>
<p>Note that <b>RGXG_NOUPPERCASE</b> and <b>RGXG_NOLOWERCASE</b> as well as <b>RGXG_LEADINGZERO</b> and <b>RGXG_VARLEADINGZERO</b> are mutual exclusive options.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful return, these functions return the number of characters (excluding the terminating null byte) written to <i>regex</i>.</p>
<p>If an error occurs, a (negative) error code is returned (see <b>ERRORS</b> section).</p>
 <h2>ERRORS</h2>
<p>The following errors can be returned:</p>
<dl> 
<dt><b>RGXG_ERROR_RANGE</b> (<b>rgxg_number_range</b>() only)</dt> 
<dd>Invalid range (e.g. <i>first</i> number is greater than <i>last</i> number).</dd> 
<dt><b>RGXG_ERROR_BASE</b></dt> 
<dd>The base is lesser than 2 or greater than 32.</dd> 
<dt><b>RGXG_ERROR_NEGARG</b></dt> 
<dd>At least one argument is negative.</dd> 
<dt><b>RGXG_ERROR_ARG2BIG</b> (<b>rgxg_number_greaterequal</b>() only)</dt> 
<dd>The value of <i>number</i> is too large.</dd> 
<dt><b>RGXG_ERROR_MUTEXOPTIONS</b></dt> 
<dd>Two mutual exclusive options were specified.  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are available since rgxg 0.1.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b>rgxg_net_cidr_ipv4</b>(3), <b>rgxg_net_cidr_ipv6</b>(3), <b>rgxg_net_cidr_string</b>(3).</p>
 <h2>AUTHOR</h2>
<p>Hannes von Haugwitz &lt;hannes@vonhaugwitz.com&gt;</p>
