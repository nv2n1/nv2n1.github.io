---

title: "ldns_buffer_write_string_at(3)"
name: "ldns_buffer_write_string_at"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_buffer_write_string_at/"
description: "ldns_buffer_write_at, ldns_buffer_write, ldns_buffer_write_string_at, ldns_buffer_write_string, ldns_buffer_write_u8_at, ldns_buffer_write_u8, ldns_buffer_write_u16_at, ldns_buffer_write_u16, ldns_buffer_read_at, ldns_buffer_read, ldns_buffer_read_u8_at, ldns_buffer_read_u8, ldns_buffer_read_u16_at, ldns_buffer_read_u16, ldns_buffer_read_u32_at, ldns_buffer_read_u32, ldns_buffer_write_u32, ldns_buffer_write_u32_at – reading and writing buffers"
---

<p>ldns_buffer_write_at, ldns_buffer_write, ldns_buffer_write_string_at, ldns_buffer_write_string, ldns_buffer_write_u8_at, ldns_buffer_write_u8, ldns_buffer_write_u16_at, ldns_buffer_write_u16, ldns_buffer_read_at, ldns_buffer_read, ldns_buffer_read_u8_at, ldns_buffer_read_u8, ldns_buffer_read_u16_at, ldns_buffer_read_u16, ldns_buffer_read_u32_at, ldns_buffer_read_u32, ldns_buffer_write_u32, ldns_buffer_write_u32_at - reading and writing buffers</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_buffer_write_at(ldns_buffer *buffer, size_t at, const void *data, size_t count);
void ldns_buffer_write(ldns_buffer *buffer, const void *data, size_t count);
void ldns_buffer_write_string_at(ldns_buffer *buffer, size_t at, const char *str);
void ldns_buffer_write_string(ldns_buffer *buffer, const char *str);
void ldns_buffer_write_u8_at(ldns_buffer *buffer, size_t at, uint8_t data);
void ldns_buffer_write_u8(ldns_buffer *buffer, uint8_t data);
void ldns_buffer_write_u16_at(ldns_buffer *buffer, size_t at, uint16_t data);
void ldns_buffer_write_u16(ldns_buffer *buffer, uint16_t data);
void ldns_buffer_read_at(const ldns_buffer *buffer, size_t at, void *data, size_t count);
void ldns_buffer_read(ldns_buffer *buffer, void *data, size_t count);
uint8_t ldns_buffer_read_u8_at(const ldns_buffer *buffer, size_t at);
uint8_t ldns_buffer_read_u8(ldns_buffer *buffer);
uint16_t ldns_buffer_read_u16_at(ldns_buffer *buffer, size_t at);
uint16_t ldns_buffer_read_u16(ldns_buffer *buffer);
uint32_t ldns_buffer_read_u32_at(ldns_buffer *buffer, size_t at);
uint32_t ldns_buffer_read_u32(ldns_buffer *buffer);
void ldns_buffer_write_u32(ldns_buffer *buffer, uint32_t data);
void ldns_buffer_write_u32_at(ldns_buffer *buffer, size_t at, uint32_t data);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_buffer_write_at</i>() writes the given data to the buffer at the specified position <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: the position (in number of bytes) to write the data at <br/> <b>data</b>: pointer to the data to write to the buffer <br/> <b>count</b>: the number of bytes of data to write</p>
<p><i>ldns_buffer_write</i>() writes count bytes of data to the current position of the buffer <br/> <b>buffer</b>: the buffer <br/> <b>data</b>: the data to write <br/> <b>count</b>: the length of the data to write</p>
<p><i>ldns_buffer_write_string_at</i>() copies the given (null-delimited) string to the specified position at the buffer <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: the position in the buffer <br/> <b>str</b>: the string to write</p>
<p><i>ldns_buffer_write_string</i>() copies the given (null-delimited) string to the current position at the buffer <br/> <b>buffer</b>: the buffer <br/> <b>str</b>: the string to write</p>
<p><i>ldns_buffer_write_u8_at</i>() writes the given byte of data at the given position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: the position in the buffer <br/> <b>data</b>: the 8 bits to write</p>
<p><i>ldns_buffer_write_u8</i>() writes the given byte of data at the current position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>data</b>: the 8 bits to write</p>
<p><i>ldns_buffer_write_u16_at</i>() writes the given 2 byte integer at the given position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: the position in the buffer <br/> <b>data</b>: the 16 bits to write</p>
<p><i>ldns_buffer_write_u16</i>() writes the given 2 byte integer at the current position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>data</b>: the 16 bits to write</p>
<p><i>ldns_buffer_read_at</i>() copies count bytes of data at the given position to the given data-array <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: the position in the buffer to start <br/> <b>data</b>: buffer to copy to <br/> <b>count</b>: the length of the data to copy</p>
<p><i>ldns_buffer_read</i>() copies count bytes of data at the current position to the given data-array <br/> <b>buffer</b>: the buffer <br/> <b>data</b>: buffer to copy to <br/> <b>count</b>: the length of the data to copy</p>
<p><i>ldns_buffer_read_u8_at</i>() returns the byte value at the given position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: the position in the buffer <br/> Returns 1 byte integer</p>
<p><i>ldns_buffer_read_u8</i>() returns the byte value at the current position in the buffer <br/> <b>buffer</b>: the buffer <br/> Returns 1 byte integer</p>
<p><i>ldns_buffer_read_u16_at</i>() returns the 2-byte integer value at the given position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: position in the buffer <br/> Returns 2 byte integer</p>
<p><i>ldns_buffer_read_u16</i>() returns the 2-byte integer value at the current position in the buffer <br/> <b>buffer</b>: the buffer <br/> Returns 2 byte integer</p>
<p><i>ldns_buffer_read_u32_at</i>() returns the 4-byte integer value at the given position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: position in the buffer <br/> Returns 4 byte integer</p>
<p><i>ldns_buffer_read_u32</i>() returns the 4-byte integer value at the current position in the buffer <br/> <b>buffer</b>: the buffer <br/> Returns 4 byte integer</p>
<p><i>ldns_buffer_write_u32</i>() writes the given 4 byte integer at the current position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>data</b>: the 32 bits to write</p>
<p><i>ldns_buffer_write_u32_at</i>() writes the given 4 byte integer at the given position in the buffer <br/> <b>buffer</b>: the buffer <br/> <b>at</b>: the position in the buffer <br/> <b>data</b>: the 32 bits to write</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_buffer</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
