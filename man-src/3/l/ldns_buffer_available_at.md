---

title: "ldns_buffer_available_at(3)"
name: "ldns_buffer_available_at"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_buffer_available_at/"
description: "ldns_buffer_remaining_at, ldns_buffer_remaining, ldns_buffer_available_at, ldns_buffer_available, ldns_buffer_status, ldns_buffer_status_ok – check buffer status"
---

<p>ldns_buffer_remaining_at, ldns_buffer_remaining, ldns_buffer_available_at, ldns_buffer_available, ldns_buffer_status, ldns_buffer_status_ok – check buffer status</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
size_t ldns_buffer_remaining_at(const ldns_buffer *buffer, size_t at);
size_t ldns_buffer_remaining(const ldns_buffer *buffer);
int ldns_buffer_available_at(const ldns_buffer *buffer, size_t at, size_t count);
int ldns_buffer_available(const ldns_buffer *buffer, size_t count);
ldns_status ldns_buffer_status(const ldns_buffer *buffer);
bool ldns_buffer_status_ok(const ldns_buffer *buffer);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_buffer_remaining_at</i>() returns the number of bytes remaining between the indicated position and the limit. <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: indicated position <br/> Returns number of bytes</p>
<p><i>ldns_buffer_remaining</i>() returns the number of bytes remaining between the buffer's position and limit. <br/> <b>buffer</b>: the buffer <br/> Returns the number of bytes</p>
<p><i>ldns_buffer_available_at</i>() checks if the buffer has at least COUNT more bytes available. Before reading or writing the caller needs to ensure enough space is available! <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: indicated position <br/> <b>count</b>: how much is available <br/> Returns true or false (as int?)</p>
<p><i>ldns_buffer_available</i>() checks if the buffer has count bytes available at the current position <br/> <b>buffer</b>: the buffer <br/> <b>count</b>: how much is available <br/> Returns true or false (as int?)</p>
<p><i>ldns_buffer_status</i>() returns the status of the buffer \param[in] buffer <br/> Returns the status</p>
<p><i>ldns_buffer_status_ok</i>() returns true if the status of the buffer is LDNS_STATUS_OK, false otherwise <br/> <b>buffer</b>: the buffer <br/> Returns true or false</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_buffer</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
