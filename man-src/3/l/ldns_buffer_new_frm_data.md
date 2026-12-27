---

title: "ldns_buffer_new_frm_data(3)"
name: "ldns_buffer_new_frm_data"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_buffer_new_frm_data/"
description: "ldns_buffer, ldns_buffer_new, ldns_buffer_new_frm_data, ldns_buffer_clear, ldns_buffer_printf, ldns_buffer_free, ldns_buffer_copy, ldns_buffer_export, ldns_buffer_export2str, ldns_buffer2str – buffers"
---

<p>ldns_buffer, ldns_buffer_new, ldns_buffer_new_frm_data, ldns_buffer_clear, ldns_buffer_printf, ldns_buffer_free, ldns_buffer_copy, ldns_buffer_export, ldns_buffer_export2str, ldns_buffer2str – buffers</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_buffer* ldns_buffer_new(size_t capacity);
void ldns_buffer_new_frm_data(ldns_buffer *buffer, const void *data, size_t size);
void ldns_buffer_clear(ldns_buffer *buffer);
int ldns_buffer_printf(ldns_buffer *buffer, const char *format, ...);
void ldns_buffer_free(ldns_buffer *buffer);
void ldns_buffer_copy(ldns_buffer* result, const ldns_buffer* from);
void* ldns_buffer_export(ldns_buffer *buffer);
char* ldns_buffer_export2str(ldns_buffer *buffer);
char* ldns_buffer2str(ldns_buffer *buffer);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_buffer</i> <br/> implementation of buffers to ease operations</p>
<p>ldns_buffers can contain arbitrary information, per octet. You can write <br/> to the current end of a buffer, read from the current position, and <br/> access any data within it.</p>
<p>Example use of buffers is in the source code of \ref host2str.c <br/> struct ldns_struct_buffer <br/> { <br/> <b>The current position used for reading/writing:</b> <br/> size_t _position;</p>
<p>	<b>The read/write limit:</b> <br/> size_t _limit;</p>
<p>	<b>The amount of data the buffer can contain:</b> <br/> size_t _capacity;</p>
<p>	<b>The data contained in the buffer:</b> <br/> uint8_t *_data;</p>
<p>	<b>If the buffer is fixed it cannot be resized:</b> <br/> unsigned _fixed : 1;</p>
<p>	/** The current state of the buffer. If writing to the buffer fails <br/> * for any reason, this value is changed. This way, you can perform <br/> * multiple writes in sequence and check for success afterwards. */ <br/> ldns_status _status; <br/> }; <br/> typedef struct ldns_struct_buffer ldns_buffer;</p>
<p><i>ldns_buffer_new</i>() creates a new buffer with the specified capacity.</p>
<p><b>capacity</b>: the size (in bytes) to allocate for the buffer <br/> Returns the created buffer</p>
<p><i>ldns_buffer_new_frm_data</i>() creates a buffer with the specified data. The data IS copied and MEMORY allocations are done. The buffer is not fixed and can be resized using buffer_reserve().</p>
<p><b>buffer</b>: pointer to the buffer to put the data in <br/> <b>data</b>: the data to encapsulate in the buffer <br/> <b>size</b>: the size of the data</p>
<p><i>ldns_buffer_clear</i>() clears the buffer and make it ready for writing. The buffer's limit is set to the capacity and the position is set to 0. <br/> <b>buffer</b>: the buffer to clear</p>
<p><i>ldns_buffer_printf</i>() prints to the buffer, increasing the capacity if required using buffer_reserve(). The buffer's position is set to the terminating '\\0' Returns the number of characters written (not including the terminating '\\0') or -1 on failure.</p>
<p><i>ldns_buffer_free</i>() frees the buffer. <br/> <b>*buffer</b>: the buffer to be freed <br/> Returns void</p>
<p><i>ldns_buffer_copy</i>() Copy contents of the from buffer to the result buffer and then flips the result buffer. Data will be silently truncated if the result buffer is too small. <br/> <b>*result</b>: resulting buffer which is copied to. <br/> <b>*from</b>: what to copy to result.</p>
<p><i>ldns_buffer_export</i>() Makes the buffer fixed and returns a pointer to the data. The caller is responsible for free'ing the result. <br/> <b>*buffer</b>: the buffer to be exported <br/> Returns void</p>
<p><i>ldns_buffer_export2str</i>() Exports and returns the data in the buffer as a null terminated char * string. The returned string must be freed by the caller. The buffer must be in write modus and may thus not have been flipped. The buffer is fixed after this function returns.</p>
<p><b>buffer</b>: buffer containing char * data <br/> Returns null terminated char * data, or NULL on error</p>
<p><i>ldns_buffer2str</i>() Returns a copy of the data in the buffer as a null terminated char * string. The returned string must be freed by the caller. The buffer must be in write modus and may thus not have been flipped.</p>
<p><b>buffer</b>: buffer containing char * data <br/> Returns null terminated char * data, or NULL on error</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_buffer_flip</i>, <i>ldns_buffer_rewind</i>, <i>ldns_buffer_position</i>, <i>ldns_buffer_set_position</i>, <i>ldns_buffer_skip</i>, <i>ldns_buffer_limit</i>, <i>ldns_buffer_set_limit</i>, <i>ldns_buffer_capacity</i>, <i>ldns_buffer_set_capacity</i>, <i>ldns_buffer_reserve</i>, <i>ldns_buffer_at</i>, <i>ldns_buffer_begin</i>, <i>ldns_buffer_end</i>, <i>ldns_buffer_current</i>, <i>ldns_buffer_remaining_at</i>, <i>ldns_buffer_remaining</i>, <i>ldns_buffer_available_at</i>, <i>ldns_buffer_available</i>, <i>ldns_buffer_status</i>, <i>ldns_buffer_status_ok</i>, <i>ldns_buffer_write_at</i>, <i>ldns_buffer_write</i>, <i>ldns_buffer_write_string_at</i>, <i>ldns_buffer_write_string</i>, <i>ldns_buffer_write_u8_at</i>, <i>ldns_buffer_write_u8</i>, <i>ldns_buffer_write_u16_at</i>, <i>ldns_buffer_write_u16</i>, <i>ldns_buffer_read_at</i>, <i>ldns_buffer_read</i>, <i>ldns_buffer_read_u8_at</i>, <i>ldns_buffer_read_u8</i>, <i>ldns_buffer_read_u16_at</i>, <i>ldns_buffer_read_u16</i>, <i>ldns_buffer_read_u32_at</i>, <i>ldns_buffer_read_u32</i>, <i>ldns_buffer_write_u32</i>, <i>ldns_buffer_write_u32_at</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
