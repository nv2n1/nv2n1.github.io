---
title: "Buffer(3)"
name: "buffer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-buffer/"
description: "Buffer – Extensible buffers."
---

<p>Buffer – Extensible buffers.</p> <h2>Module</h2>
<p>Module Buffer</p> <h2>Documentation</h2>
<p>Module <b>Buffer</b> <br/> : <b>sig end</b></p>

<p>Extensible buffers.</p>
<p>This module implements buffers that automatically expand as necessary. It provides accumulative concatenation of strings in linear time (instead of quadratic time when strings are concatenated pairwise). For example:</p>

<pre>     let concat_strings ss =
       let b = Buffer.create 16 in
         List.iter (Buffer.add_string b) ss;
         Buffer.contents b

</pre>

<p><b>Alert unsynchronized_access.</b> Unsynchronized accesses to buffers are a programming error.</p>

<p>Unsynchronized accesses</p>
<p>Unsynchronized accesses to a buffer may lead to an invalid buffer state. Thus, concurrent accesses to a buffer must be synchronized (for instance with a <b>Mutex.t</b> ).</p>
<p><i>type t</i></p>

<p>The abstract type of buffers.</p>

<p><i>val create</i> : <b>int -&gt; t</b></p>

<p><b>create n</b> returns a fresh buffer, initially empty. The <b>n</b> parameter is the initial size of the internal byte sequence that holds the buffer contents. That byte sequence is automatically reallocated when more than <b>n</b> characters are stored in the buffer, but shrinks back to <b>n</b> characters when <b>reset</b> is called. For best performance, <b>n</b> should be of the same order of magnitude as the number of characters that are expected to be stored in the buffer (for instance, 80 for a buffer that holds one output line). Nothing bad will happen if the buffer grows beyond that limit, however. In doubt, take <b>n = 16</b> for instance. If <b>n</b> is not between 1 and <b>Sys.max_string_length</b> , it will be clipped to that interval.</p>

<p><i>val contents</i> : <b>t -&gt; string</b></p>
<p>Return a copy of the current contents of the buffer. The buffer itself is unchanged.</p>

<p><i>val to_bytes</i> : <b>t -&gt; bytes</b></p>
<p>Return a copy of the current contents of the buffer. The buffer itself is unchanged.</p>

<p><b>Since</b> 4.02</p>

<p><i>val sub</i> : <b>t -&gt; int -&gt; int -&gt; string</b></p>

<p><b>Buffer.sub b off len</b> returns a copy of <b>len</b> bytes from the current contents of the buffer <b>b</b> , starting at offset <b>off</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>off</b> and <b>len</b> do not designate a valid range of <b>b</b> .</p>

<p><i>val blit</i> : <b>t -&gt; int -&gt; bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>Buffer.blit src srcoff dst dstoff len</b> copies <b>len</b> characters from the current contents of the buffer <b>src</b> , starting at offset <b>srcoff</b> to <b>dst</b> , starting at character <b>dstoff</b> .</p>

<p><b>Since</b> 3.11.2</p>

<p><b>Raises Invalid_argument</b> if <b>srcoff</b> and <b>len</b> do not designate a valid range of <b>src</b> , or if <b>dstoff</b> and <b>len</b> do not designate a valid range of <b>dst</b> .</p>

<p><i>val nth</i> : <b>t -&gt; int -&gt; char</b></p>
<p>Get the n-th character of the buffer.</p>

<p><b>Raises Invalid_argument</b> if index out of bounds</p>

<p><i>val length</i> : <b>t -&gt; int</b></p>
<p>Return the number of characters currently contained in the buffer.</p>

<p><i>val clear</i> : <b>t -&gt; unit</b></p>
<p>Empty the buffer.</p>

<p><i>val reset</i> : <b>t -&gt; unit</b></p>
<p>Empty the buffer and deallocate the internal byte sequence holding the buffer contents, replacing it with the initial internal byte sequence of length <b>n</b> that was allocated by <b>Buffer.create</b> <b>n</b> . For long-lived buffers that may have grown a lot, <b>reset</b> allows faster reclamation of the space used by the buffer.</p>

<p><i>val output_buffer</i> : <b>out_channel -&gt; t -&gt; unit</b></p>

<p><b>output_buffer oc b</b> writes the current contents of buffer <b>b</b> on the output channel <b>oc</b> .</p>

<p><i>val truncate</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>truncate b len</b> truncates the length of <b>b</b> to <b>len</b> Note: the internal byte sequence is not shortened.</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if <b>len &lt; 0</b> or <b>len &gt; length b</b> .</p>

 <h3>Appending</h3>
<p>Note: all <b>add_*</b> operations can raise <b>Failure</b> if the internal byte sequence of the buffer would need to grow beyond <b>Sys.max_string_length</b> .</p>
<p><i>val add_char</i> : <b>t -&gt; char -&gt; unit</b></p>

<p><b>add_char b c</b> appends the character <b>c</b> at the end of buffer <b>b</b> .</p>

<p><i>val add_utf_8_uchar</i> : <b>t -&gt; Uchar.t -&gt; unit</b></p>

<p><b>add_utf_8_uchar b u</b> appends the UTF-8 encoding of <b>u</b> at the end of buffer <b>b</b> .</p>

<p><b>Since</b> 4.06</p>

<p><i>val add_utf_16le_uchar</i> : <b>t -&gt; Uchar.t -&gt; unit</b></p>

<p><b>add_utf_16le_uchar b u</b> appends the UTF-16LE encoding of <b>u</b> at the end of buffer <b>b</b> .</p>

<p><b>Since</b> 4.06</p>

<p><i>val add_utf_16be_uchar</i> : <b>t -&gt; Uchar.t -&gt; unit</b></p>

<p><b>add_utf_16be_uchar b u</b> appends the UTF-16BE encoding of <b>u</b> at the end of buffer <b>b</b> .</p>

<p><b>Since</b> 4.06</p>

<p><i>val add_string</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>add_string b s</b> appends the string <b>s</b> at the end of buffer <b>b</b> .</p>

<p><i>val add_bytes</i> : <b>t -&gt; bytes -&gt; unit</b></p>

<p><b>add_bytes b s</b> appends the byte sequence <b>s</b> at the end of buffer <b>b</b> .</p>

<p><b>Since</b> 4.02</p>

<p><i>val add_substring</i> : <b>t -&gt; string -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>add_substring b s ofs len</b> takes <b>len</b> characters from offset <b>ofs</b> in string <b>s</b> and appends them at the end of buffer <b>b</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>ofs</b> and <b>len</b> do not designate a valid range of <b>s</b> .</p>

<p><i>val add_subbytes</i> : <b>t -&gt; bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>add_subbytes b s ofs len</b> takes <b>len</b> characters from offset <b>ofs</b> in byte sequence <b>s</b> and appends them at the end of buffer <b>b</b> .</p>

<p><b>Since</b> 4.02</p>

<p><b>Raises Invalid_argument</b> if <b>ofs</b> and <b>len</b> do not designate a valid range of <b>s</b> .</p>

<p><i>val add_substitute</i> : <b>t -&gt; (string -&gt; string) -&gt; string -&gt; unit</b></p>

<p><b>add_substitute b f s</b> appends the string pattern <b>s</b> at the end of buffer <b>b</b> with substitution. The substitution process looks for variable references in the pattern and substitutes each variable reference with its value, as obtained by applying the mapping <b>f</b> to the variable name. Inside the string pattern, a variable reference is a non-escaped <b>$</b> immediately followed by a variable name, which is one of the following:</p>
<p>-a non empty sequence of alphanumeric or <b>_</b> characters,</p>
<p>-an arbitrary sequence of characters enclosed by a pair of matching parentheses or curly brackets. An escaped <b>$</b> character is a <b>$</b> that immediately follows a backslash character; the two characters together stand for a plain <b>$</b> .</p>

<p><i>val add_buffer</i> : <b>t -&gt; t -&gt; unit</b></p>

<p><b>add_buffer b1 b2</b> appends the current contents of buffer <b>b2</b> at the end of buffer <b>b1</b> . <b>b2</b> is not modified.</p>

<p><i>val add_channel</i> : <b>t -&gt; in_channel -&gt; int -&gt; unit</b></p>

<p><b>add_channel b ic n</b> reads at most <b>n</b> characters from the input channel <b>ic</b> and stores them at the end of buffer <b>b</b> .</p>

<p><b>Raises End_of_file</b> if the channel contains fewer than <b>n</b> characters. In this case, the characters are still added to the buffer, so as to avoid loss of data.</p>

<p><b>Raises Invalid_argument</b> if <b>len &lt; 0</b> or <b>len &gt; Sys.max_string_length</b> .</p>

 <h3>Buffers and Sequences</h3>
<p><i>val to_seq</i> : <b>t -&gt; char Seq.t</b></p>
<p>Iterate on the buffer, in increasing order.</p>
<p>The behavior is not specified if the buffer is modified during iteration.</p>

<p><b>Since</b> 4.07</p>

<p><i>val to_seqi</i> : <b>t -&gt; (int * char) Seq.t</b></p>
<p>Iterate on the buffer, in increasing order, yielding indices along chars.</p>
<p>The behavior is not specified if the buffer is modified during iteration.</p>

<p><b>Since</b> 4.07</p>

<p><i>val add_seq</i> : <b>t -&gt; char Seq.t -&gt; unit</b></p>
<p>Add chars to the buffer</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>char Seq.t -&gt; t</b></p>
<p>Create a buffer from the generator</p>

<p><b>Since</b> 4.07</p>

 <h3>Binary encoding of integers</h3>
<p>The functions in this section append binary encodings of integers to buffers.</p>
<p>Little-endian (resp. big-endian) encoding means that least (resp. most) significant bytes are stored first. Big-endian is also known as network byte order. Native-endian encoding is either little-endian or big-endian depending on <b>Sys.big_endian</b> .</p>
<p>32-bit and 64-bit integers are represented by the <b>int32</b> and <b>int64</b> types, which can be interpreted either as signed or unsigned numbers.</p>
<p>8-bit and 16-bit integers are represented by the <b>int</b> type, which has more bits than the binary encoding. Functions that encode these values truncate their inputs to their least significant bytes.</p>
<p><i>val add_uint8</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>add_uint8 b i</b> appends a binary unsigned 8-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int8</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>add_int8 b i</b> appends a binary signed 8-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_uint16_ne</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>add_uint16_ne b i</b> appends a binary native-endian unsigned 16-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_uint16_be</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>add_uint16_be b i</b> appends a binary big-endian unsigned 16-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_uint16_le</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>add_uint16_le b i</b> appends a binary little-endian unsigned 16-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int16_ne</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>add_int16_ne b i</b> appends a binary native-endian signed 16-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int16_be</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>add_int16_be b i</b> appends a binary big-endian signed 16-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int16_le</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>add_int16_le b i</b> appends a binary little-endian signed 16-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int32_ne</i> : <b>t -&gt; int32 -&gt; unit</b></p>

<p><b>add_int32_ne b i</b> appends a binary native-endian 32-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int32_be</i> : <b>t -&gt; int32 -&gt; unit</b></p>

<p><b>add_int32_be b i</b> appends a binary big-endian 32-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int32_le</i> : <b>t -&gt; int32 -&gt; unit</b></p>

<p><b>add_int32_le b i</b> appends a binary little-endian 32-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int64_ne</i> : <b>t -&gt; int64 -&gt; unit</b></p>

<p><b>add_int64_ne b i</b> appends a binary native-endian 64-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int64_be</i> : <b>t -&gt; int64 -&gt; unit</b></p>

<p><b>add_int64_be b i</b> appends a binary big-endian 64-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val add_int64_le</i> : <b>t -&gt; int64 -&gt; unit</b></p>

<p><b>add_int64_ne b i</b> appends a binary little-endian 64-bit integer <b>i</b> to <b>b</b> .</p>

<p><b>Since</b> 4.08</p>
