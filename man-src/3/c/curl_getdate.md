---

title: "curl_getdate(3)"
name: "curl_getdate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_getdate/"
description: "curl_getdate – convert date string to number of seconds"
---

<p>curl_getdate – convert date string to number of seconds</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
time_t curl_getdate(const char *datestring, const time_t *now);</code></pre><h2>DESCRIPTION</h2>
<p><i><a href="/docs/linux/man/3-curl_getdate/">curl_getdate</a>(3)</i> returns the number of seconds since the Epoch, January 1st 1970 00:00:00 in the UTC time zone, for the date and time that the <i>datestring</i> parameter specifies. The <i>now</i> parameter is not used, pass a NULL there.</p>
<p>This function works with valid dates and does not always detect and reject wrong dates, such as February 30.</p> <h2>PARSING DATES AND TIMES</h2>
<p>A &quot;date&quot; is a string containing several items separated by whitespace. The order of the items is immaterial. A date string may contain many flavors of items:</p>
<dl> 
<dt>calendar date items</dt> 
<dd>Can be specified several ways. Month names can only be three-letter English abbreviations, numbers can be zero-prefixed and the year may use 2 or 4 digits. Examples: 06 Nov 1994, 06-Nov-94 and Nov-94 6. <p>If the year appears to be below 100 (two-digit), any year after 70 is assumed to be 1900 + the given year. All others are 2000 + the given year.</p> </dd> 
<dt>time of the day items</dt> 
<dd>This string specifies the time on a given day. You must specify it with 6 digits with two colons: HH:MM:SS. If there is no time given in a provided date string, 00:00:00 is assumed. Example: 18:19:21.</dd> 
<dt>time zone items</dt> 
<dd>Specifies international time zone. There are a few acronyms supported, but in general you should instead use the specific relative time compared to UTC. Supported formats include: -1200, MST, +0100.</dd> 
<dt>day of the week items</dt> 
<dd>Specifies a day of the week. Days of the week may be spelled out in full (using English): 'Sunday', 'Monday', etc or they may be abbreviated to their first three letters. This is usually not info that adds anything.</dd> 
<dt>pure numbers</dt> 
<dd>If a decimal number of the form YYYYMMDD appears, then YYYY is read as the year, MM as the month number and DD as the day of the month, for the specified calendar date.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  time_t t;
  t = curl_getdate(&quot;Sun, 06 Nov 1994 08:49:37 GMT&quot;, NULL);
  t = curl_getdate(&quot;Sunday, 06-Nov-94 08:49:37 GMT&quot;, NULL);
  t = curl_getdate(&quot;Sun Nov  6 08:49:37 1994&quot;, NULL);
  t = curl_getdate(&quot;06 Nov 1994 08:49:37 GMT&quot;, NULL);
  t = curl_getdate(&quot;06-Nov-94 08:49:37 GMT&quot;, NULL);
  t = curl_getdate(&quot;Nov  6 08:49:37 1994&quot;, NULL);
  t = curl_getdate(&quot;06 Nov 1994 08:49:37&quot;, NULL);
  t = curl_getdate(&quot;06-Nov-94 08:49:37&quot;, NULL);
  t = curl_getdate(&quot;1994 Nov 6 08:49:37&quot;, NULL);
  t = curl_getdate(&quot;GMT 08:49:37 06-Nov-94 Sunday&quot;, NULL);
  t = curl_getdate(&quot;94 6 Nov 08:49:37&quot;, NULL);
  t = curl_getdate(&quot;1994 Nov 6&quot;, NULL);
  t = curl_getdate(&quot;06-Nov-94&quot;, NULL);
  t = curl_getdate(&quot;Sun Nov 6 94&quot;, NULL);
  t = curl_getdate(&quot;1994.Nov.6&quot;, NULL);
  t = curl_getdate(&quot;Sun/Nov/6/94/GMT&quot;, NULL);
  t = curl_getdate(&quot;Sun, 06 Nov 1994 08:49:37 CET&quot;, NULL);
  t = curl_getdate(&quot;06 Nov 1994 08:49:37 EST&quot;, NULL);
  t = curl_getdate(&quot;Sun, 12 Sep 2004 15:05:58 -0700&quot;, NULL);
  t = curl_getdate(&quot;Sat, 11 Sep 2004 21:32:11 +0200&quot;, NULL);
  t = curl_getdate(&quot;20040912 15:05:58 -0700&quot;, NULL);
  t = curl_getdate(&quot;20040911 +0200&quot;, NULL);
}</pre> <h2>STANDARDS</h2>
<p>This parser handles date formats specified in RFC 822 (including the update in RFC 1123) using time zone name or time zone delta and RFC 850 (obsoleted by RFC 1036) and ANSI C's <i>asctime()</i> format.</p>
<p>These formats are the only ones RFC 7231 says HTTP applications may use.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>This function returns -1 when it fails to parse the date string. Otherwise it returns the number of seconds as described.</p>
<p>On systems with a signed 32-bit time_t: if the year is larger than 2037 or less than 1903, this function returns -1.</p>
<p>On systems with an unsigned 32-bit time_t: if the year is larger than 2106 or less than 1970, this function returns -1.</p>
<p>On systems with 64-bit time_t: if the year is less than 1583, this function returns -1. (The Gregorian calendar was first introduced 1582 so no &quot;real&quot; dates in this way of doing dates existed before then.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_timevalue/">CURLOPT_TIMEVALUE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_unescape/">curl_easy_unescape</a></b>(3)</p>
