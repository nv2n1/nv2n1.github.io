---

title: "ldns_buffer_set_capacity(3)"
name: "ldns_buffer_set_capacity"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_buffer_set_capacity/"
description: "ldns_buffer_limit, ldns_buffer_set_limit, ldns_buffer_capacity, ldns_buffer_set_capacity, ldns_buffer_reserve, ldns_buffer_at, ldns_buffer_begin, ldns_buffer_end, ldns_buffer_current – buffer limits and pointers"
---

<p>ldns_buffer_limit, ldns_buffer_set_limit, ldns_buffer_capacity, ldns_buffer_set_capacity, ldns_buffer_reserve, ldns_buffer_at, ldns_buffer_begin, ldns_buffer_end, ldns_buffer_current – buffer limits and pointers</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
size_t ldns_buffer_limit(const ldns_buffer *buffer);
void ldns_buffer_set_limit(ldns_buffer *buffer, size_t limit);
size_t ldns_buffer_capacity(const ldns_buffer *buffer);
bool ldns_buffer_set_capacity(ldns_buffer *buffer, size_t capacity);
bool ldns_buffer_reserve(ldns_buffer *buffer, size_t amount);
uint8_t * ldns_buffer_at(const ldns_buffer *buffer, size_t at);
uint8_t * ldns_buffer_begin(const ldns_buffer *buffer);
uint8_t * ldns_buffer_end(const ldns_buffer *buffer);
uint8_t * ldns_buffer_current(const ldns_buffer *buffer);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_buffer_limit</i>() returns the maximum size of the buffer \param[in] buffer <br/> Returns the size</p>
<p><i>ldns_buffer_set_limit</i>() changes the buffer's limit. If the buffer's position is greater than the new limit the position is set to the limit. <br/> <b>buffer</b>: the buffer <br/> <b>limit</b>: the new limit</p>
<p><i>ldns_buffer_capacity</i>() returns the number of bytes the buffer can hold. <br/> <b>buffer</b>: the buffer <br/> Returns the number of bytes</p>
<p><i>ldns_buffer_set_capacity</i>() changes the buffer's capacity. The data is reallocated so any pointers to the data may become invalid. The buffer's limit is set to the buffer's new capacity. <br/> <b>buffer</b>: the buffer <br/> <b>capacity</b>: the capacity to use <br/> Returns whether this failed or succeeded</p>
<p><i>ldns_buffer_reserve</i>() ensures BUFFER can contain at least AMOUNT more bytes. The buffer's capacity is increased if necessary using buffer_set_capacity().</p>
<p>The buffer's limit is always set to the (possibly increased) capacity. <br/> <b>buffer</b>: the buffer <br/> <b>amount</b>: amount to use <br/> Returns whether this failed or succeeded</p>
<p><i>ldns_buffer_at</i>() returns a pointer to the data at the indicated position. <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: position <br/> Returns the pointer to the data</p>
<p><i>ldns_buffer_begin</i>() returns a pointer to the beginning of the buffer (the data at position 0). <br/> <b>buffer</b>: the buffer <br/> Returns the pointer</p>
<p><i>ldns_buffer_end</i>() returns a pointer to the end of the buffer (the data at the buffer's limit). <br/> <b>buffer</b>: the buffer <br/> Returns the pointer</p>
<p><i>ldns_buffer_current</i>() returns a pointer to the data at the buffer's current position. <br/> <b>buffer</b>: the buffer <br/> Returns the pointer</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_buffer</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
