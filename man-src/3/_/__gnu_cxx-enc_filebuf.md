---
title: "__gnu_cxx::enc_filebuf(3)"
name: "__gnu_cxx-enc_filebuf"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-enc_filebuf/"
description: "__gnu_cxx::enc_filebuf< _CharT > – class enc_filebuf."
---

<p>__gnu_cxx::enc_filebuf&lt; _CharT &gt; – class enc_filebuf.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;enc_filebuf.h&gt;</code></pre><p>Inherits std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;.</p><h3>Public Types</h3><pre><code>typedef codecvt&lt; char_type, char, __state_type &gt; __codecvt_type
typedef __basic_file&lt; char &gt; __file_type
typedef basic_filebuf&lt; char_type, traits_type &gt; __filebuf_type
typedef traits_type::state_type __state_type
typedef basic_streambuf&lt; char_type, traits_type &gt; __streambuf_type
typedef _CharT char_type
typedef traits_type::int_type int_type
typedef traits_type::off_type off_type
typedef traits_type::pos_type pos_type
typedef traits_type::state_type state_type
typedef encoding_char_traits&lt; _CharT &gt; traits_type</code></pre><h3>Public Member Functions</h3><pre><code>enc_filebuf (state_type &amp;__state)
__filebuf_type * close ()
Closes the currently associated file. locale getloc () const
Locale access. streamsize in_avail ()
Looking ahead into the stream. bool is_open () const throw ()
Returns true if the external file is open. __filebuf_type * open (const char *__s, ios_base::openmode __mode)
Opens an external file. locale pubimbue (const locale &amp;__loc)
Entry point for imbue(). int_type sbumpc ()
Getting the next character. int_type sgetc ()
Getting the next character. streamsize sgetn (char_type *__s, streamsize __n)
Entry point for xsgetn. int_type snextc ()
Getting the next character. int_type sputbackc (char_type __c)
Pushing characters back into the input stream. int_type sputc (char_type __c)
Entry point for all single-character output functions. streamsize sputn (const char_type *__s, streamsize __n)
Entry point for all single-character output functions. int_type sungetc ()
Moving backwards in the input stream. void swap (basic_filebuf &amp;)</code></pre><p>basic_streambuf * pubsetbuf (char_type *__s, streamsize __n) Entry points for derived buffer functions. pos_type pubseekoff (off_type __off, ios_base::seekdir __way, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream position. pos_type pubseekpos (pos_type __sp, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream position. int pubsync () Calls virtual sync function.</p><h3>Protected Member Functions</h3><p>void __safe_gbump (streamsize __n) void __safe_pbump (streamsize __n) void _M_allocate_internal_buffer () bool _M_convert_to_external (char_type *, streamsize) void _M_create_pback () void _M_destroy_internal_buffer () throw () void _M_destroy_pback () throw () int _M_get_ext_pos (__state_type &amp;__state) pos_type _M_seek (off_type __off, ios_base::seekdir __way, __state_type __state) void _M_set_buffer (streamsize __off) bool _M_terminate_output () void gbump (int __n) Moving the read position. virtual void imbue (const locale &amp;__loc) Changes translations. virtual int_type overflow (int_type __c=encoding_char_traits&lt; _CharT &gt;::eof()) Consumes data from the buffer; writes to the controlled sequence. virtual int_type pbackfail (int_type __c=encoding_char_traits&lt; _CharT &gt;::eof()) Tries to back up the input sequence. void pbump (int __n) Moving the write position. virtual pos_type seekoff (off_type __off, ios_base::seekdir __way, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream positions. virtual pos_type seekpos (pos_type __pos, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream positions. virtual __streambuf_type * setbuf (char_type *__s, streamsize __n) Manipulates the buffer. void setg (char_type *__gbeg, char_type *__gnext, char_type *__gend) Setting the three read area pointers. void setp (char_type *__pbeg, char_type *__pend) Setting the three write area pointers. virtual streamsize showmanyc () Investigating the data available. void swap (basic_streambuf &amp;__sb) virtual int sync () Synchronizes the buffer arrays with the controlled sequences. virtual int_type uflow () Fetches more data from the controlled sequence. virtual int_type underflow () Fetches more data from the controlled sequence. virtual streamsize xsgetn (char_type *__s, streamsize __n) Multiple character extraction. virtual streamsize xsputn (const char_type *__s, streamsize __n) Multiple character insertion.</p><p>char_type * eback () const Access to the get area. char_type * gptr () const Access to the get area. char_type * egptr () const Access to the get area.</p><p>char_type * pbase () const Access to the put area. char_type * pptr () const Access to the put area. char_type * epptr () const Access to the put area.</p><h3>Protected Attributes</h3><p>char_type * _M_buf Pointer to the beginning of internal buffer. bool _M_buf_allocated locale _M_buf_locale Current locale setting. size_t _M_buf_size const __codecvt_type * _M_codecvt char * _M_ext_buf streamsize _M_ext_buf_size char * _M_ext_end const char * _M_ext_next __file_type _M_file char_type * _M_in_beg Start of get area. char_type * _M_in_cur Current read area. char_type * _M_in_end End of get area. __c_lock _M_lock ios_base::openmode _M_mode Place to stash in || out || in | out settings for current filebuf. char_type * _M_out_beg Start of put area. char_type * _M_out_cur Current put area. char_type * _M_out_end End of put area. bool _M_reading __state_type _M_state_beg __state_type _M_state_cur __state_type _M_state_last bool _M_writing</p><p>char_type _M_pback char_type * _M_pback_cur_save char_type * _M_pback_end_save bool _M_pback_init</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>class __gnu_cxx::enc_filebuf&lt; _CharT &gt;&quot;class enc_filebuf.</p> <h2>Member Function Documentation</h2> <h3>void <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_create_pback () [inline], [protected], [inherited]</h3>
<p>Initializes pback buffers, and moves normal buffers to safety. Assumptions: _M_in_cur has already been moved back</p> <h3>void <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_destroy_pback () [inline], [protected], [inherited]</h3>
<p>Deactivates pback buffer contents, and restores normal buffer. Assumptions: The pback buffer has only moved forward.</p> <h3>void <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_set_buffer (<b>streamsize</b> __off) [inline], [protected], [inherited]</h3>
<p>This function sets the pointers of the internal buffer, both get and put areas. Typically:</p>

<p>__off == egptr() - eback() upon underflow/uflow (<b>read</b> mode); __off == 0 upon overflow (<b>write</b> mode); __off == -1 upon open, setbuf, seekoff/pos (<b>uncommitted</b> mode).</p>

<p>NB: epptr() - pbase() == _M_buf_size - 1, since _M_buf_size reflects the actual allocated memory and the last cell is reserved for the overflow char of a full put area.</p> <h3><b>basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::__filebuf_type * <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::close () [inherited]</h3>
<p>Closes the currently associated file.</p>
<p><b>Returns</b></p>
<p>this on success, NULL on failure</p>
<p>If no file is currently open, this function immediately fails.</p>

<p>If a <i>put buffer area</i> exists, overflow(eof) is called to flush all the characters. The file is then closed.</p>

<p>If any operations fail, this function also fails.</p> <h3>char_type * <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::eback</b> () const [inline], [protected], [inherited]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul> <h3>char_type * <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::egptr</b> () const [inline], [protected], [inherited]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul> <h3>char_type * <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::epptr</b> () const [inline], [protected], [inherited]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul> <h3>void <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::gbump</b> (int __n) [inline], [protected], [inherited]</h3>
<p>Moving the read position.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The delta by which to move.</p>
<p>This just advances the read position without returning any data.</p> <h3>locale <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::getloc</b> () const [inline], [inherited]</h3>
<p>Locale access.</p>
<p><b>Returns</b></p>
<p>The current locale in effect.</p>
<p>If pubimbue(loc) has been called, then the most recent loc is returned. Otherwise the global locale in effect at the time of construction is returned.</p> <h3>char_type * <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::gptr</b> () const [inline], [protected], [inherited]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul> <h3>void <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::imbue (const <b>locale</b> &amp; __loc) [protected], [virtual], [inherited]</h3>
<p>Changes translations.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> A new locale.</p>
<p>Translations done during I/O which depend on the current locale are changed by this call. The standard adds, <i>Between invocations of this function a class derived from streambuf can safely cache results of calls to locale functions and to members of facets so obtained.</i></p>

<p><b>Note</b></p>
<p>Base class version does nothing.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p> <h3>streamsize <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::in_avail</b> () [inline], [inherited]</h3>
<p>Looking ahead into the stream.</p>
<p><b>Returns</b></p>
<p>The number of characters available.</p>
<p>If a read position is available, returns the number of characters available for reading before the buffer must be refilled. Otherwise returns the derived showmanyc().</p> <h3>bool <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::is_open () const [inline], [inherited]</h3>
<p>Returns true if the external file is open.</p> <h3><b>basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::__filebuf_type * <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::open (const char * __s, <b>ios_base::openmode</b> __mode) [inherited]</h3>
<p>Opens an external file.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The name of the file.
<br/>
<i>__mode</i> The open mode flags.</p>
<p><b>Returns</b></p>
<p>this on success, NULL on failure</p>
<p>If a file is already open, this function immediately fails. Otherwise it tries to open the file named <i>__s</i> using the flags given in <i>__mode</i>.</p>

<p>Table 92, adapted here, gives the relation between openmode combinations and the equivalent fopen() flags. (NB: lines app, in|out|app, in|app, binary|app, binary|in|out|app, and binary|in|app per DR 596)</p>

<pre>+---------------------------------------------------------+
| ios_base Flag combination            stdio equivalent   |
|binary  in  out  trunc  app                              |
+---------------------------------------------------------+
|             +                        w                  |
|             +           +            a                  |
|                         +            a                  |
|             +     +                  w                  |
|         +                            r                  |
|         +   +                        r+                 |
|         +   +     +                  w+                 |
|         +   +           +            a+                 |
|         +               +            a+                 |
+---------------------------------------------------------+
|   +         +                        wb                 |
|   +         +           +            ab                 |
|   +                     +            ab                 |
|   +         +     +                  wb                 |
|   +     +                            rb                 |
|   +     +   +                        r+b                |
|   +     +   +     +                  w+b                |
|   +     +   +           +            a+b                |
|   +     +               +            a+b                |
+---------------------------------------------------------+</pre> <h3><b>basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::int_type <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::overflow (int_type __c = _Traits::eof()) [protected], [virtual], [inherited]</h3>
<p>Consumes data from the buffer; writes to the controlled sequence.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> An additional character to consume.</p>
<p><b>Returns</b></p>
<p>eof() to indicate failure, something else (usually <i>__c</i>, or not_eof())</p>
<p>Informally, this function is called when the output buffer is full (or does not exist, as buffering need not actually be done). If a buffer exists, it is <i>consumed</i>, with <i>some effect</i> on the controlled sequence. (Typically, the buffer is written out to the sequence verbatim.) In either case, the character <i>c</i> is also written out, if <i>__c</i> is not eof().</p>

<p>For a formal definition of this function, see a good text such as Langer &amp; Kreft, or [27.5.2.4.5]/3-7.</p>

<p>A functioning output streambuf can be created by overriding only this function (no buffer area will be used).</p>

<p><b>Note</b></p>
<p>Base class version does nothing, returns eof().</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p>
<p>References <b>_M_ext_buf</b>, and <b>_M_ext_buf_size</b>.</p> <h3><b>basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::int_type <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::pbackfail (int_type __c = _Traits::eof()) [protected], [virtual], [inherited]</h3>
<p>Tries to back up the input sequence.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to be inserted back into the sequence.</p>
<p><b>Returns</b></p>
<p>eof() on failure, <i>some other value</i> on success</p>
<p><b>Postcondition</b></p>
<p>The constraints of gptr(), eback(), and pptr() are the same as for underflow().</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns eof().</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p>
<p>References <b>_M_ext_buf</b>, <b>_M_ext_buf_size</b>, and <b>_M_ext_next</b>.</p> <h3>char_type * <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::pbase</b> () const [inline], [protected], [inherited]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul> <h3>void <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::pbump</b> (int __n) [inline], [protected], [inherited]</h3>
<p>Moving the write position.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The delta by which to move.</p>
<p>This just advances the write position without returning any data.</p> <h3>char_type * <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::pptr</b> () const [inline], [protected], [inherited]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul> <h3>locale <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::pubimbue</b> (const <b>locale</b> &amp; __loc) [inline], [inherited]</h3>
<p>Entry point for imbue().</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The new locale.</p>
<p><b>Returns</b></p>
<p>The previous locale.</p>
<p>Calls the derived imbue(__loc).</p> <h3>pos_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::pubseekoff</b> (<b>off_type</b> __off, <b>ios_base::seekdir</b> __way, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Alters the stream position.</p>
<p><b>Parameters</b></p>
<p><i>__off</i> Offset.
<br/>
<i>__way</i> Value for ios_base::seekdir.
<br/>
<i>__mode</i> Value for ios_base::openmode.</p>
<p>Calls virtual seekoff function.</p> <h3>pos_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::pubseekpos</b> (<b>pos_type</b> __sp, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Alters the stream position.</p>
<p><b>Parameters</b></p>
<p><i>__sp</i> Position
<br/>
<i>__mode</i> Value for ios_base::openmode.</p>
<p>Calls virtual seekpos function.</p> <h3><b>basic_streambuf</b> * <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::pubsetbuf</b> (<b>char_type</b> * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>Entry points for derived buffer functions. The public versions of pubfoo dispatch to the protected derived foo member functions, passing the arguments (if any) and returning the result unchanged.</p> <h3>int <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::pubsync</b> () [inline], [inherited]</h3>
<p>Calls virtual sync function.</p> <h3>int_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::sbumpc</b> () [inline], [inherited]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>If the input read position is available, returns that character and increments the read pointer, otherwise calls and returns uflow().</p> <h3><b>basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::pos_type <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::seekoff (off_type __off, <b>ios_base::seekdir</b> __way, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [protected]<b>, </b> [virtual]<b>, </b> [inherited]<b></b></h3>
<p>Alters the stream positions. Each derived class provides its own appropriate behavior.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns a pos_type that represents an invalid stream position.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p>
<p>References <b>_M_ext_next</b>, and <b>eback()</b>.</p> <h3><b>basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::pos_type <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::seekpos (pos_type __pos, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [protected]<b>, </b> [virtual]<b>, </b> [inherited]<b></b></h3>
<p>Alters the stream positions. Each derived class provides its own appropriate behavior.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns a pos_type that represents an invalid stream position.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p>
<p>References <b>_M_ext_buf</b>, <b>_M_ext_next</b>, <b>eback()</b>, and <b>std::min()</b>.</p> <h3><b>basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::__streambuf_type * <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::setbuf (char_type * __s, <b>streamsize</b> __n) [protected], [virtual], [inherited]</h3>
<p>Manipulates the buffer.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Pointer to a buffer area.
<br/>
<i>__n</i> Size of <i>__s</i>.</p>
<p><b>Returns</b></p>
<p>this</p>
<p>If no file has been opened, and both <i>__s</i> and <i>__n</i> are zero, then the stream becomes unbuffered. Otherwise, __s is used as a buffer; see https://gcc.gnu.org/onlinedocs/libstdc++/manual/streambufs.html#io.streambuf.buffering for more.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p> <h3>void <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::setg</b> (<b>char_type</b> * __gbeg, <b>char_type</b> * __gnext, <b>char_type</b> * __gend) [inline], [protected], [inherited]</h3>
<p>Setting the three read area pointers.</p>
<p><b>Parameters</b></p>
<p><i>__gbeg</i> A pointer.
<br/>
<i>__gnext</i> A pointer.
<br/>
<i>__gend</i> A pointer.</p>
<p><b>Postcondition</b></p>
<p><i>__gbeg</i> == eback(), <i>__gnext</i> == gptr(), and <i>__gend</i> == egptr()</p> <h3>void <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::setp</b> (<b>char_type</b> * __pbeg, <b>char_type</b> * __pend) [inline], [protected], [inherited]</h3>
<p>Setting the three write area pointers.</p>
<p><b>Parameters</b></p>
<p><i>__pbeg</i> A pointer.
<br/>
<i>__pend</i> A pointer.</p>
<p><b>Postcondition</b></p>
<p><i>__pbeg</i> == pbase(), <i>__pbeg</i> == pptr(), and <i>__pend</i> == epptr()</p> <h3>int_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::sgetc</b> () [inline], [inherited]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>If the input read position is available, returns that character, otherwise calls and returns underflow(). Does not move the read position after fetching the character.</p> <h3>streamsize <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::sgetn</b> (<b>char_type</b> * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>Entry point for xsgetn.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> A count.</p>
<p>Returns xsgetn(__s,__n). The effect is to fill <i>__s</i>[0] through <i>__s</i>[__n-1] with characters from the input sequence, if possible.</p> <h3>streamsize <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::showmanyc () [protected], [virtual], [inherited]</h3>
<p>Investigating the data available.</p>
<p><b>Returns</b></p>
<p>An estimate of the number of characters available in the input sequence, or -1.</p>
<p><i>If it returns a positive value, then successive calls to </i>underflow()<i> will not return </i>traits::eof()<i> until at least that number of characters have been supplied. If </i>showmanyc()<i> returns -1, then calls to </i>underflow()<i> or </i>uflow()<i> will fail.</i> [27.5.2.4.3]/1</p>

<p><b>Note</b></p>
<p>Base class version does nothing, returns zero.</p>
<p>The standard adds that <i>the intention is not only that the calls [to underflow or uflow] will not return </i>eof()<i> but that they will return immediately.</i></p>

<p>The standard adds that <i>the morphemes of </i>showmanyc<i> are </i><b>es-how-many-see</b><i>, not </i><b>show-manic</b><i>.</i><b></b></p> <p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p>
<p>References <b>_M_ext_buf_size</b>, <b>_M_reading</b>, <b>eback()</b>, and <b>egptr()</b>.</p> <h3>int_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::snextc</b> () [inline], [inherited]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>Calls sbumpc(), and if that function returns traits::eof(), so does this function. Otherwise, sgetc().</p> <h3>int_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::sputbackc</b> (<b>char_type</b> __c) [inline], [inherited]</h3>
<p>Pushing characters back into the input stream.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to push back.</p>
<p><b>Returns</b></p>
<p>The previous character, if possible.</p>
<p>Similar to sungetc(), but <i>__c</i> is pushed onto the stream instead of <i>the previous character.</i> If successful, the next character fetched from the input stream will be <i>__c</i>.</p> <h3>int_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::sputc</b> (<b>char_type</b> __c) [inline], [inherited]</h3>
<p>Entry point for all single-character output functions.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> A character to output.</p>
<p><b>Returns</b></p>
<p><i>__c</i>, if possible.</p>
<p>One of two public output functions.</p>

<p>If a write position is available for the output sequence (i.e., the buffer is not full), stores <i>__c</i> in that position, increments the position, and returns traits::to_int_type(__c). If a write position is not available, returns overflow(__c).</p> <h3>streamsize <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::sputn</b> (const <b>char_type</b> * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>Entry point for all single-character output functions.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer read area.
<br/>
<i>__n</i> A count.</p>
<p>One of two public output functions.</p>

<p>Returns xsputn(__s,__n). The effect is to write <i>__s</i>[0] through <i>__s</i>[__n-1] to the output sequence, if possible.</p> <h3>int_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::sungetc</b> () [inline], [inherited]</h3>
<p>Moving backwards in the input stream.</p>
<p><b>Returns</b></p>
<p>The previous character, if possible.</p>
<p>If a putback position is available, this function decrements the input pointer and returns that character. Otherwise, calls and returns pbackfail(). The effect is to <i>unget</i> the last character <i>gotten</i>.</p> <h3>int <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::sync () [protected], [virtual], [inherited]</h3>
<p>Synchronizes the buffer arrays with the controlled sequences.</p>
<p><b>Returns</b></p>
<p>-1 on failure.</p>
<p>Each derived class provides its own appropriate behavior, including the definition of <i>failure</i>.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns zero.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p> <h3>virtual int_type <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::uflow</b> () [inline], [protected], [virtual], [inherited]</h3>
<p>Fetches more data from the controlled sequence.</p>
<p><b>Returns</b></p>
<p>The first character from the <i>pending sequence</i>.</p>
<p>Informally, this function does the same thing as underflow(), and in fact is required to call that function. It also returns the new character, like underflow() does. However, this function also moves the read position forward by one.</p> <h3><b>basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::int_type <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::underflow () [protected], [virtual], [inherited]</h3>
<p>Fetches more data from the controlled sequence.</p>
<p><b>Returns</b></p>
<p>The first character from the <i>pending sequence</i>.</p>
<p>Informally, this function is called when the input buffer is exhausted (or does not exist, as buffering need not actually be done). If a buffer exists, it is <i>refilled</i>. In either case, the next available character is returned, or traits::eof() to indicate a null pending sequence.</p>

<p>For a formal definition of the pending sequence, see a good text such as Langer &amp; Kreft, or [27.5.2.4.3]/7-14.</p>

<p>A functioning input streambuf can be created by overriding only this function (no buffer area will be used). For an example, see https://gcc.gnu.org/onlinedocs/libstdc++/manual/streambufs.html</p>

<p><b>Note</b></p>
<p>Base class version does nothing, returns eof().</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p> <h3>streamsize <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::xsgetn (char_type * __s, <b>streamsize</b> __n) [protected], [virtual], [inherited]</h3>
<p>Multiple character extraction.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> Maximum number of characters to assign.</p>
<p><b>Returns</b></p>
<p>The number of characters assigned.</p>
<p>Fills <i>__s</i>[0] through <i>__s</i>[__n-1] with characters from the input sequence, as if by sbumpc(). Stops when either <i>__n</i> characters have been copied, or when traits::eof() would be copied.</p>

<p>It is expected that derived classes provide a more efficient implementation by overriding this definition.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p> <h3>streamsize <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::xsputn (const char_type * __s, <b>streamsize</b> __n) [protected], [virtual], [inherited]</h3>
<p>Multiple character insertion.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> Maximum number of characters to write.</p>
<p><b>Returns</b></p>
<p>The number of characters written.</p>
<p>Writes <i>__s</i>[0] through <i>__s</i>[__n-1] to the output sequence, as if by sputc(). Stops when either <i>n</i> characters have been copied, or when sputc() would return traits::eof().</p>

<p>It is expected that derived classes provide a more efficient implementation by overriding this definition.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>.</p> <h2>Member Data Documentation</h2> <h3>char_type* <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_buf [protected], [inherited]</h3>
<p>Pointer to the beginning of internal buffer.</p> <h3>locale <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::_M_buf_locale</b> [protected], [inherited]</h3>
<p>Current locale setting.</p> <h3>size_t <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_buf_size [protected], [inherited]</h3>
<p>Actual size of internal buffer. This number is equal to the size of the put area + 1 position, reserved for the overflow char of a full area.</p> <h3>char* <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_ext_buf [protected], [inherited]</h3>
<p>Buffer for external characters. Used for input when codecvt::always_noconv() == false. When valid, this corresponds to eback().</p>
<p>Referenced by <b>overflow()</b>, <b>pbackfail()</b>, and <b>seekpos()</b>.</p> <h3>streamsize <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_ext_buf_size [protected], [inherited]</h3>
<p>Size of buffer held by _M_ext_buf.</p>
<p>Referenced by <b>overflow()</b>, <b>pbackfail()</b>, and <b>showmanyc()</b>.</p> <h3>const char* <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_ext_next [protected], [inherited]</h3>
<p>Pointers into the buffer held by _M_ext_buf that delimit a subsequence of bytes that have been read but not yet converted. When valid, _M_ext_next corresponds to egptr().</p>
<p>Referenced by <b>pbackfail()</b>, <b>seekoff()</b>, and <b>seekpos()</b>.</p> <h3>char_type* <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::_M_in_beg</b> [protected], [inherited]</h3>
<p>Start of get area.</p> <h3>char_type* <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::_M_in_cur</b> [protected], [inherited]</h3>
<p>Current read area.</p> <h3>char_type* <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::_M_in_end</b> [protected], [inherited]</h3>
<p>End of get area.</p> <h3>ios_base::openmode <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_mode [protected], [inherited]</h3>
<p>Place to stash in || out || in | out settings for current filebuf.</p> <h3>char_type* <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::_M_out_beg</b> [protected], [inherited]</h3>
<p>Start of put area.</p> <h3>char_type* <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::_M_out_cur</b> [protected], [inherited]</h3>
<p>Current put area.</p> <h3>char_type* <b>std::basic_streambuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;<b>::_M_out_end</b> [protected], [inherited]</h3>
<p>End of put area.</p> <h3>char_type <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_pback [protected], [inherited]</h3>
<p>Necessary bits for putback buffer management.</p>

<p><b>Note</b></p>
<p>pbacks of over one character are not currently supported.</p> <h3>char_type* <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_pback_cur_save [protected], [inherited]</h3>
<p>Necessary bits for putback buffer management.</p>

<p><b>Note</b></p>
<p>pbacks of over one character are not currently supported.</p> <h3>char_type* <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_pback_end_save [protected], [inherited]</h3>
<p>Necessary bits for putback buffer management.</p>

<p><b>Note</b></p>
<p>pbacks of over one character are not currently supported.</p> <h3>bool <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_pback_init [protected], [inherited]</h3>
<p>Necessary bits for putback buffer management.</p>

<p><b>Note</b></p>
<p>pbacks of over one character are not currently supported.</p> <h3>bool <b>std::basic_filebuf</b>&lt; _CharT, <b>encoding_char_traits</b>&lt; _CharT &gt; &gt;::_M_reading [protected], [inherited]</h3>
<p>_M_reading == false &amp;&amp; _M_writing == false for <b>uncommitted</b> mode; _M_reading == true for <b>read</b> mode; _M_writing == true for <b>write</b> mode;</p>

<p>NB: _M_reading == true &amp;&amp; _M_writing == true is unused.</p>
<p>Referenced by <b>showmanyc()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
