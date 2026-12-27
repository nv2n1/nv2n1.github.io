---

title: "ldns_buffer_set_position(3)"
name: "ldns_buffer_set_position"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_buffer_set_position/"
description: "ldns_buffer_flip, ldns_buffer_rewind, ldns_buffer_position, ldns_buffer_set_position, ldns_buffer_skip – buffer positioning"
---

<p>ldns_buffer_flip, ldns_buffer_rewind, ldns_buffer_position, ldns_buffer_set_position, ldns_buffer_skip – buffer positioning</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_buffer_flip(ldns_buffer *buffer);
void ldns_buffer_rewind(ldns_buffer *buffer);
size_t ldns_buffer_position(const ldns_buffer *buffer);
void ldns_buffer_set_position(ldns_buffer *buffer, size_t mark);
void ldns_buffer_skip(ldns_buffer *buffer, ssize_t count);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_buffer_flip</i>() makes the buffer ready for reading the data that has been written to the buffer. The buffer's limit is set to the current position and the position is set to 0.</p>
<p><b>buffer</b>: the buffer to flip <br/> Returns void</p>
<p><i>ldns_buffer_rewind</i>() make the buffer ready for re-reading the data. The buffer's position is reset to 0. <br/> <b>buffer</b>: the buffer to rewind</p>
<p><i>ldns_buffer_position</i>() returns the current position in the buffer (as a number of bytes) <br/> <b>buffer</b>: the buffer <br/> Returns the current position</p>
<p><i>ldns_buffer_set_position</i>() sets the buffer's position to MARK. The position must be less than or equal to the buffer's limit. <br/> <b>buffer</b>: the buffer <br/> <b>mark</b>: the mark to use</p>
<p><i>ldns_buffer_skip</i>() changes the buffer's position by COUNT bytes. The position must not be moved behind the buffer's limit or before the beginning of the buffer. <br/> <b>buffer</b>: the buffer <br/> <b>count</b>: the count to use</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_buffer</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
