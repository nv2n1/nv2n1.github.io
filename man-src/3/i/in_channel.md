---
title: "In_channel(3)"
name: "in_channel"
section: "3"
letter: "i"
url: "/docs/linux/man/3-in_channel/"
description: "In_channel – Input channels."
---

<p>In_channel – Input channels.</p> <h2>Module</h2>
<p>Module In_channel</p> <h2>Documentation</h2>
<p>Module <b>In_channel</b> <br/> : <b>sig end</b></p>

<p>Input channels.</p>
<p>This module provides functions for working with input channels.</p>
<p>See <b>In_channel.examples</b> below.</p>

<p><b>Since</b> 4.14</p>

 <h3>Channels</h3>
<p><i>type t</i> = <b>in_channel</b></p>

<p>The type of input channel.</p>

<p><i>type open_flag</i> = <b>open_flag</b> = <br/> | Open_rdonly (* open for reading. <br/> *) <br/> | Open_wronly (* open for writing. <br/> *) <br/> | Open_append (* open for appending: always write at end of file. <br/> *) <br/> | Open_creat (* create the file if it does not exist. <br/> *) <br/> | Open_trunc (* empty the file if it already exists. <br/> *) <br/> | Open_excl (* fail if Open_creat and the file already exists. <br/> *) <br/> | Open_binary (* open in binary mode (no conversion). <br/> *) <br/> | Open_text (* open in text mode (may perform conversions). <br/> *) <br/> | Open_nonblock (* open in non-blocking mode. <br/> *)</p>

<p>Opening modes for <b>In_channel.open_gen</b> .</p>

<p><i>val stdin</i> : <b>t</b></p>
<p>The standard input for the process.</p>

<p><i>val open_bin</i> : <b>string -&gt; t</b></p>
<p>Open the named file for reading, and return a new input channel on that file, positioned at the beginning of the file.</p>

<p><i>val open_text</i> : <b>string -&gt; t</b></p>
<p>Same as <b>In_channel.open_bin</b> , but the file is opened in text mode, so that newline translation takes place during reads. On operating systems that do not distinguish between text mode and binary mode, this function behaves like <b>In_channel.open_bin</b> .</p>

<p><i>val open_gen</i> : <b>open_flag list -&gt; int -&gt; string -&gt; t</b></p>

<p><b>open_gen mode perm filename</b> opens the named file for reading, as described above. The extra arguments <b>mode</b> and <b>perm</b> specify the opening mode and file permissions. <b>In_channel.open_text</b> and <b>In_channel.open_bin</b> are special cases of this function.</p>

<p><i>val with_open_bin</i> : <b>string -&gt; (t -&gt; 'a) -&gt; 'a</b></p>

<p><b>with_open_bin fn f</b> opens a channel <b>ic</b> on file <b>fn</b> and returns <b>f</b> <br/> ic . After <b>f</b> returns, either with a value or by raising an exception, <b>ic</b> is guaranteed to be closed.</p>

<p><i>val with_open_text</i> : <b>string -&gt; (t -&gt; 'a) -&gt; 'a</b></p>
<p>Like <b>In_channel.with_open_bin</b> , but the channel is opened in text mode (see <b>In_channel.open_text</b> ).</p>

<p><i>val with_open_gen</i> : <b>open_flag list -&gt; int -&gt; string -&gt; (t -&gt; 'a) -&gt; 'a</b></p>
<p>Like <b>In_channel.with_open_bin</b> , but can specify the opening mode and file permission, in case the file must be created (see <b>In_channel.open_gen</b> ).</p>

<p><i>val close</i> : <b>t -&gt; unit</b></p>
<p>Close the given channel. Input functions raise a <b>Sys_error</b> exception when they are applied to a closed input channel, except <b>In_channel.close</b> , which does nothing when applied to an already closed channel.</p>

<p><i>val close_noerr</i> : <b>t -&gt; unit</b></p>
<p>Same as <b>In_channel.close</b> , but ignore all errors.</p>

 <h3>Input</h3>
<p><i>val input_char</i> : <b>t -&gt; char option</b></p>
<p>Read one character from the given input channel. Returns <b>None</b> if there are no more characters to read.</p>

<p><i>val input_byte</i> : <b>t -&gt; int option</b></p>
<p>Same as <b>In_channel.input_char</b> , but return the 8-bit integer representing the character. Returns <b>None</b> if the end of file was reached.</p>

<p><i>val input_line</i> : <b>t -&gt; string option</b></p>

<p><b>input_line ic</b> reads characters from <b>ic</b> until a newline or the end of file is reached. Returns the string of all characters read, without the newline (if any). Returns <b>None</b> if the end of the file has been reached. In particular, this will be the case if the last line of input is empty.</p>
<p>A newline is the character <b>\n</b> unless the file is open in text mode and <b>Sys.win32</b> is <b>true</b> in which case it is the sequence of characters <b>\r\n</b> .</p>

<p><i>val really_input_string</i> : <b>t -&gt; int -&gt; string option</b></p>

<p><b>really_input_string ic len</b> reads <b>len</b> characters from channel <b>ic</b> and returns them in a new string. Returns <b>None</b> if the end of file is reached before <b>len</b> characters have been read.</p>
<p>If the same channel is read concurrently by multiple threads, the returned string is not guaranteed to contain contiguous characters from the input.</p>

<p><i>val input_all</i> : <b>t -&gt; string</b></p>

<p><b>input_all ic</b> reads all remaining data from <b>ic</b> .</p>
<p>If the same channel is read concurrently by multiple threads, the returned string is not guaranteed to contain contiguous characters from the input.</p>

<p><i>val input_lines</i> : <b>t -&gt; string list</b></p>

<p><b>input_lines ic</b> reads lines using <b>In_channel.input_line</b> until the end of file is reached. It returns the list of all lines read, in the order they were read. The newline characters that terminate lines are not included in the returned strings. Empty lines produce empty strings.</p>

<p><b>Since</b> 5.1</p>

 <h3>Advanced input</h3>
<p><i>val input</i> : <b>t -&gt; bytes -&gt; int -&gt; int -&gt; int</b></p>

<p><b>input ic buf pos len</b> reads up to <b>len</b> characters from the given channel <b>ic</b> , storing them in byte sequence <b>buf</b> , starting at character number <b>pos</b> . It returns the actual number of characters read, between 0 and <b>len</b> (inclusive). A return value of 0 means that the end of file was reached.</p>
<p>Use <b>In_channel.really_input</b> to read exactly <b>len</b> characters.</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid range of <b>buf</b> .</p>

<p><i>val input_bigarray</i> : <b>t -&gt;</b> <b>('a, Bigarray.int8_unsigned_elt, Bigarray.c_layout)</b> <b>Bigarray.Array1.t -&gt; int -&gt; int -&gt; int</b></p>
<p>Same as <b>In_channel.input</b> , but read the data into a bigarray.</p>

<p><b>Since</b> 5.2</p>

<p><i>val really_input</i> : <b>t -&gt; bytes -&gt; int -&gt; int -&gt; unit option</b></p>

<p><b>really_input ic buf pos len</b> reads <b>len</b> characters from channel <b>ic</b> , storing them in byte sequence <b>buf</b> , starting at character number <b>pos</b> .</p>
<p>Returns <b>None</b> if the end of file is reached before <b>len</b> characters have been read.</p>
<p>If the same channel is read concurrently by multiple threads, the bytes read by <b>really_input</b> are not guaranteed to be contiguous.</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid range of <b>buf</b> .</p>

<p><i>val really_input_bigarray</i> : <b>t -&gt;</b> <b>('a, Bigarray.int8_unsigned_elt, Bigarray.c_layout)</b> <b>Bigarray.Array1.t -&gt; int -&gt; int -&gt; unit option</b></p>
<p>Same as <b>In_channel.really_input</b> , but read the data into a bigarray.</p>

<p><b>Since</b> 5.2</p>

<p><i>val fold_lines</i> : <b>('acc -&gt; string -&gt; 'acc) -&gt; 'acc -&gt; t -&gt; 'acc</b></p>

<p><b>fold_lines f init ic</b> reads lines from <b>ic</b> using <b>In_channel.input_line</b> until the end of file is reached, and successively passes each line to function <b>f</b> in the style of a fold. More precisely, if lines <b>l1, ..., lN</b> are read, <b>fold_lines f init ic</b> computes <b>f (... (f (f init l1) l2) ...) lN</b> . If <b>f</b> has no side effects, this is equivalent to <b>List.fold_left f init (In_channel.input_lines ic)</b> , but is more efficient since it does not construct the list of all lines read.</p>

<p><b>Since</b> 5.1</p>

 <h3>Seeking</h3>
<p><i>val seek</i> : <b>t -&gt; int64 -&gt; unit</b></p>

<p><b>seek chan pos</b> sets the current reading position to <b>pos</b> for channel <b>chan</b> . This works only for regular files. On files of other kinds, the behavior is unspecified.</p>

<p><i>val pos</i> : <b>t -&gt; int64</b></p>
<p>Return the current reading position for the given channel. For files opened in text mode under Windows, the returned position is approximate (owing to end-of-line conversion); in particular, saving the current position with <b>In_channel.pos</b> , then going back to this position using <b>In_channel.seek</b> will not work. For this programming idiom to work reliably and portably, the file must be opened in binary mode.</p>

 <h3>Attributes</h3>
<p><i>val length</i> : <b>t -&gt; int64</b></p>
<p>Return the size (number of characters) of the regular file on which the given channel is opened. If the channel is opened on a file that is not a regular file, the result is meaningless. The returned size does not take into account the end-of-line translations that can be performed when reading from a channel opened in text mode.</p>

<p><i>val set_binary_mode</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>set_binary_mode ic true</b> sets the channel <b>ic</b> to binary mode: no translations take place during input.</p>

<p><b>set_binary_mode ic false</b> sets the channel <b>ic</b> to text mode: depending on the operating system, some translations may take place during input. For instance, under Windows, end-of-lines will be translated from <b>\r\n</b> to <b>\n</b> .</p>
<p>This function has no effect under operating systems that do not distinguish between text mode and binary mode.</p>

<p><i>val is_binary_mode</i> : <b>t -&gt; bool</b></p>

<p><b>is_binary_mode ic</b> returns whether the channel <b>ic</b> is in binary mode (see <b>In_channel.set_binary_mode</b> ).</p>

<p><b>Since</b> 5.2</p>

<p><i>val isatty</i> : <b>t -&gt; bool</b></p>

<p><b>isatty ic</b> is <b>true</b> if <b>ic</b> refers to a terminal or console window, <b>false</b> otherwise.</p>

<p><b>Since</b> 5.1</p>

 <h3>Examples</h3>
<p>Reading the contents of a file:</p>
<pre>      let read_file file = In_channel.with_open_bin file In_channel.input_all
    
</pre>
<p>Reading a line from stdin:</p>
<pre>      let user_input () = In_channel.input_line In_channel.stdin
    
</pre>
