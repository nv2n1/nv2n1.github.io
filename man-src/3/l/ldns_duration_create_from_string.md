---
title: "ldns_duration_create_from_string(3)"
name: "ldns_duration_create_from_string"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_duration_create_from_string/"
description: "ldns_duration_type, ldns_duration_create, ldns_duration_create_from_string, ldns_duration_cleanup, ldns_duration_compare, ldns_duration2string, ldns_duration2time – duration type and related functions"
---

<p>ldns_duration_type, ldns_duration_create, ldns_duration_create_from_string, ldns_duration_cleanup, ldns_duration_compare, ldns_duration2string, ldns_duration2time – duration type and related functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_duration_type* ldns_duration_create(void);
ldns_duration_type* ldns_duration_create_from_string(const char* str);
void ldns_duration_cleanup(ldns_duration_type* duration);
int ldns_duration_compare(const ldns_duration_type* d1, const ldns_duration_type* d2);
char* ldns_duration2string(const ldns_duration_type* duration);
time_t ldns_duration2time(const ldns_duration_type* duration);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_duration_type</i> <br/> Duration.</p>
<p>struct ldns_duration_struct <br/> { <br/> time_t years; <br/> time_t months; <br/> time_t weeks; <br/> time_t days; <br/> time_t hours; <br/> time_t minutes; <br/> time_t seconds; <br/> };</p>
<p>typedef struct ldns_duration_struct ldns_duration_type;</p>
<p><i>ldns_duration_create</i>() Create a new 'instant' duration. <br/> Returns ldns_duration_type* created duration</p>

<p><i>ldns_duration_create_from_string</i>() Create a duration from string. <br/> <b>str</b>: string-format duration <br/> Returns ldns_duration_type* created duration</p>

<p><i>ldns_duration_cleanup</i>() Clean up duration. <br/> <b>duration</b>: duration to be cleaned up</p>

<p><i>ldns_duration_compare</i>() Compare durations. <br/> <b>d1</b>: one duration <br/> <b>d2</b>: another duration <br/> Returns int 0 if equal, -1 if d1 &lt; d2, 1 if d2 &lt; d1</p>

<p><i>ldns_duration2string</i>() Convert a duration to a string. <br/> <b>duration</b>: duration to be converted <br/> Returns char* string-format duration</p>

<p><i>ldns_duration2time</i>() Convert a duration to a time. <br/> <b>duration</b>: duration to be converted <br/> Returns time_t time-format duration</p>
 <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
