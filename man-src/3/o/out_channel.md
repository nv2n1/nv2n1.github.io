---
title: "Out_channel(3)"
name: "out_channel"
section: "3"
letter: "o"
url: "/docs/linux/man/3-out_channel/"
description: "Out_channel – Output channels."
---

<p>Out_channel – Output channels.</p> <h2>Module</h2>
<p>Module Out_channel</p> <h2>Documentation</h2>
<p>Module <b>Out_channel</b> <br/> : <b>sig end</b></p>

<p>Output channels.</p>
<p>This module provides functions for working with output channels.</p>
<p>See <b>Out_channel.examples</b> below.</p>

<p><b>Since</b> 4.14</p>

 <h3>Channels</h3>
<p><i>type t</i> = <b>out_channel</b></p>

<p>The type of output channel.</p>

<p><i>type open_flag</i> = <b>open_flag</b> = <br/> | Open_rdonly (* open for reading. <br/> *) <br/> | Open_wronly (* open for writing. <br/> *) <br/> | Open_append (* open for appending: always write at end of file. <br/> *) <br/> | Open_creat (* create the file if it does not exist. <br/> *) <br/> | Open_trunc (* empty the file if it already exists. <br/> *) <br/> | Open_excl (* fail if Open_creat and the file already exists. <br/> *) <br/> | Open_binary (* open in binary mode (no conversion). <br/> *) <br/> | Open_text (* open in text mode (may perform conversions). <br/> *) <br/> | Open_nonblock (* open in non-blocking mode. <br/> *)</p>

<p>Opening modes for <b>Out_channel.open_gen</b> .</p>

<p><i>val stdout</i> : <b>t</b></p>
<p>The standard output for the process.</p>

<p><i>val stderr</i> : <b>t</b></p>
<p>The standard error output for the process.</p>

<p><i>val open_bin</i> : <b>string -&gt; t</b></p>
<p>Open the named file for writing, and return a new output channel on that file, positioned at the beginning of the file. The file is truncated to zero length if it already exists. It is created if it does not already exists.</p>

<p><i>val open_text</i> : <b>string -&gt; t</b></p>
<p>Same as <b>Out_channel.open_bin</b> , but the file is opened in text mode, so that newline translation takes place during writes. On operating systems that do not distinguish between text mode and binary mode, this function behaves like <b>Out_channel.open_bin</b> .</p>

<p><i>val open_gen</i> : <b>open_flag list -&gt; int -&gt; string -&gt; t</b></p>

<p><b>open_gen mode perm filename</b> opens the named file for writing, as described above. The extra argument <b>mode</b> specifies the opening mode. The extra argument <b>perm</b> specifies the file permissions, in case the file must be created. <b>Out_channel.open_text</b> and <b>Out_channel.open_bin</b> are special cases of this function.</p>

<p><i>val with_open_bin</i> : <b>string -&gt; (t -&gt; 'a) -&gt; 'a</b></p>

<p><b>with_open_bin fn f</b> opens a channel <b>oc</b> on file <b>fn</b> and returns <b>f</b> <br/> oc . After <b>f</b> returns, either with a value or by raising an exception, <b>oc</b> is guaranteed to be closed.</p>

<p><i>val with_open_text</i> : <b>string -&gt; (t -&gt; 'a) -&gt; 'a</b></p>
<p>Like <b>Out_channel.with_open_bin</b> , but the channel is opened in text mode (see <b>Out_channel.open_text</b> ).</p>

<p><i>val with_open_gen</i> : <b>open_flag list -&gt; int -&gt; string -&gt; (t -&gt; 'a) -&gt; 'a</b></p>
<p>Like <b>Out_channel.with_open_bin</b> , but can specify the opening mode and file permission, in case the file must be created (see <b>Out_channel.open_gen</b> ).</p>

<p><i>val close</i> : <b>t -&gt; unit</b></p>
<p>Close the given channel, flushing all buffered write operations. Output functions raise a <b>Sys_error</b> exception when they are applied to a closed output channel, except <b>Out_channel.close</b> and <b>Out_channel.flush</b> , which do nothing when applied to an already closed channel. Note that <b>Out_channel.close</b> may raise <b>Sys_error</b> if the operating system signals an error when flushing or closing.</p>

<p><i>val close_noerr</i> : <b>t -&gt; unit</b></p>
<p>Same as <b>Out_channel.close</b> , but ignore all errors.</p>

 <h3>Output</h3>
<p><i>val output_char</i> : <b>t -&gt; char -&gt; unit</b></p>
<p>Write the character on the given output channel.</p>

<p><i>val output_byte</i> : <b>t -&gt; int -&gt; unit</b></p>
<p>Write one 8-bit integer (as the single character with that code) on the given output channel. The given integer is taken modulo 256.</p>

<p><i>val output_string</i> : <b>t -&gt; string -&gt; unit</b></p>
<p>Write the string on the given output channel.</p>

<p><i>val output_bytes</i> : <b>t -&gt; bytes -&gt; unit</b></p>
<p>Write the byte sequence on the given output channel.</p>

 <h3>Advanced output</h3>
<p><i>val output</i> : <b>t -&gt; bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>output oc buf pos len</b> writes <b>len</b> characters from byte sequence <b>buf</b> , starting at offset <b>pos</b> , to the given output channel <b>oc</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid range of <b>buf</b> .</p>

<p><i>val output_substring</i> : <b>t -&gt; string -&gt; int -&gt; int -&gt; unit</b></p>
<p>Same as <b>Out_channel.output</b> but take a string as argument instead of a byte sequence.</p>

<p><i>val output_bigarray</i> : <b>t -&gt;</b> <b>('a, Bigarray.int8_unsigned_elt, Bigarray.c_layout)</b> <b>Bigarray.Array1.t -&gt; int -&gt; int -&gt; unit</b></p>
<p>Same as <b>Out_channel.output</b> but take the data from a bigarray.</p>

<p><b>Since</b> 5.2</p>

 <h3>Flushing</h3>
<p><i>val flush</i> : <b>t -&gt; unit</b></p>
<p>Flush the buffer associated with the given output channel, performing all pending writes on that channel. Interactive programs must be careful about flushing standard output and standard error at the right time.</p>

<p><i>val flush_all</i> : <b>unit -&gt; unit</b></p>
<p>Flush all open output channels; ignore errors.</p>

 <h3>Seeking</h3>
<p><i>val seek</i> : <b>t -&gt; int64 -&gt; unit</b></p>

<p><b>seek chan pos</b> sets the current writing position to <b>pos</b> for channel <b>chan</b> . This works only for regular files. On files of other kinds (such as terminals, pipes and sockets), the behavior is unspecified.</p>

<p><i>val pos</i> : <b>t -&gt; int64</b></p>
<p>Return the current writing position for the given channel. Does not work on channels opened with the <b>Open_append</b> flag (returns unspecified results).</p>
<p>For files opened in text mode under Windows, the returned position is approximate (owing to end-of-line conversion); in particular, saving the current position with <b>Out_channel.pos</b> , then going back to this position using <b>Out_channel.seek</b> will not work. For this programming idiom to work reliably and portably, the file must be opened in binary mode.</p>

 <h3>Attributes</h3>
<p><i>val length</i> : <b>t -&gt; int64</b></p>
<p>Return the size (number of characters) of the regular file on which the given channel is opened. If the channel is opened on a file that is not a regular file, the result is meaningless.</p>

<p><i>val set_binary_mode</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>set_binary_mode oc true</b> sets the channel <b>oc</b> to binary mode: no translations take place during output.</p>

<p><b>set_binary_mode oc false</b> sets the channel <b>oc</b> to text mode: depending on the operating system, some translations may take place during output. For instance, under Windows, end-of-lines will be translated from <b>\n</b> to <b>\r\n</b> .</p>
<p>This function has no effect under operating systems that do not distinguish between text mode and binary mode.</p>

<p><i>val is_binary_mode</i> : <b>t -&gt; bool</b></p>

<p><b>is_binary_mode oc</b> returns whether the channel <b>oc</b> is in binary mode (see <b>Out_channel.set_binary_mode</b> ).</p>

<p><b>Since</b> 5.2</p>

<p><i>val set_buffered</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>set_buffered oc true</b> sets the channel <b>oc</b> to buffered mode. In this mode, data output on <b>oc</b> will be buffered until either the internal buffer is full or the function <b>Out_channel.flush</b> or <b>Out_channel.flush_all</b> is called, at which point it will be sent to the output device.</p>

<p><b>set_buffered oc false</b> sets the channel <b>oc</b> to unbuffered mode. In this mode, data output on <b>oc</b> will be sent to the output device immediately.</p>
<p>All channels are open in buffered mode by default.</p>

<p><i>val is_buffered</i> : <b>t -&gt; bool</b></p>

<p><b>is_buffered oc</b> returns whether the channel <b>oc</b> is buffered (see <b>Out_channel.set_buffered</b> ).</p>

<p><i>val isatty</i> : <b>t -&gt; bool</b></p>

<p><b>isatty oc</b> is <b>true</b> if <b>oc</b> refers to a terminal or console window, <b>false</b> otherwise.</p>

<p><b>Since</b> 5.1</p>

 <h3>Examples</h3>
<p>Writing the contents of a file:</p>
<pre>      let write_file file s =
        Out_channel.with_open_bin file
          (fun oc -&gt; Out_channel.output_string oc s))
    
</pre>
