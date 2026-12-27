---
title: "OPENSSL_gmtime_diff(3)"
name: "openssl_gmtime_diff"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_gmtime_diff/"
description: "OPENSSL_gmtime, OPENSSL_gmtime_adj, OPENSSL_gmtime_diff, OPENSSL_timegm, OPENSSL_posix_to_tm, OPENSSL_tm_to_posix – platform-agnostic OpenSSL time routines"
---

<p>OPENSSL_gmtime, OPENSSL_gmtime_adj, OPENSSL_gmtime_diff, OPENSSL_timegm, OPENSSL_posix_to_tm, OPENSSL_tm_to_posix – platform-agnostic OpenSSL time routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 struct tm *OPENSSL_gmtime(const time_t *timer, struct tm *result);
 int OPENSSL_gmtime_adj(struct tm *tm, int offset_day, long offset_sec);
 int OPENSSL_gmtime_diff(int *pday, int *psec,
                        const struct tm *from, const struct tm *to);
 #include &lt;openssl/posix_time.h&gt;
 int OPENSSL_timegm(const struct tm *tm, time_t *out_time);
 int OPENSSL_posix_to_tm(int64_t time, struct tm *out_tm);
 int OPENSSL_tm_to_posix(struct tm t_tm, int64_t *out);</code></pre><h2>DESCRIPTION</h2>
<p><b>OPENSSL_gmtime()</b> returns the Unix/Posix time specified by <i>timer</i> into the provided <i>result</i> argument. |timer| must be a value of the number of seconds relative to 0 hours, 0 minutes, 0 seconds, January 1, 1970, Coordinated Universal Time, without including leap seconds, and must be in the range of the year 0 to 9999 inclusively. <i>result</i> will be zeroed, and only the fields <i>tm_year</i>, <i>tm_mon</i>, <i>tm_mday</i>, <i>tm_hour</i>, <i>tm_min</i>, and <i>tm_sec</i> will be updated in <i>result</i> on success.</p>
<p><b>OPENSSL_gmtime_adj()</b> adds the offsets in <i>offset_day</i> and <i>offset_sec</i> to <i>tm</i>.</p>
<p><b>OPENSSL_gmtime_diff()</b> calculates the difference between <i>from</i> and <i>to</i>.</p>
<p><b>OPENSSL_timegm()</b> converts a time structure in UTC time in <i>tm</i> to a time_t value in <i>out_time</i>.</p>
<p><b>OPENSSL_posix_to_tm()</b> converts a int64_t POSIX time value in <i>time</i>, to a broken out time value in <i>tm</i>. <i>time</i> must be a value of the number of seconds relative to 0 hours, 0 minutes, 0 seconds, January 1, 1970, Coordinated Universal Time, without including leap seconds, and must be in the range of the year 0 to 9999 inclusively. <i>tm</i> will be zeroed, and only the fields <i>tm_year</i>, <i>tm_mon</i>, <i>tm_mday</i>, <i>tm_hour</i>, <i>tm_min</i>, and <i>tm_sec</i> will be updated in <i>tm</i> on success.</p>
<p><b>OPENSSL_tm_to_posix()</b> converts a time value between the years 0 and 9999 in <i>tm</i> to a POSIX time value in <i>out</i>.</p> <h2>NOTES</h2>
<p>These functions are intended for use when using <i>struct tm</i> values converted from ASN1_TIME values. They are not intended for general purpose time conversions, and should not be used for other purposes.</p>
<p>When these functions use a <i>struct tm</i> as input, they consider only the <i>tm_year</i>, <i>tm_mon</i>, <i>tm_mday</i>, <i>tm_hour</i>, <i>tm_min</i>, and <i>tm_sec</i> fields of the structure, all other fields are ignored. Out of range values, including leap seconds, are not permitted.</p>
<p><b>OPENSSL_gmtime_adj()</b> converts <i>tm</i> into a days and seconds value, adds <i>offset_day</i> and <i>offset_sec</i> to the values, and then converts back into a <i>struct tm</i> specified by <i>tm</i>.</p>
<p>It is an error to call <b>OPENSSL_gmtime()</b> with <i>result</i> equal to NULL. The contents of the time_t given by <i>timer</i> are stored into the <i>result</i>. Calling with <i>timer</i> equal to NULL means use the current time.</p>
<p><b>OPENSSL_gmtime_adj()</b> converts <i>tm</i> into a days and seconds value, adds the offsets, then converts back into a <i>struct tm</i> specified by <i>tm</i>.</p>
<p><b>OPENSSL_gmtime_diff()</b> calculates the difference between the two <i>struct tm</i> structures <i>from</i> and <i>to</i>. The difference in days is placed into <i>*pday</i>, the remaining seconds are placed to <i>*psec</i>. The value in <i>*psec</i> will be less than the number of seconds per day (86400).</p> <h2>RETURN VALUES</h2>
<p><b>OPENSSL_gmtime()</b> returns <i>result</i> on success or NULL for failure. It can fail if the input time is outside of the range of year 0 to 9999.</p>
<p><b>OPENSSL_posix_to_tm()</b> return 1 for success or 0 on failure. It can fail if the input time is outside of the range of year 0 to 9999.</p>
<p><b>OPENSSL_timegm()</b> and <b>OPENSSL_tm_to_posix()</b> return 1 for success or 0 for failure. <b>OpenSSL_timegm()</b> can fail it the time is not representable in a time_t, and both may fail on invalid or out of range input in the input tm.</p>
<p><b>OPENSSL_gmtime_adj()</b> and <b>OPENSSL_gmtime_diff()</b> return 0 on error, and 1 on success.</p> <h2>BUGS</h2>
<p><b>OPENSSL_gmtime()</b> and <b>OPENSSL_timegm()</b> are not platform-agnostic due to possible limitations in the range of the platform <i>time_t</i> type. <b>OPENSSL_posix_to_tm()</b> and <b>OPENSSL_tm_to_posix()</b> provide similar functionality in a platform independent manner.</p> <h2>HISTORY</h2>
<p><b>OPENSSL_gmtime()</b> returns NULL on error, or <i>result</i> on success.</p>
<p><b>OPENSSL_gmtime()</b>, <b>OPENSSL_gmtime_adj()</b> and <b>OPENSSL_gmtime_diff()</b> have been in OpenSSL since 1.0.0. <b>OPENSSL_timegm()</b>, <b>OPENSSL_posix_to_tm()</b> and <b>OPENSSL_tm_to_posix()</b> were originally from BoringSSL and have been in OpenSSL since 4.0.0</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
