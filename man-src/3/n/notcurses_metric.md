---
title: "notcurses_metric(3)"
name: "notcurses_metric"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_metric/"
description: "notcurses_metric – fixed-width numeric output with metric suffixes"
---

<p>notcurses_metric – fixed-width numeric output with metric suffixes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>#define NCPREFIXCOLUMNS 7
#define NCIPREFIXCOLUMNS 8
#define NCBPREFIXCOLUMNS 9
#define NCPREFIXSTRLEN (NCPREFIXCOLUMNS + 1)
#define NCIPREFIXSTRLEN (NCIPREFIXCOLUMNS + 1)
#define NCBPREFIXSTRLEN (NCBPREFIXCOLUMNS + 1)
#define NCMETRICFWIDTH(x, cols) ((int)(strlen(x) - ncstrwidth(x) + (cols)))
#define NCPREFIXFMT(x) NCMETRICFWIDTH((x), NCPREFIXCOLUMNS), (x)
#define NCIPREFIXFMT(x) NCMETRIXFWIDTH((x), NCIPREFIXCOLUMNS), (x)
#define NCBPREFIXFMT(x) NCMETRICFWIDTH((x), NCBPREFIXCOLUMNS), (x)
    </pre> </dd>
</dl><pre><code>const char* ncnmetric(uintmax_t val, size_t s, uintmax_t decimal, char* buf, int omitdec, unsigned mult, int uprefix);
static inline const char* ncqprefix(uintmax_t val, uintmax_t decimal, char* buf, int omitdec);
static inline const char* nciprefix(uintmax_t val, uintmax_t decimal, char* buf, int omitdec);
static inline const char* ncbprefix(uintmax_t val, uintmax_t decimal, char* buf, int omitdec);</code></pre><h2>DESCRIPTION</h2>
<p><b>ncnmetric</b> (and the helper wrappers <b>nc[qib]prefix</b>) accept very large (or very small) non-negative integers, and prepare formatted output of a maximum width using metric suffixes. The suffix can represent arbitrary amounts of growth, but is designed for 1000 (<b>NCPREFIX</b>) or 1024 (<b>NCIPREFIX</b>). 1024 is used for &quot;digital units of information&quot;, i.e. kibibytes and gibibits. <b>ncnmetric</b> supports the large suffixes KMGTPEZY (Kilo, Mega, Giga, Tera, Peta, Exa, Zetta, and Yotta) and the small suffixes mµnpfazy (Milli, Micro, Nano, Pico, Femto, Atto, Zepto, and Yocto). This covers the range 1e24 (one septillion) through 1e-24, sufficing for all possible values of a 64-bit <b>uintmax_t</b>.</p>
<p><b></b><b><i>val</i></b><b></b> is the value being output, having been scaled by <b></b><b><i>decimal</i></b><b></b>. <b></b><b><i>decimal</i></b><b></b> will typically be 1; to represent values less than 1, <b></b><b><i>decimal</i></b><b></b> should be larger than <b></b><b><i>val</i></b><b></b>. The output will be written to <b></b><b><i>buf</i></b><b></b>, which must be at least:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCPREFIXSTRLEN</b> + 1 bytes for a 1000-based value</dd> 
<dt>•</dt> 
<dd><b>NCIPREFIXSTRLEN</b> + 1 bytes for a 1024-based value</dd> 
<dt>•</dt> 
<dd><b>NCBPREFIXSTRLEN</b> + 1 bytes for a 1024-based value with an 'i' suffix</dd>
</dl>
<p><b></b><b><i>s</i></b><b></b> is the maximum output size, including '\0', used in the same fashion as <b><a href="/docs/linux/man/3-snprintf/">snprintf</a>(3)</b> (which <b>ncnmetric</b> calls).</p>
<p>Three helper functions are provided to simplify these common cases:</p>
<dl> 
 
<dd> <pre>// Mega, kilo, gigafoo. Use NCPREFIXSTRLEN + 1 and NCPREFIXCOLUMNS.
static inline const char*
ncqprefix(uintmax_t val, uintmax_t decimal, char* buf, int omitdec){
  return ncnmetric(val, decimal, buf, omitdec, 1000, '\0');
}
// Mibi, kebi, gibibytes sans 'i' suffix. Use NCIPREFIXSTRLEN + 1.
static inline const char*
nciprefix(uintmax_t val, uintmax_t decimal, char* buf, int omitdec){
  return ncnmetric(val, decimal, buf, omitdec, 1024, '\0');
}
// Mibi, kebi, gibibytes. Use NCBPREFIXSTRLEN + 1 and NCBPREFIXCOLUMNS.
static inline const char*
ncbprefix(uintmax_t val, uintmax_t decimal, char* buf, int omitdec){
  return ncnmetric(val, decimal, buf, omitdec, 1024, 'i');
}
    </pre> </dd>
</dl>
<p>If <b>omitdec</b> is not zero, the decimal point and mantissa will be omitted if all digits to be displayed would be zero. The decimal point takes the current locale into account (see <b><a href="/docs/linux/man/3-setlocale/">setlocale</a>(3)</b> and <b><a href="/docs/linux/man/3-localeconv/">localeconv</a>(3)</b>). <b></b><b><i>mult</i></b><b></b> is the relative multiple for each suffix. <b></b><b><i>uprefix</i></b><b></b>, if not zero, will be used as a suffix following any metric suffix.</p>
<p>The maximum number of columns is not directly related to the maximum number of bytes, since Unicode doesn't necessarily map to single-byte characters (including the 'µ' micro suffix). The corresponding defines for maximum column length are:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCPREFIXCOLUMNS</b> (7)</dd> 
<dt>•</dt> 
<dd><b>NCIPREFIXCOLUMNS</b> (8)</dd> 
<dt>•</dt> 
<dd><b>NCBPREFIXCOLUMNS</b> (9)</dd>
</dl>
<p>In general, the maximum-width output will take the form <b>CCC.mmMu</b>, where C are digits of the characteristic (up to ceil(log10(<b>mult</b>)) digits), the decimal point follows, m are digits of the mantissa (up to 2), M is the metric suffix, and u is the <b></b><b><i>uprefix</i></b><b></b>. The minimum-width output will take the form <b>C</b>. This minimal form can occur if <b></b><b><i>omitdec</i></b><b></b> is non-zero and a single-column value such as 5 is passed for <b></b><b><i>val</i></b><b></b>.</p>
<p>Three more defines are provided to simplify formatted fixed-width output using the results of <b>ncnmetric</b>. Each of these macros accepts a character buffer holding the result of the call, and expand to <i>two</i> arguments:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCPREFIXFMT(x)</b></dd> 
<dt>•</dt> 
<dd><b>NCIPREFIXFMT(x)</b></dd> 
<dt>•</dt> 
<dd><b>NCBPREFIXFMT(x)</b></dd>
</dl>
<p>These can be used in e.g. the following ungainly fashion:</p>
<p>**ncplane_printf(n, &quot;%*s&quot;, NCPREFIXFMT(buf));**</p>
<p>to ensure that the output is always <b>NCPREFIXCOLUMNS</b> wide.</p> <h2>RETURN VALUES</h2>
<p><b>NULL</b> if input parameters were invalid, or if <b>notcurses_init</b> has not been successfully called. Otherwise, a pointer to <b></b><b><i>buf</i></b><b></b>, filled in with the formatted output.</p> <h2>EXAMPLES</h2>
<p><b>ncnmetric(0, INT_MAX, buf, 0, 1000, '\0')</b>: &quot;0.00&quot;.</p>
<p><b>ncnmetric(0, INT_MAX, buf, 1, 1000, '\0')</b>: &quot;0&quot;.</p>
<p><b>ncnmetric(1023, INT_MAX, buf, 1, 1000, '\0')</b>: &quot;1.02K&quot;.</p>
<p><b>ncnmetric(1023, INT_MAX, buf, 1, 1024, 'i')</b>: &quot;1023&quot;.</p>
<p><b>ncnmetric(1024, INT_MAX, buf, 1, 1024, 'i')</b>: &quot;1Ki&quot;.</p>
<p><b>ncnmetric(4096, INT_MAX, buf, 0, 1024, 'i')</b>: &quot;4.00Ki&quot;.</p>
<p><b>ncnmetric(0x7fffffffffffffff, INT_MAX, buf, 0, 1000,</b> <b>'\0')</b>: &quot;9.22E&quot;.</p>
<p><b>ncnmetric(0xffffffffffffffff, INT_MAX, buf, 0, 1000,</b> <b>'\0')</b>: &quot;18.45E&quot;.</p> <h2>BUGS</h2>
<p>This function is difficult to understand, and takes too many arguments.</p>
<p>If UTF-8 is available, 'µ' (U+00B5 MICRO SIGN) will be used in place of 'u' (U+0075 LATIN SMALL LETTER U) for the 'micro-' prefix. This is determined by <b>notcurses_init</b>/<b>ncdirect_init</b>. Once UTF-8 is detected, it is used for the lifetime of the process. The alternative would require accepting a <b>const struct</b> <b>notcurses</b> (and associated API break).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-localeconv/">localeconv</a>(3)</b>, <b>notcurses(3)</b>, <b>notcurses_output(3)</b>, <b><a href="/docs/linux/man/3-setlocale/">setlocale</a>(3)</b>, <b><a href="/docs/linux/man/3-snprintf/">snprintf</a>(3)</b>, <b><a href="/docs/linux/man/7-utf-8/">utf-8</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
