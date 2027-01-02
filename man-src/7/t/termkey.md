---
title: "termkey(7)"
name: "termkey"
section: "7"
letter: "t"
url: "/docs/linux/man/7-termkey/"
description: "termkey – terminal keypress reading library"
---

<p>termkey – terminal keypress reading library</p> <h2>DESCRIPTION</h2>
<p><b>termkey</b> is a library that allows programs to read and interpret keypress and other events from a terminal. It understands encoding schemes used by terminals to encode keypresses, and <small>UTF-8 ,</small> allowing it to return events representing key events.</p>
<p><b>termkey</b> operates in a pseudo object-oriented fashion. It provides one function, <b>termkey_new</b>(3), that returns a pointer to a newly-allocated structure. All other functions take this pointer as their first argument. A typical use of this library would consist of a call to <b>termkey_new</b>() to construct a new instance to represent the <i>stdin</i> stream, then use the <b>termkey_waitkey</b>(3) function to wait for and interpret key press events. The <b>termkey_destroy</b>(3) function can be used to deallocate resources used by the instance if the program has finished using it.</p> <h3>Reading Events</h3>
<p>Each instance of a <b>termkey</b> structure may be used in one of three ways by the program. It may be used synchronously, blocking to wait for keypresses from a filehandle. It may be used asynchronously, returning keypresses if they are available, while co-operating with a non-blocking program. Or it may be used abstractly, interpreting key press bytes fed to it directly by the containing program.</p>
<p>To obtain the next key event synchronously, a program may call <b>termkey_waitkey</b>(3). This will either return an event from its internal buffer, or block until a key is available, returning it when it is ready. It behaves similarly to <b><a href="/docs/linux/man/3-getc/">getc</a></b>(3), <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3), or similar, except that it understands and returns entire key press events, rather than single bytes.</p>
<p>To work with an asynchronous program, two other functions are used. <b>termkey_advisereadable</b>(3) informs a <b>termkey</b> instance that more bytes of input may be available from its file handle, so it should call <b><a href="/docs/linux/man/2-read/">read</a></b>(2) to obtain them. The program can then call <b>termkey_getkey</b>(3) to extract key press events out of the internal buffer, in a way similar to <b>termkey_waitkey</b>().</p>
<p>Finally, bytes of input can be fed into the <b>termkey</b> instance directly, by calling <b>termkey_push_bytes</b>(3). This may be useful if the bytes have already been read from the terminal by the application, or even in situations that don't directly involve a terminal filehandle. Because of these situations, it is possible to construct a <b>termkey</b> instance not associated with a file handle, by passing -1 as the file descriptor.</p>
<p>A <b>termkey</b> instance contains a buffer of pending bytes that have been read but not yet consumed by <b>termkey_getkey</b>(3). <b>termkey_get_buffer_remaining</b>(3) returns the number of bytes of buffer space currently free in the instance. <b>termkey_set_buffer_size</b>(3) and <b>termkey_get_buffer_size</b>(3) can be used to control and return the total size of this buffer.</p> <h3>Key Events</h3>
<p>Key events are stored in structures. Each structure holds details of one key event. This structure is defined as follows.</p>

<pre>typedef struct {
    TermKeyType type;
    union {
        long       codepoint; /* TERMKEY_TYPE_UNICODE  */
        int        number;    /* TERMKEY_TYPE_FUNCTION */
        TermKeySym sym;       /* TERMKEY_TYPE_KEYSYM   */
    } code;
    int modifiers;
    char utf8[7];
} TermKeyKey;</pre><p>The <i>type</i> field indicates the type of event, and determines which of the members of the <i>code</i> union is valid. It will be one of the following constants:</p>
<dl> 
<dt><b>TERMKEY_TYPE_UNICODE</b></dt> 
<dd>a Unicode codepoint. This value indicates that <i>code.codepoint</i> is valid, and will contain the codepoint number of the keypress. In Unicode mode (if the <b>TERMKEY_FLAG_UTF8</b> bit is set) this will be its Unicode character number. In raw byte mode, this will contain a single 8-bit byte.</dd> 
<dt><b>TERMKEY_TYPE_FUNCTION</b></dt> 
<dd>a numbered function key. This value indicates that <i>code.number</i> is valid, and contains the number of the numbered function key.</dd> 
<dt><b>TERMKEY_TYPE_KEYSYM</b></dt> 
<dd>a symbolic key. This value indicates that <i>code.sym</i> is valid, and contains the symbolic key value.</dd> 
<dt><b>TERMKEY_TYPE_MOUSE</b></dt> 
<dd>a mouse button press, release, or movement. The <i>code</i> structure should be considered opaque; <b>termkey_interpret_mouse</b>(3) may be used to interpret it.</dd> 
<dt><b>TERMKEY_TYPE_POSITION</b></dt> 
<dd>a cursor position report. The <i>code</i> structure should be considered opaque; <b>termkey_interpret_position</b>(3) may be used to interpret it.</dd> 
<dt><b>TERMKEY_TYPE_MODEREPORT</b></dt> 
<dd>an ANSI or DEC mode value report. The <i>code</i> structure should be considered opaque; <b>termkey_interpret_modereport</b>(3) may be used to interpret it.</dd> 
<dt><b>TERMKEY_TYPE_DCS</b></dt> 
<dd>a DCS sequence including its terminator. The <i>code</i> structure should be considered opaque; <b>termkey_interpret_string</b>(3) may be used to interpret it.</dd> 
<dt><b>TERMKEY_TYPE_OSC</b></dt> 
<dd>a OSC sequence including its terminator. The <i>code</i> structure should be considered opaque; <b>termkey_interpret_string</b>(3) may be used to interpret it.</dd> 
<dt><b>TERMKEY_TYPE_UNKNOWN_CSI</b></dt> 
<dd>an unrecognised CSI sequence. The <i>code</i> structure should be considered opaque; <b>termkey_interpret_csi</b>(3) may be used to interpret it.</dd>
</dl>
<p>The <i>modifiers</i> bitmask is composed of a bitwise-or of the constants <b>TERMKEY_KEYMOD_SHIFT</b>, <b>TERMKEY_KEYMOD_CTRL</b> and <b>TERMKEY_KEYMOD_ALT</b>.</p>
<p>The <i>utf8</i> field is only set on events whose <i>type</i> is <b>TERMKEY_TYPE_UNICODE</b>. It should not be read for other events.</p>
<p>Key events that represent special keys (<i>type</i> is <b>TERMKEY_TYPE_KEYSYM</b>) have with them as symbolic value that identifies the special key, in <i>code.sym</i>. <b>termkey_get_keyname</b>(3) may be used to turn this symbolic value into a string, and <b>termkey_lookup_keyname</b>(3) may be used to turn string names into symbolic values.</p>
<p>A pair of functions are also provided to convert between key events and strings. <b>termkey_strfkey</b>(3) converts a key event into a string, and <b>termkey_strpkey</b>(3) parses a string turning it into a key event.</p>
<p>Key events may be compared for equality or ordering by using <b>termkey_keycmp</b>(3).</p> <h3>Control Flags</h3>
<p>Details of the behaviour of a <b>termkey</b> instance are controlled by two bitmasks of flags. <b>termkey_set_flags</b>(3) and <b>termkey_get_flags</b>(3) set or return the flags used to control the general behaviour, and <b>termkey_set_canonflags</b>(3) and <b>termkey_get_canonflags</b>(3) set or return the flags that control the key value canonicalisation behaviour performed by <b>termkey_canonicalise</b>(3).</p>
<p>The following control flags are recognised.</p>
<dl> 
<dt><b>TERMKEY_FLAG_NOINTERPRET</b></dt> 
<dd>Do not attempt to interpret <i>C0</i> codes into keysyms. Instead report them as plain <i>Ctrl-letter</i> events.</dd> 
<dt><b>TERMKEY_FLAG_CONVERTKP</b></dt> 
<dd>Convert xterm's alternative keypad symbols into the plain <small>ASCII</small> codes they would represent.</dd> 
<dt><b>TERMKEY_FLAG_RAW</b></dt> 
<dd>Ignore locale settings; do not attempt to recombine <small>UTF-8</small> sequences. Instead report only raw values.</dd> 
<dt><b>TERMKEY_FLAG_UTF8</b></dt> 
<dd>Ignore locale settings; force <small>UTF-8</small> recombining on. This flag overrides <b>TERMKEY_FLAG_RAW</b>.</dd> 
<dt><b>TERMKEY_FLAG_NOTERMIOS</b></dt> 
<dd>Even if the terminal file descriptor <i>fd</i> represents a <small>TTY</small> device, do not call the <b><a href="/docs/linux/man/3-tcsetattr/">tcsetattr</a></b>(3) <b>termios</b> function on it to set it to canonical input mode.</dd> 
<dt><b>TERMKEY_FLAG_SPACESYMBOL</b></dt> 
<dd>Report space as being a symbolic key rather than a Unicode codepoint. Setting or clearing this flag in fact sets or clears the <b>TERMKEY_CANON_SPACESYMBOL</b> canonicalisation flag.</dd> 
<dt><b>TERMKEY_FLAG_CTRLC</b></dt> 
<dd>Disable the <b>SIGINT</b> behaviour of <i>Ctrl-C</i>. If this flag is provided, then <i>Ctrl-C</i> will be available as a normal keypress, rather than sending the process group a <b>SIGINT</b>. This flag only takes effect without <b>TERMKEY_FLAG_NOTERMIOS</b>; with it, none of the signal keys are disabled anyway.</dd> 
<dt><b>TERMKEY_FLAG_EINTR</b></dt> 
<dd>Without this flag, IO operations are retried when interrupted by a signal (<b>EINTR</b>). With this flag the <b>TERMKEY_RES_ERROR</b> result is returned instead.</dd> 
<dt><b>TERMKEY_FLAG_NOSTART</b></dt> 
<dd>This flag is only meaningful to the constructor functions <b>termkey_new</b>(3) and <b>termkey_new_abstract</b>(3). If set, the constructor will not call <b>termkey_start</b>(3) as part of the construction process. The user must call that at some future time before the instance will be usable.</dd>
</dl>
<p>The following canonicalisation flags are recognised.</p>
<dl> 
<dt><b>TERMKEY_CANON_SPACESYMBOL</b></dt> 
<dd>If this flag is set then a Unicode space character is represented using the <b>TERMKEY_SYM_SPACE</b> symbol. If this flag is not set, it is represented by the U+0020 Unicode codepoint.</dd> 
<dt><b>TERMKEY_CANON_DELBS</b></dt> 
<dd>If this flag is set then an <small>ASCII</small> <small>DEL</small> character is represented by the <b>TERMKEY_SYM_BACKSPACE</b> symbol. If not, it is represented by <b>TERMKEY_SYM_DEL</b>. An <small>ASCII</small> <small>BS</small> character is always represented by <b>TERMKEY_SYM_BACKSPACE</b>, regardless of this flag.</dd>
</dl> <h3>Multi-byte Events</h3>
<p>Special keys, mouse events, and <small>UTF-8</small> encoded Unicode text, are all represented by more than one byte. If the start of a multi-byte sequence is seen by <b>termkey_waitkey</b>() it will wait a short time to see if the remainder of the sequence arrives. If the sequence remains unfinished after this timeout, it will be returned in its incomplete state. Partial escape sequences are returned as an Escape key (<b>TERMKEY_SYM_ESCAPE</b>) followed by the text contained in the sequence. Partial <small>UTF-8</small> sequences are returned as the Unicode replacement character, U+FFFD.</p>
<p>The amount of time that the <b>termkey</b> instance will wait is set by <b>termkey_set_waittime</b>(3), and is returned by <b>termkey_get_waittime</b>(3). Initially it will be set to 50 miliseconds.</p> <h3>Mouse Events</h3>
<p>The <b>TERMKEY_TYPE_MOUSE</b> event type indicates a mouse event. The <i>code</i> field of the event structure should be considered opaque, though <i>modifiers</i> will be valid. In order to obtain the details of the mouse event, call <b>termkey_interpret_mouse</b>(3) passing the event structure and pointers to integers to store the result in.</p>
<p><b>termkey</b> recognises three mouse protocols: the original <small>X10</small> protocol (CSI M followed by three bytes), <small>SGR</small> encoding (CSI &lt; ... M, as requested by CSI ? 1006 h), and rxvt encoding (CSI ... M, as requested by CSI ? 1015 h). Which encoding is in use is inferred automatically by <b>termkey</b>, and does not need to be specified explicitly.</p> <h3>Position Events</h3>
<p>The <b>TERMKEY_TYPE_POSITION</b> event type indicates a cursor position report. This is typically sent by a terminal in response to the Report Cursor Position command (CSI ? 6 n). The event bytes are opaque, but can be obtained by calling <b>termkey_interpret_position</b>(3) passing the event structure and pointers to integers to store the result in. Note that only a DEC CPR sequence (CSI ? R) is recognised, and not the non-DEC prefixed CSI R because the latter could be interpreted as the F3 function key instead.</p> <h3>Mode Reports</h3>
<p>The <b>TERMKEY_TYPE_MODEREPORT</b> event type indicates an ANSI or DEC mode report. This is typically sent by a terminal in response to the Request Mode command (CSI $p or CSI ? $p). The event bytes are opaque, but can be obtained by calling <b>termkey_interpret_modereport</b>(3) passing the event structure and pointers to integers to store the result in.</p> <h3>Control Strings</h3>
<p>The <b>TERMKEY_TYPE_DCS</b> and <b>TERMKEY_TYPE_OSC</b> event types indicate a DCS or OSC control string. These are typically sent by the terminal in response of similar kinds of strings being sent as queries by the application. The event bytes are opaque, but the body of the string itself can be obtained by calling <b>termkey_interpret_string</b>(3) immediately after this event is received. The underlying <b>termkey</b> instance itself can only store one pending string, so the application should be sure to call this function in a timely manner soon after the event is received; at the very least, before calling any other functions that will insert bytes into or remove key events from the instance.</p> <h3>Unrecognised CSIs</h3>
<p>The <b>TERMKEY_TYPE_UNKNOWN_CSI</b> event type indicates a CSI sequence that the <b>termkey</b> does not recognise. It will have been extracted from the stream, but is available to the application to inspect by calling <b>termkey_interpret_csi</b>(3). It is important that if the application wishes to inspect this sequence it is done immediately, before any other IO operations on the <b>termkey</b> instance (specifically, before calling <b>termkey_waitkey</b>() or <b>termkey_getkey</b>() again), otherwise the buffer space consumed by the sequence will be overwritten. Other types of key event do not suffer this limitation as the <b>TermKeyKey</b> structure is sufficient to contain all the information required.</p> <h2>SEE ALSO</h2>
<p><b>termkey_new</b>(3), <b>termkey_waitkey</b>(3), <b>termkey_getkey</b>(3)</p>
