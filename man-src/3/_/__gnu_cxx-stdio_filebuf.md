---
title: "__gnu_cxx::stdio_filebuf(3)"
name: "__gnu_cxx-stdio_filebuf"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-stdio_filebuf/"
description: "__gnu_cxx::stdio_filebuf< _CharT, _Traits > – Provides a layer of compatibility for C/POSIX."
---

<p>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt; – Provides a layer of compatibility for C/POSIX.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio_filebuf.h&gt;</code></pre><p>Inherits std::basic_filebuf&lt; _CharT, _Traits &gt;.</p><h3>Public Types</h3><pre><code>typedef codecvt&lt; char_type, char, __state_type &gt; __codecvt_type
typedef __basic_file&lt; char &gt; __file_type
typedef basic_filebuf&lt; char_type, traits_type &gt; __filebuf_type
typedef traits_type::state_type __state_type
typedef basic_streambuf&lt; char_type, traits_type &gt; __streambuf_type
typedef _CharT char_type
typedef traits_type::int_type int_type
typedef traits_type::off_type off_type
typedef traits_type::pos_type pos_type
typedef std::size_t size_t
typedef _Traits traits_type</code></pre><h3>Public Member Functions</h3><pre><code>stdio_filebuf ()
stdio_filebuf (int __fd, std::ios_base::openmode __mode, size_t __size=static_cast&lt; size_t &gt;(BUFSIZ))
stdio_filebuf (std::__c_file *__f, std::ios_base::openmode __mode, size_t __size=static_cast&lt; size_t &gt;(BUFSIZ))
stdio_filebuf (stdio_filebuf &amp;&amp;)=default
virtual ~stdio_filebuf ()
__filebuf_type * close ()
Closes the currently associated file. int fd ()
std::__c_file * file ()
locale getloc () const
Locale access. streamsize in_avail ()
Looking ahead into the stream. bool is_open () const throw ()
Returns true if the external file is open. template&lt;typename _Path&gt; _If_fs_path&lt; _Path, __filebuf_type * &gt; open (const _Path &amp;__s, ios_base::openmode __mode)
Opens an external file. __filebuf_type * open (const char *__s, ios_base::openmode __mode)
Opens an external file. __filebuf_type * open (const std::string &amp;__s, ios_base::openmode __mode)
Opens an external file. stdio_filebuf &amp; operator= (stdio_filebuf &amp;&amp;)=default
locale pubimbue (const locale &amp;__loc)
Entry point for imbue(). int_type sbumpc ()
Getting the next character. int_type sgetc ()
Getting the next character. streamsize sgetn (char_type *__s, streamsize __n)
Entry point for xsgetn. int_type snextc ()
Getting the next character. int_type sputbackc (char_type __c)
Pushing characters back into the input stream. int_type sputc (char_type __c)
Entry point for all single-character output functions. streamsize sputn (const char_type *__s, streamsize __n)
Entry point for all single-character output functions. int_type sungetc ()
Moving backwards in the input stream. void swap (stdio_filebuf &amp;__fb)
void swap (basic_filebuf &amp;)</code></pre><p>basic_streambuf * pubsetbuf (char_type *__s, streamsize __n) Entry points for derived buffer functions. pos_type pubseekoff (off_type __off, ios_base::seekdir __way, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream position. pos_type pubseekpos (pos_type __sp, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream position. int pubsync () Calls virtual sync function.</p><h3>Protected Member Functions</h3><p>void __safe_gbump (streamsize __n) void __safe_pbump (streamsize __n) void _M_allocate_internal_buffer () bool _M_convert_to_external (char_type *, streamsize) void _M_create_pback () void _M_destroy_internal_buffer () throw () void _M_destroy_pback () throw () int _M_get_ext_pos (__state_type &amp;__state) pos_type _M_seek (off_type __off, ios_base::seekdir __way, __state_type __state) void _M_set_buffer (streamsize __off) bool _M_terminate_output () void gbump (int __n) Moving the read position. virtual void imbue (const locale &amp;__loc) Changes translations. virtual int_type overflow (int_type __c=_Traits::eof()) Consumes data from the buffer; writes to the controlled sequence. virtual int_type pbackfail (int_type __c=_Traits::eof()) Tries to back up the input sequence. void pbump (int __n) Moving the write position. virtual pos_type seekoff (off_type __off, ios_base::seekdir __way, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream positions. virtual pos_type seekpos (pos_type __pos, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream positions. virtual __streambuf_type * setbuf (char_type *__s, streamsize __n) Manipulates the buffer. void setg (char_type *__gbeg, char_type *__gnext, char_type *__gend) Setting the three read area pointers. void setp (char_type *__pbeg, char_type *__pend) Setting the three write area pointers. virtual streamsize showmanyc () Investigating the data available. void swap (basic_streambuf &amp;__sb) virtual int sync () Synchronizes the buffer arrays with the controlled sequences. virtual int_type uflow () Fetches more data from the controlled sequence. virtual int_type underflow () Fetches more data from the controlled sequence. virtual streamsize xsgetn (char_type *__s, streamsize __n) Multiple character extraction. virtual streamsize xsputn (const char_type *__s, streamsize __n) Multiple character insertion.</p><p>char_type * eback () const Access to the get area. char_type * gptr () const Access to the get area. char_type * egptr () const Access to the get area.</p><p>char_type * pbase () const Access to the put area. char_type * pptr () const Access to the put area. char_type * epptr () const Access to the put area.</p><h3>Protected Attributes</h3><p>char_type * _M_buf Pointer to the beginning of internal buffer. bool _M_buf_allocated locale _M_buf_locale Current locale setting. size_t _M_buf_size const __codecvt_type * _M_codecvt char * _M_ext_buf streamsize _M_ext_buf_size char * _M_ext_end const char * _M_ext_next __file_type _M_file char_type * _M_in_beg Start of get area. char_type * _M_in_cur Current read area. char_type * _M_in_end End of get area. __c_lock _M_lock ios_base::openmode _M_mode Place to stash in || out || in | out settings for current filebuf. char_type * _M_out_beg Start of put area. char_type * _M_out_cur Current put area. char_type * _M_out_end End of put area. bool _M_reading __state_type _M_state_beg __state_type _M_state_cur __state_type _M_state_last bool _M_writing</p><p>char_type _M_pback char_type * _M_pback_cur_save char_type * _M_pback_end_save bool _M_pback_init</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;&gt;</h3>
<p>class __gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;&quot;Provides a layer of compatibility for C/POSIX.</p>
<p>This GNU extension provides extensions for working with standard C FILE*'s and POSIX file descriptors. It must be instantiated by the user with the type of character used in the file stream, e.g., stdio_filebuf&lt;char&gt;.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;&gt; <b>__gnu_cxx::stdio_filebuf</b>&lt; _CharT, _Traits &gt;::stdio_filebuf () [inline]</h3>
<p>deferred initialization</p>
<p>References <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::basic_filebuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>__gnu_cxx::stdio_filebuf</b>&lt; _CharT, _Traits &gt;::stdio_filebuf (int __fd, <b>std::ios_base::openmode</b> __mode, size_t __size = static_cast&lt;size_t&gt;( BUFSIZ ))</h3>
<p><b>Parameters</b></p>
<p><i>__fd</i> An open file descriptor.
<br/>
<i>__mode</i> Same meaning as in a standard filebuf.
<br/>
<i>__size</i> Optimal or preferred size of internal buffer, in chars.</p>
<p>This constructor associates a file stream buffer with an open POSIX file descriptor. The file descriptor will be automatically closed when the stdio_filebuf is closed/destroyed.</p>
<p>References <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::_M_buf_size</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::_M_mode</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::_M_reading</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::_M_set_buffer()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::is_open()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>__gnu_cxx::stdio_filebuf</b>&lt; _CharT, _Traits &gt;::stdio_filebuf (std::__c_file * __f, <b>std::ios_base::openmode</b> __mode, size_t __size = static_cast&lt;size_t&gt;( BUFSIZ ))</h3>
<p><b>Parameters</b></p>
<p><i>__f</i> An open FILE*.
<br/>
<i>__mode</i> Same meaning as in a standard filebuf.
<br/>
<i>__size</i> Optimal or preferred size of internal buffer, in chars. Defaults to system's BUFSIZ.</p>
<p>This constructor associates a file stream buffer with an open C FILE*. The FILE* will not be automatically closed when the stdio_filebuf is closed/destroyed.</p>
<p>References <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::_M_buf_size</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::_M_mode</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::_M_reading</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::_M_set_buffer()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::is_open()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>__gnu_cxx::stdio_filebuf</b>&lt; _CharT, _Traits &gt;::~<b>stdio_filebuf</b> () [virtual]</h3>
<p>Closes the external data stream if the file descriptor constructor was used.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_create_pback () [inline], [protected], [inherited]</h3>
<p>Initializes pback buffers, and moves normal buffers to safety. Assumptions: _M_in_cur has already been moved back</p>
<p>Referenced by <b>pbackfail()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_destroy_pback () [inline], [protected], [inherited]</h3>
<p>Deactivates pback buffer contents, and restores normal buffer. Assumptions: The pback buffer has only moved forward.</p>
<p>Referenced by <b>overflow()</b>, <b>seekoff()</b>, <b>seekpos()</b>, <b>underflow()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_set_buffer (<b>streamsize</b> __off) [inline], [protected], [inherited]</h3>
<p>This function sets the pointers of the internal buffer, both get and put areas. Typically:</p>

<p>__off == egptr() - eback() upon underflow/uflow (<b>read</b> mode); __off == 0 upon overflow (<b>write</b> mode); __off == -1 upon open, setbuf, seekoff/pos (<b>uncommitted</b> mode).</p>

<p>NB: epptr() - pbase() == _M_buf_size - 1, since _M_buf_size reflects the actual allocated memory and the last cell is reserved for the overflow char of a full put area.</p>
<p>Referenced by <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>close()</b>, <b>imbue()</b>, <b>open()</b>, <b>overflow()</b>, <b>pbackfail()</b>, <b>underflow()</b>, <b>xsgetn()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_filebuf</b>&lt; _CharT, _Traits &gt;::__filebuf_type * <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::close () [inherited]</h3>
<p>Closes the currently associated file.</p>
<p><b>Returns</b></p>
<p>this on success, NULL on failure</p>
<p>If no file is currently open, this function immediately fails.</p>

<p>If a <i>put buffer area</i> exists, overflow(eof) is called to flush all the characters. The file is then closed.</p>

<p>If any operations fail, this function also fails.</p>
<p>References <b>basic_filebuf()</b>, <b>_M_mode</b>, <b>_M_pback_init</b>, <b>_M_reading</b>, <b>_M_set_buffer()</b>, and <b>is_open()</b>.</p>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::~basic_filebuf()</b>, and <b>open()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::eback () const [inline], [protected], [inherited]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_destroy_pback()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::imbue()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::pbackfail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputbackc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sungetc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::underflow()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::egptr () const [inline], [protected], [inherited]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_create_pback()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::in_avail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sbumpc()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sgetc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::showmanyc()</b>, <b>std::basic_stringbuf&lt; char &gt;::showmanyc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::underflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::underflow()</b>, <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::underflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::epptr () const [inline], [protected], [inherited]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul>
<p>Referenced by <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;&gt; int <b>__gnu_cxx::stdio_filebuf</b>&lt; _CharT, _Traits &gt;::fd () [inline]</h3>
<p><b>Returns</b></p>
<p>The underlying file descriptor.</p>
<p>Once associated with an external data stream, this function can be used to access the underlying POSIX file descriptor. Note that there is no way for the library to track what you do with the descriptor, so be careful.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;&gt; std::__c_file * <b>__gnu_cxx::stdio_filebuf</b>&lt; _CharT, _Traits &gt;::file () [inline]</h3>
<p><b>Returns</b></p>
<p>The underlying FILE*.</p>
<p>This function can be used to access the underlying &quot;C&quot; file pointer. Note that there is no way for the library to track what you do with the file, so be careful.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::gbump (int __n) [inline], [protected], [inherited]</h3>
<p>Moving the read position.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The delta by which to move.</p>
<p>This just advances the read position without returning any data.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::pbackfail()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sbumpc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputbackc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sungetc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::uflow()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; locale <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::getloc () const [inline], [inherited]</h3>
<p>Locale access.</p>
<p><b>Returns</b></p>
<p>The current locale in effect.</p>
<p>If pubimbue(loc) has been called, then the most recent loc is returned. Otherwise the global locale in effect at the time of construction is returned.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubimbue()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::gptr () const [inline], [protected], [inherited]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_create_pback()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_destroy_pback()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::imbue()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::in_avail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::pbackfail()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sbumpc()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sgetc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::showmanyc()</b>, <b>std::basic_stringbuf&lt; char &gt;::showmanyc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputbackc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sungetc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::uflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::underflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::underflow()</b>, <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::underflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::imbue (const <b>locale</b> &amp; __loc) [protected], [virtual], [inherited]</h3>
<p>Changes translations.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> A new locale.</p>
<p>Translations done during I/O which depend on the current locale are changed by this call. The standard adds, <i>Between invocations of this function a class derived from streambuf can safely cache results of calls to locale functions and to members of facets so obtained.</i></p>

<p><b>Note</b></p>
<p>Base class version does nothing.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_ext_buf</b>, <b>_M_ext_next</b>, <b>_M_mode</b>, <b>_M_reading</b>, <b>_M_set_buffer()</b>, <b>std::ios_base::cur</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::eback()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::gptr()</b>, <b>std::has_facet()</b>, <b>is_open()</b>, <b>seekoff()</b>, and <b>std::use_facet()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; streamsize <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::in_avail () [inline], [inherited]</h3>
<p>Looking ahead into the stream.</p>
<p><b>Returns</b></p>
<p>The number of characters available.</p>
<p>If a read position is available, returns the number of characters available for reading before the buffer must be refilled. Otherwise returns the derived showmanyc().</p> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::is_open () const [inline], [inherited]</h3>
<p>Returns true if the external file is open.</p>
<p>Referenced by <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>close()</b>, <b>imbue()</b>, <b>open()</b>, <b>seekoff()</b>, <b>seekpos()</b>, <b>setbuf()</b>, and <b>showmanyc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; template&lt;typename _Path&gt; _If_fs_path&lt; _Path, __filebuf_type * &gt; <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::open (const _Path &amp; __s, <b>ios_base::openmode</b> __mode) [inline], [inherited]</h3>
<p>Opens an external file.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The name of the file, as a filesystem::path.
<br/>
<i>__mode</i> The open mode flags.</p>
<p><b>Returns</b></p>
<p>this on success, NULL on failure</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_filebuf</b>&lt; _CharT, _Traits &gt;::__filebuf_type * <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::open (const char * __s, <b>ios_base::openmode</b> __mode) [inherited]</h3>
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
+---------------------------------------------------------+</pre>
<p>References <b>_M_mode</b>, <b>_M_reading</b>, <b>_M_set_buffer()</b>, <b>std::ios_base::ate</b>, <b>close()</b>, <b>std::ios_base::end</b>, <b>is_open()</b>, and <b>seekoff()</b>.</p>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::open()</b>, and <b>std::basic_filebuf&lt; char_type, traits_type &gt;::open()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __filebuf_type * <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::open (const <b>std::string</b> &amp; __s, <b>ios_base::openmode</b> __mode) [inline], [inherited]</h3>
<p>Opens an external file.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The name of the file.
<br/>
<i>__mode</i> The open mode flags.</p>
<p><b>Returns</b></p>
<p>this on success, NULL on failure</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_filebuf</b>&lt; _CharT, _Traits &gt;::int_type <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::overflow (int_type __c = _Traits::eof()) [protected], [virtual], [inherited]</h3>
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
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_buf_size</b>, <b>_M_destroy_pback()</b>, <b>_M_mode</b>, <b>_M_reading</b>, <b>_M_set_buffer()</b>, <b>std::ios_base::app</b>, <b>std::ios_base::cur</b>, <b>std::ios_base::out</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pbase()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pbump()</b>, and <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pptr()</b>.</p>
<p>Referenced by <b>pbackfail()</b>, <b>sync()</b>, <b>underflow()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_filebuf</b>&lt; _CharT, _Traits &gt;::int_type <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::pbackfail (int_type __c = _Traits::eof()) [protected], [virtual], [inherited]</h3>
<p>Tries to back up the input sequence.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to be inserted back into the sequence.</p>
<p><b>Returns</b></p>
<p>eof() on failure, <i>some other value</i> on success</p>
<p><b>Postcondition</b></p>
<p>The constraints of gptr(), eback(), and pptr() are the same as for underflow().</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns eof().</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_create_pback()</b>, <b>_M_mode</b>, <b>_M_pback_init</b>, <b>_M_reading</b>, <b>_M_set_buffer()</b>, <b>std::ios_base::cur</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::eback()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::gbump()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::gptr()</b>, <b>std::ios_base::in</b>, <b>overflow()</b>, <b>seekoff()</b>, and <b>underflow()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pbase () const [inline], [protected], [inherited]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; char &gt;::str()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::sync()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pbump (int __n) [inline], [protected], [inherited]</h3>
<p>Moving the write position.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The delta by which to move.</p>
<p>This just advances the write position without returning any data.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pptr () const [inline], [protected], [inherited]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::sync()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; locale <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubimbue (const <b>locale</b> &amp; __loc) [inline], [inherited]</h3>
<p>Entry point for imbue().</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The new locale.</p>
<p><b>Returns</b></p>
<p>The previous locale.</p>
<p>Calls the derived imbue(__loc).</p> <h3>template&lt;typename _CharT, typename _Traits&gt; pos_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubseekoff (<b>off_type</b> __off, <b>ios_base::seekdir</b> __way, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Alters the stream position.</p>
<p><b>Parameters</b></p>
<p><i>__off</i> Offset.
<br/>
<i>__way</i> Value for ios_base::seekdir.
<br/>
<i>__mode</i> Value for ios_base::openmode.</p>
<p>Calls virtual seekoff function.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; pos_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubseekpos (<b>pos_type</b> __sp, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Alters the stream position.</p>
<p><b>Parameters</b></p>
<p><i>__sp</i> Position
<br/>
<i>__mode</i> Value for ios_base::openmode.</p>
<p>Calls virtual seekpos function.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_streambuf</b> * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubsetbuf (<b>char_type</b> * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>Entry points for derived buffer functions. The public versions of pubfoo dispatch to the protected derived foo member functions, passing the arguments (if any) and returning the result unchanged.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubsync () [inline], [inherited]</h3>
<p>Calls virtual sync function.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::sync()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sbumpc () [inline], [inherited]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>If the input read position is available, returns that character and increments the read pointer, otherwise calls and returns uflow().</p>
<p>Referenced by <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::snextc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_filebuf</b>&lt; _CharT, _Traits &gt;::pos_type <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::seekoff (off_type , <b>ios_base::seekdir</b> , <b>ios_base::openmode</b> = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [protected]<b>, </b> [virtual]<b>, </b> [inherited]<b></b></h3>
<p>Alters the stream positions. Each derived class provides its own appropriate behavior.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns a pos_type that represents an invalid stream position.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_destroy_pback()</b>, <b>_M_reading</b>, <b>std::ios_base::cur</b>, <b>is_open()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pbase()</b>, and <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pptr()</b>.</p>
<p>Referenced by <b>imbue()</b>, <b>open()</b>, and <b>pbackfail()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_filebuf</b>&lt; _CharT, _Traits &gt;::pos_type <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::seekpos (pos_type , <b>ios_base::openmode</b> = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [protected]<b>, </b> [virtual]<b>, </b> [inherited]<b></b></h3>
<p>Alters the stream positions. Each derived class provides its own appropriate behavior.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns a pos_type that represents an invalid stream position.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_destroy_pback()</b>, <b>std::ios_base::beg</b>, and <b>is_open()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_filebuf</b>&lt; _CharT, _Traits &gt;::__streambuf_type * <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::setbuf (char_type * __s, <b>streamsize</b> __n) [protected], [virtual], [inherited]</h3>
<p>Manipulates the buffer.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Pointer to a buffer area.
<br/>
<i>__n</i> Size of <i>__s</i>.</p>
<p><b>Returns</b></p>
<p>this</p>
<p>If no file has been opened, and both <i>__s</i> and <i>__n</i> are zero, then the stream becomes unbuffered. Otherwise, __s is used as a buffer; see https://gcc.gnu.org/onlinedocs/libstdc++/manual/streambufs.html#io.streambuf.buffering for more.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_buf</b>, <b>_M_buf_size</b>, and <b>is_open()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::setg (<b>char_type</b> * __gbeg, <b>char_type</b> * __gnext, <b>char_type</b> * __gend) [inline], [protected], [inherited]</h3>
<p>Setting the three read area pointers.</p>
<p><b>Parameters</b></p>
<p><i>__gbeg</i> A pointer.
<br/>
<i>__gnext</i> A pointer.
<br/>
<i>__gend</i> A pointer.</p>
<p><b>Postcondition</b></p>
<p><i>__gbeg</i> == eback(), <i>__gnext</i> == gptr(), and <i>__gend</i> == egptr()</p>
<p>Referenced by <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::wbuffer_convert()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_create_pback()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_destroy_pback()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::setp (<b>char_type</b> * __pbeg, <b>char_type</b> * __pend) [inline], [protected], [inherited]</h3>
<p>Setting the three write area pointers.</p>
<p><b>Parameters</b></p>
<p><i>__pbeg</i> A pointer.
<br/>
<i>__pend</i> A pointer.</p>
<p><b>Postcondition</b></p>
<p><i>__pbeg</i> == pbase(), <i>__pbeg</i> == pptr(), and <i>__pend</i> == epptr()</p>
<p>Referenced by <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::wbuffer_convert()</b>, and <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sgetc () [inline], [inherited]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>If the input read position is available, returns that character, otherwise calls and returns underflow(). Does not move the read position after fetching the character.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::ignore()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::seekg()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::snextc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; streamsize <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sgetn (<b>char_type</b> * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>Entry point for xsgetn.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> A count.</p>
<p>Returns xsgetn(__s,__n). The effect is to fill <i>__s</i>[0] through <i>__s</i>[__n-1] with characters from the input sequence, if possible.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; streamsize <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::showmanyc () [protected], [virtual], [inherited]</h3>
<p>Investigating the data available.</p>
<p><b>Returns</b></p>
<p>An estimate of the number of characters available in the input sequence, or -1.</p>
<p><i>If it returns a positive value, then successive calls to </i>underflow()<i> will not return </i>traits::eof()<i> until at least that number of characters have been supplied. If </i>showmanyc()<i> returns -1, then calls to </i>underflow()<i> or </i>uflow()<i> will fail.</i> [27.5.2.4.3]/1</p>

<p><b>Note</b></p>
<p>Base class version does nothing, returns zero.</p>
<p>The standard adds that <i>the intention is not only that the calls [to underflow or uflow] will not return </i>eof()<i> but that they will return immediately.</i></p>

<p>The standard adds that <i>the morphemes of </i>showmanyc<i> are </i><b>es-how-many-see</b><i>, not </i><b>show-manic</b><i>.</i><b></b></p> <p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_mode</b>, <b>std::ios_base::binary</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::egptr()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::gptr()</b>, <b>std::ios_base::in</b>, and <b>is_open()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::snextc () [inline], [inherited]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>Calls sbumpc(), and if that function returns traits::eof(), so does this function. Otherwise, sgetc().</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::putback()</b>, and <b>std::basic_iostream&lt; char_type, traits_type &gt;::seekg()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sputbackc (<b>char_type</b> __c) [inline], [inherited]</h3>
<p>Pushing characters back into the input stream.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to push back.</p>
<p><b>Returns</b></p>
<p>The previous character, if possible.</p>
<p>Similar to sungetc(), but <i>__c</i> is pushed onto the stream instead of <i>the previous character.</i> If successful, the next character fetched from the input stream will be <i>__c</i>.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sputc (<b>char_type</b> __c) [inline], [inherited]</h3>
<p>Entry point for all single-character output functions.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> A character to output.</p>
<p><b>Returns</b></p>
<p><i>__c</i>, if possible.</p>
<p>One of two public output functions.</p>

<p>If a write position is available for the output sequence (i.e., the buffer is not full), stores <i>__c</i> in that position, increments the position, and returns traits::to_int_type(__c). If a write position is not available, returns overflow(__c).</p>
<p>Referenced by <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::overflow()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; streamsize <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sputn (const <b>char_type</b> * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>Entry point for all single-character output functions.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer read area.
<br/>
<i>__n</i> A count.</p>
<p>One of two public output functions.</p>

<p>Returns xsputn(__s,__n). The effect is to write <i>__s</i>[0] through <i>__s</i>[__n-1] to the output sequence, if possible.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sungetc () [inline], [inherited]</h3>
<p>Moving backwards in the input stream.</p>
<p><b>Returns</b></p>
<p>The previous character, if possible.</p>
<p>If a putback position is available, this function decrements the input pointer and returns that character. Otherwise, calls and returns pbackfail(). The effect is to <i>unget</i> the last character <i>gotten</i>.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::sync () [protected], [virtual], [inherited]</h3>
<p>Synchronizes the buffer arrays with the controlled sequences.</p>
<p><b>Returns</b></p>
<p>-1 on failure.</p>
<p>Each derived class provides its own appropriate behavior, including the definition of <i>failure</i>.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns zero.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>overflow()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pbase()</b>, and <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pptr()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual int_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::uflow () [inline], [protected], [virtual], [inherited]</h3>
<p>Fetches more data from the controlled sequence.</p>
<p><b>Returns</b></p>
<p>The first character from the <i>pending sequence</i>.</p>
<p>Informally, this function does the same thing as underflow(), and in fact is required to call that function. It also returns the new character, like underflow() does. However, this function also moves the read position forward by one.</p>
<p>Reimplemented in <b>__gnu_cxx::stdio_sync_filebuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sbumpc()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_filebuf</b>&lt; _CharT, _Traits &gt;::int_type <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::underflow () [protected], [virtual], [inherited]</h3>
<p>Fetches more data from the controlled sequence.</p>
<p><b>Returns</b></p>
<p>The first character from the <i>pending sequence</i>.</p>
<p>Informally, this function is called when the input buffer is exhausted (or does not exist, as buffering need not actually be done). If a buffer exists, it is <i>refilled</i>. In either case, the next available character is returned, or traits::eof() to indicate a null pending sequence.</p>

<p>For a formal definition of the pending sequence, see a good text such as Langer &amp; Kreft, or [27.5.2.4.3]/7-14.</p>

<p>A functioning input streambuf can be created by overriding only this function (no buffer area will be used). For an example, see https://gcc.gnu.org/onlinedocs/libstdc++/manual/streambufs.html</p>

<p><b>Note</b></p>
<p>Base class version does nothing, returns eof().</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_buf_size</b>, <b>_M_destroy_pback()</b>, <b>_M_mode</b>, <b>_M_set_buffer()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::eback()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::egptr()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::gptr()</b>, <b>std::ios_base::in</b>, and <b>overflow()</b>.</p>
<p>Referenced by <b>pbackfail()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; streamsize <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::xsgetn (char_type * __s, <b>streamsize</b> __n) [protected], [virtual], [inherited]</h3>
<p>Multiple character extraction.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> Maximum number of characters to assign.</p>
<p><b>Returns</b></p>
<p>The number of characters assigned.</p>
<p>Fills <i>__s</i>[0] through <i>__s</i>[__n-1] with characters from the input sequence, as if by sbumpc(). Stops when either <i>__n</i> characters have been copied, or when traits::eof() would be copied.</p>

<p>It is expected that derived classes provide a more efficient implementation by overriding this definition.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_buf_size</b>, <b>_M_destroy_pback()</b>, <b>_M_mode</b>, <b>_M_pback_init</b>, <b>_M_reading</b>, <b>_M_set_buffer()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::eback()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::egptr()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::gbump()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::gptr()</b>, <b>std::ios_base::in</b>, <b>overflow()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::setg()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; streamsize <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::xsputn (const char_type * __s, <b>streamsize</b> __n) [protected], [virtual], [inherited]</h3>
<p>Multiple character insertion.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> Maximum number of characters to write.</p>
<p><b>Returns</b></p>
<p>The number of characters written.</p>
<p>Writes <i>__s</i>[0] through <i>__s</i>[__n-1] to the output sequence, as if by sputc(). Stops when either <i>n</i> characters have been copied, or when sputc() would return traits::eof().</p>

<p>It is expected that derived classes provide a more efficient implementation by overriding this definition.</p>
<p>Reimplemented from <b>std::basic_streambuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>References <b>_M_buf_size</b>, <b>_M_mode</b>, <b>_M_reading</b>, <b>_M_set_buffer()</b>, <b>std::ios_base::app</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::epptr()</b>, <b>std::min()</b>, <b>std::ios_base::out</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pbase()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pptr()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::xsputn()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_buf [protected], [inherited]</h3>
<p>Pointer to the beginning of internal buffer.</p>
<p>Referenced by <b>basic_filebuf()</b>, and <b>setbuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; locale <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_buf_locale [protected], [inherited]</h3>
<p>Current locale setting.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::basic_filebuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; size_t <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_buf_size [protected], [inherited]</h3>
<p>Actual size of internal buffer. This number is equal to the size of the put area + 1 position, reserved for the overflow char of a full area.</p>
<p>Referenced by <b>basic_filebuf()</b>, <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>overflow()</b>, <b>setbuf()</b>, <b>underflow()</b>, <b>xsgetn()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char* <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_ext_buf [protected], [inherited]</h3>
<p>Buffer for external characters. Used for input when codecvt::always_noconv() == false. When valid, this corresponds to eback().</p>
<p>Referenced by <b>basic_filebuf()</b>, and <b>imbue()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; streamsize <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_ext_buf_size [protected], [inherited]</h3>
<p>Size of buffer held by _M_ext_buf.</p>
<p>Referenced by <b>basic_filebuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; const char* <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_ext_next [protected], [inherited]</h3>
<p>Pointers into the buffer held by _M_ext_buf that delimit a subsequence of bytes that have been read but not yet converted. When valid, _M_ext_next corresponds to egptr().</p>
<p>Referenced by <b>basic_filebuf()</b>, and <b>imbue()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_in_beg [protected], [inherited]</h3>
<p>Start of get area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_in_cur [protected], [inherited]</h3>
<p>Current read area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_in_end [protected], [inherited]</h3>
<p>End of get area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; ios_base::openmode <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_mode [protected], [inherited]</h3>
<p>Place to stash in || out || in | out settings for current filebuf.</p>
<p>Referenced by <b>basic_filebuf()</b>, <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>close()</b>, <b>imbue()</b>, <b>open()</b>, <b>overflow()</b>, <b>pbackfail()</b>, <b>showmanyc()</b>, <b>underflow()</b>, <b>xsgetn()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_out_beg [protected], [inherited]</h3>
<p>Start of put area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_out_cur [protected], [inherited]</h3>
<p>Current put area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_out_end [protected], [inherited]</h3>
<p>End of put area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_pback [protected], [inherited]</h3>
<p>Necessary bits for putback buffer management.</p>

<p><b>Note</b></p>
<p>pbacks of over one character are not currently supported.</p>
<p>Referenced by <b>basic_filebuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_pback_cur_save [protected], [inherited]</h3>
<p>Necessary bits for putback buffer management.</p>

<p><b>Note</b></p>
<p>pbacks of over one character are not currently supported.</p>
<p>Referenced by <b>basic_filebuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type* <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_pback_end_save [protected], [inherited]</h3>
<p>Necessary bits for putback buffer management.</p>

<p><b>Note</b></p>
<p>pbacks of over one character are not currently supported.</p>
<p>Referenced by <b>basic_filebuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_pback_init [protected], [inherited]</h3>
<p>Necessary bits for putback buffer management.</p>

<p><b>Note</b></p>
<p>pbacks of over one character are not currently supported.</p>
<p>Referenced by <b>basic_filebuf()</b>, <b>close()</b>, <b>pbackfail()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_filebuf</b>&lt; _CharT, _Traits &gt;::_M_reading [protected], [inherited]</h3>
<p>_M_reading == false &amp;&amp; _M_writing == false for <b>uncommitted</b> mode; _M_reading == true for <b>read</b> mode; _M_writing == true for <b>write</b> mode;</p>

<p>NB: _M_reading == true &amp;&amp; _M_writing == true is unused.</p>
<p>Referenced by <b>basic_filebuf()</b>, <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>__gnu_cxx::stdio_filebuf&lt; _CharT, _Traits &gt;::stdio_filebuf()</b>, <b>close()</b>, <b>imbue()</b>, <b>open()</b>, <b>overflow()</b>, <b>pbackfail()</b>, <b>seekoff()</b>, <b>xsgetn()</b>, and <b>xsputn()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
