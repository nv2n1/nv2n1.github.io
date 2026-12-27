---
title: "brlapi__readKeyWithTimeout(3)"
name: "brlapi__readkeywithtimeout"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi__readkeywithtimeout/"
description: "brlapi_keys – Reading key presses"
---

<p>brlapi_keys – Reading key presses</p>
<p> <br/> - How to read key presses from the braille terminal.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct brlapi_expandedKeyCode_t struct brlapi_describedKeyCode_t struct brlapi_range_t</p><h3>Macros</h3><pre><code>#define brlapi_ignoreAllKeys()
#define brlapi_acceptAllKeys()
#define BRLAPI_UC_ROW 0x2800UL
#define brlapi__ignoreAllKeys(handle)
#define brlapi__acceptAllKeys(handle)</code></pre><h3>Enumerations</h3><p>enum brlapi_rangeType_t { brlapi_rangeType_all, brlapi_rangeType_type, brlapi_rangeType_command, brlapi_rangeType_key, brlapi_rangeType_code }</p><h3>Functions</h3><pre><code>int BRLAPI_STDCALL brlapi_expandKeyCode (brlapi_keyCode_t code, brlapi_expandedKeyCode_t *expansion)
int BRLAPI_STDCALL brlapi_describeKeyCode (brlapi_keyCode_t code, brlapi_describedKeyCode_t *description)
int BRLAPI_STDCALL brlapi_readKey (int wait, brlapi_keyCode_t *code)
int BRLAPI_STDCALL brlapi__readKey (brlapi_handle_t *handle, int wait, brlapi_keyCode_t *code)
int BRLAPI_STDCALL brlapi_readKeyWithTimeout (int timeout_ms, brlapi_keyCode_t *code)
int BRLAPI_STDCALL brlapi__readKeyWithTimeout (brlapi_handle_t *handle, int timeout_ms, brlapi_keyCode_t *code)
int BRLAPI_STDCALL brlapi_ignoreKeys (brlapi_rangeType_t type, const brlapi_keyCode_t keys[], unsigned int count)
int BRLAPI_STDCALL brlapi__ignoreKeys (brlapi_handle_t *handle, brlapi_rangeType_t type, const brlapi_keyCode_t keys[], unsigned int count)
int BRLAPI_STDCALL brlapi_acceptKeys (brlapi_rangeType_t type, const brlapi_keyCode_t keys[], unsigned int count)
int BRLAPI_STDCALL brlapi__acceptKeys (brlapi_handle_t *handle, brlapi_rangeType_t type, const brlapi_keyCode_t keys[], unsigned int count)
int BRLAPI_STDCALL brlapi__ignoreAllKeys (brlapi_handle_t *handle)
int BRLAPI_STDCALL brlapi__acceptAllKeys (brlapi_handle_t *handle)
int BRLAPI_STDCALL brlapi_ignoreKeyRanges (const brlapi_range_t ranges[], unsigned int count)
int BRLAPI_STDCALL brlapi__ignoreKeyRanges (brlapi_handle_t *handle, const brlapi_range_t ranges[], unsigned int count)
int BRLAPI_STDCALL brlapi_acceptKeyRanges (const brlapi_range_t ranges[], unsigned int count)
int BRLAPI_STDCALL brlapi__acceptKeyRanges (brlapi_handle_t *handle, const brlapi_range_t ranges[], unsigned int count)</code></pre><h2>Detailed Description</h2>
<p>Once <b>brlapi_enterTtyMode()</b> has been called, the application can call <b>brlapi_readKey()</b> to read key presses. Either key codes (see <b>Types and Defines for </b><i>BrlAPI</i><b> Key Codes</b><i>) or commands will be returned, depending on parameters given to </i><b>brlapi_enterTtyMode()</b><i>.</i></p>

<p>Key presses are buffered, so that calling <b>brlapi_readKey()</b> in non-blocking mode from time to time should suffice.</p> <h2>Macro Definition Documentation</h2> <h3>#define brlapi__acceptAllKeys( handle)</h3>
<p><b>Value:</b></p>
<pre>brlapi__acceptKeys(handle, brlapi_rangeType_all, NULL, 0)</pre>

 <h3>#define brlapi__ignoreAllKeys( handle)</h3>
<p><b>Value:</b></p>
<pre>brlapi__ignoreKeys(handle, brlapi_rangeType_all, NULL, 0)</pre>

 <h3>int <b>BRLAPI_STDCALL</b> brlapi_acceptAllKeys( void)</h3>
<p><b>Value:</b></p>
<pre>brlapi_acceptKeys(brlapi_rangeType_all, NULL, 0)</pre>

<p>Accept all key presses from the braille keyboard</p>

<p>This function asks the server to give all keys to the application, and not give them to <i>brltty</i>.</p>

<p>Warning: after calling this function, make sure to call <b>brlapi_ignoreKeys()</b> for ignoring important keys like BRL_CMD_SWITCHVT_PREV/NEXT and such.</p>

<p>The sets of such keys are reset on brlapi_enterTtyMode call.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_ignoreAllKeys( void)</h3>
<p><b>Value:</b></p>
<pre>brlapi_ignoreKeys(brlapi_rangeType_all, NULL, 0)</pre>

<p>Ignore all key presses from the braille keyboard</p>

<p>This function asks the server to give all keys to <i>brltty</i>, rather than returning them to the application via <b>brlapi_readKey()</b>.</p>

<p>The sets of such keys are reset on brlapi_enterTtyMode call.</p> <h3>#define BRLAPI_UC_ROW 0x2800UL</h3>
<p>Unicode braille row</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>brlapi_rangeType_t</b></h3>
<p>types of key ranges</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>brlapi_rangeType_all </i></b></dt> 
<dd>all keys, code must be 0</dd> 
<dt><b><i>brlapi_rangeType_type </i></b></dt> 
<dd>all keys of a given type</dd> 
<dt><b><i>brlapi_rangeType_command </i></b></dt> 
<dd>all keys of a given command block, i.e. matching the key type and command parts</dd> 
<dt><b><i>brlapi_rangeType_key </i></b></dt> 
<dd>a given key with any flags</dd> 
<dt><b><i>brlapi_rangeType_code </i></b></dt> 
<dd>a given key code</dd>
</dl> <h2>Function Documentation</h2> <h3>int <b>BRLAPI_STDCALL</b> brlapi__acceptAllKeys (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__acceptKeyRanges (<b>brlapi_handle_t</b> * handle, const <b>brlapi_range_t</b> ranges[], unsigned int count)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__acceptKeys (<b>brlapi_handle_t</b> * handle, <b>brlapi_rangeType_t</b> type, const <b>brlapi_keyCode_t</b> keys[], unsigned int count)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__ignoreAllKeys (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__ignoreKeyRanges (<b>brlapi_handle_t</b> * handle, const <b>brlapi_range_t</b> ranges[], unsigned int count)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__ignoreKeys (<b>brlapi_handle_t</b> * handle, <b>brlapi_rangeType_t</b> type, const <b>brlapi_keyCode_t</b> keys[], unsigned int count)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__readKey (<b>brlapi_handle_t</b> * handle, int wait, <b>brlapi_keyCode_t</b> * code)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__readKeyWithTimeout (<b>brlapi_handle_t</b> * handle, int timeout_ms, <b>brlapi_keyCode_t</b> * code)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_acceptKeyRanges (const <b>brlapi_range_t</b> ranges[], unsigned int count)</h3>
<p>Accept some key presses from the braille keyboard</p>

<p>This function asks the server to return the provided key ranges (inclusive) to the application, and not give them to <i>brltty</i>.</p>

<p>The sets of such keys are reset on brlapi_enterTtyMode call.</p>

<p><b>Parameters</b></p>
<p><i>ranges</i> key ranges, which are inclusive, see <b>Types and Defines for </b><i>BrlAPI</i><b> Key Codes</b><i> about key ranges</i>
<br/>
<i>count</i> number of ranges</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_acceptKeys (<b>brlapi_rangeType_t</b> type, const <b>brlapi_keyCode_t</b> keys[], unsigned int count)</h3>
<p>Accept some key presses from the braille keyboard</p>

<p>This function asks the server to give the provided keys to the application, and not give them to <i>brltty</i>.</p>

<p>The sets of such keys are reset on brlapi_enterTtyMode call.</p>

<p><b>Parameters</b></p>
<p><i>type</i> type of keys to be ignored
<br/>
<i>keys</i> array of keys to be ignored
<br/>
<i>count</i> number of keys</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_describeKeyCode (<b>brlapi_keyCode_t</b> code, <b>brlapi_describedKeyCode_t</b> * description)</h3>
<p>Describe the components of a key code.</p>

<p><b>Parameters</b></p>
<p><i>code</i> the keycode to be described
<br/>
<i>description</i> pointer to the structure that receives the description</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_expandKeyCode (<b>brlapi_keyCode_t</b> code, <b>brlapi_expandedKeyCode_t</b> * expansion)</h3>
<p>Expand the components of a key code</p>

<p><b>Parameters</b></p>
<p><i>code</i> the key code to be expanded
<br/>
<i>expansion</i> pointer to the structure that receives the components</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_ignoreKeyRanges (const <b>brlapi_range_t</b> ranges[], unsigned int count)</h3>
<p>Ignore some key presses from the braille keyboard</p>

<p>This function asks the server to give the provided key ranges to <i>brltty</i>, rather than returning them to the application via <b>brlapi_readKey()</b>.</p>

<p>The sets of such keys are reset on brlapi_enterTtyMode call.</p>

<p><b>Parameters</b></p>
<p><i>ranges</i> key ranges, which are inclusive, see <b>Types and Defines for </b><i>BrlAPI</i><b> Key Codes</b><i> about key ranges</i>
<br/>
<i>count</i> number of ranges</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_ignoreKeys (<b>brlapi_rangeType_t</b> type, const <b>brlapi_keyCode_t</b> keys[], unsigned int count)</h3>
<p>Ignore some key presses from the braille keyboard</p>

<p>This function asks the server to give the provided keys to <i>brltty</i>, rather than returning them to the application via <b>brlapi_readKey()</b>.</p>

<p>The sets of such keys are reset on brlapi_enterTtyMode call.</p>

<p><b>Parameters</b></p>
<p><i>type</i> type of keys to be ignored
<br/>
<i>keys</i> array of keys to be ignored
<br/>
<i>count</i> number of keys</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_readKey (int wait, <b>brlapi_keyCode_t</b> * code)</h3>
<p>Read a key from the braille keyboard</p>

<p>This function returns one key press's code.</p>

<p>If NULL or &quot;&quot; was given to <b>brlapi_enterTtyMode()</b>, a <i>brltty</i> command is returned, as described in the documentation for <b>brlapi_keyCode_t</b> . It is hence pretty driver-independent, and should be used by default when no other option is possible.</p>

<p>By default, all commands but those which restart drivers and switch virtual terminals are returned to the application and not to brltty. If the application doesn't want to see some command events, it should call <b>brlapi_ignoreKeys()</b></p>

<p>If a driver name was given to <b>brlapi_enterTtyMode()</b>, a driver-specific keycode is returned, as specified by the braille driver, usually in &lt;brltty/brldefs-xy&gt; where xy is the driver's code. It generally corresponds to the very code that the terminal tells to the driver. This should only be used by applications which are dedicated to a particular braille terminal. Hence, checking the terminal type thanks to a call to <b>brlapi_getDriverName()</b> before getting tty control is a pretty good idea.</p>

<p>By default, all the keypresses will be passed to the client, none will go through brltty, so the application will have to handle console switching itself for instance.</p>

<p><b>Parameters</b></p>
<p><i>wait</i> tells whether the call should block until a key is pressed (1) or should only probe key presses (0);
<br/>
<i>code</i> holds the key code if a key press is indeed read.</p>
<p><b>Returns</b></p>
<p>-1 on error or signal interrupt and *code is then undefined, 0 if block was 0 and no key was pressed so far, or 1 and *code holds the key code.</p>
<p>Programming hints:</p>

<p>If your application is only driven by braille command keypresses, you can just call brlapi_readKey(1, &amp;code) so that it keeps blocking, waiting for keypresses.</p>

<p>Else, you'll probably want to use the file descriptor returned by <b>brlapi_openConnection()</b> or <b>brlapi_getFileDescriptor()</b> in your &quot;big polling loop&quot;. For instance:</p>

<ul> <li>in a select() loop, just add it to the readfds and exceptfds file descriptor sets;</li> <li>in a gtk or atspi application, use g_io_add_watch(fileDescriptor, G_IO_IN|G_IO_ERR|G_IO_HUP, f, data) for adding a callback called f;</li> <li>in an Xt/Xaw/motif-based application, use XtAppAddInput(app_context, fileDescriptor, XtInputReadMask|XtInputExceptMask, f, data)</li> <li>etc.</li>
</ul>
<p>and then, when you detect inbound traffic on the file descriptor, do something like this:</p>

<p>while (brlapi_readKey(0, &amp;code) { // process keycode code // ... }</p>

<p>The while loop is needed for processing <i>all</i> pending key presses, else some of them may be left in libbrlapi's internal key buffer and you wouldn't get them immediately.</p>

<p><b>Note</b></p>
<p>If the read is interrupted by a signal or by a parameter change notification, <b>brlapi_readKey()</b> will return -1, brlapi_errno will be BRLAPI_ERROR_LIBCERR and errno will be EINTR.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_readKeyWithTimeout (int timeout_ms, <b>brlapi_keyCode_t</b> * code)</h3>
<p>Read a key from the braille keyboard, unless a timeout expires</p>

<p>This function works like brlapi_readKey, except that parameter <i>wait</i> is replaced by a <i>timeout_ms</i> parameter</p>

<p><b>Parameters</b></p>
<p><i>timeout_ms</i> specifies how long the function should wait for a keypress.
<br/>
<i>code</i> holds the key code if a key press is indeed read.</p>
<p><b>Returns</b></p>
<p>-1 on error, signal interrupt or parameter change notification and *code is then undefined, 0 if the timeout expired and no key was pressed, or 1 and *code holds the key code.</p>
<p>If the timeout expires without any key being pressed, 0 is returned.</p>

<p>If timeout_ms is set to 0, this function looks for key events that have been already received, but does not wait at all if no event was received.</p>

<p>If timeout_ms is set to a negative value, this function behaves like brlapi_readKey, i.e. it uses an infinite timeout.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
