---
title: "std::basic_streambuf(3)"
name: "std-basic_streambuf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-basic_streambuf/"
description: "std::basic_streambuf< _CharT, _Traits > – The actual work of input and output (interface)."
---

<p>std::basic_streambuf&lt; _CharT, _Traits &gt; – The actual work of input and output (interface).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;streambuf&gt;</code></pre><p>Inherited by std::basic_filebuf&lt; wchar_t &gt;, std::basic_stringbuf&lt; wchar_t &gt;, __gnu_cxx::stdio_sync_filebuf&lt; _CharT, _Traits &gt;, std::basic_filebuf&lt; _CharT, _Traits &gt;, std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;, and std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
typedef _Traits traits_type
typedef traits_type::int_type int_type
typedef traits_type::pos_type pos_type
typedef traits_type::off_type off_type
typedef basic_streambuf&lt; char_type, traits_type &gt; __streambuf_type
This is a non-standard type.</code></pre><h3>Public Member Functions</h3><p>virtual ~basic_streambuf () Destructor deallocates no buffer space. locale getloc () const Locale access. streamsize in_avail () Looking ahead into the stream. locale pubimbue (const locale &amp;__loc) Entry point for imbue(). int_type sbumpc () Getting the next character. int_type sgetc () Getting the next character. streamsize sgetn (char_type *__s, streamsize __n) Entry point for xsgetn. int_type snextc () Getting the next character. int_type sputbackc (char_type __c) Pushing characters back into the input stream. int_type sputc (char_type __c) Entry point for all single-character output functions. streamsize sputn (const char_type *__s, streamsize __n) Entry point for all single-character output functions. int_type sungetc () Moving backwards in the input stream.</p><p>basic_streambuf * pubsetbuf (char_type *__s, streamsize __n) Entry points for derived buffer functions. pos_type pubseekoff (off_type __off, ios_base::seekdir __way, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream position. pos_type pubseekpos (pos_type __sp, ios_base::openmode __mode=ios_base::in|ios_base::out) Alters the stream position. int pubsync () Calls virtual sync function.</p><h3>Protected Member Functions</h3><p>basic_streambuf () Base constructor. basic_streambuf (const basic_streambuf &amp;) void __safe_gbump (streamsize __n) void __safe_pbump (streamsize __n) void gbump (int __n) Moving the read position. virtual void imbue (const locale &amp;__loc) Changes translations. basic_streambuf &amp; operator= (const basic_streambuf &amp;) virtual int_type overflow (int_type __c=traits_type::eof()) Consumes data from the buffer; writes to the controlled sequence. virtual int_type pbackfail (int_type __c=traits_type::eof()) Tries to back up the input sequence. void pbump (int __n) Moving the write position. virtual pos_type seekoff (off_type, ios_base::seekdir, ios_base::openmode=ios_base::in|ios_base::out) Alters the stream positions. virtual pos_type seekpos (pos_type, ios_base::openmode=ios_base::in|ios_base::out) Alters the stream positions. virtual basic_streambuf&lt; char_type, _Traits &gt; * setbuf (char_type *, streamsize) Manipulates the buffer. void setg (char_type *__gbeg, char_type *__gnext, char_type *__gend) Setting the three read area pointers. void setp (char_type *__pbeg, char_type *__pend) Setting the three write area pointers. virtual streamsize showmanyc () Investigating the data available. void swap (basic_streambuf &amp;__sb) virtual int sync () Synchronizes the buffer arrays with the controlled sequences. virtual int_type uflow () Fetches more data from the controlled sequence. virtual int_type underflow () Fetches more data from the controlled sequence. virtual streamsize xsgetn (char_type *__s, streamsize __n) Multiple character extraction. virtual streamsize xsputn (const char_type *__s, streamsize __n) Multiple character insertion.</p><p>char_type * eback () const Access to the get area. char_type * gptr () const Access to the get area. char_type * egptr () const Access to the get area.</p><p>char_type * pbase () const Access to the put area. char_type * pptr () const Access to the put area. char_type * epptr () const Access to the put area.</p><h3>Protected Attributes</h3><p>locale _M_buf_locale Current locale setting. char_type * _M_in_beg Start of get area. char_type * _M_in_cur Current read area. char_type * _M_in_end End of get area. char_type * _M_out_beg Start of put area. char_type * _M_out_cur Current put area. char_type * _M_out_end End of put area.</p><h3>Friends</h3><p>template&lt;bool _IsMove, typename _CharT2&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, _CharT2 * &gt;::__type __copy_move_a2 (istreambuf_iterator&lt; _CharT2 &gt;, istreambuf_iterator&lt; _CharT2 &gt;, _CharT2 *) streamsize __copy_streambufs_eof (basic_streambuf *__sbin, basic_streambuf *__sbout, bool &amp;__ineof) void __istream_extract (istream &amp;, char *, streamsize) template&lt;typename _CharT2, typename _Distance&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, void &gt;::__type advance (istreambuf_iterator&lt; _CharT2 &gt; &amp;, _Distance) class basic_ios&lt; char_type, traits_type &gt; class basic_istream&lt; char_type, traits_type &gt; class basic_ostream&lt; char_type, traits_type &gt; template&lt;typename _CharT2&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, istreambuf_iterator&lt; _CharT2 &gt; &gt;::__type find (istreambuf_iterator&lt; _CharT2 &gt;, istreambuf_iterator&lt; _CharT2 &gt;, const _CharT2 &amp;) template&lt;typename _CharT2, typename _Traits2, typename _Alloc&gt; basic_istream&lt; _CharT2, _Traits2 &gt; &amp; getline (basic_istream&lt; _CharT2, _Traits2 &gt; &amp;, basic_string&lt; _CharT2, _Traits2, _Alloc &gt; &amp;, _CharT2) class istreambuf_iterator&lt; char_type, traits_type &gt; template&lt;typename _CharT2, typename _Traits2, typename _Alloc&gt; basic_istream&lt; _CharT2, _Traits2 &gt; &amp; operator&gt;&gt; (basic_istream&lt; _CharT2, _Traits2 &gt; &amp;, basic_string&lt; _CharT2, _Traits2, _Alloc &gt; &amp;) class ostreambuf_iterator&lt; char_type, traits_type &gt;</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits&gt;</h3>
<p>class std::basic_streambuf&lt; _CharT, _Traits &gt;&quot;The actual work of input and output (interface).</p>

<p><b>Template Parameters</b></p>
<p><i>_CharT</i> Type of character stream.
<br/>
<i>_Traits</i> Traits for character type, defaults to char_traits&lt;_CharT&gt;.</p>
<p>This is a base class. Derived stream buffers each control a pair of character sequences: one for input, and one for output.</p>

<p>Section [27.5.1] of the standard describes the requirements and behavior of stream buffer classes. That section (three paragraphs) is reproduced here, for simplicity and accuracy.</p>

<dl> 
<dt>1.</dt> 
<dd>Stream buffers can impose various constraints on the sequences they control. Some constraints are:</dd> 
<dt> •</dt> 
<dd>The controlled input sequence can be not readable.</dd> 
<dt> •</dt> 
<dd>The controlled output sequence can be not writable.</dd> 
<dt> •</dt> 
<dd>The controlled sequences can be associated with the contents of other representations for character sequences, such as external files.</dd> 
<dt> •</dt> 
<dd>The controlled sequences can support operations <i>directly</i> to or from associated sequences.</dd> 
<dt> •</dt> 
<dd>The controlled sequences can impose limitations on how the program can read characters from a sequence, write characters to a sequence, put characters back into an input sequence, or alter the stream position.</dd> 
<dt>2.</dt> 
<dd>Each sequence is characterized by three pointers which, if non-null, all point into the same charT array object. The array object represents, at any moment, a (sub)sequence of characters from the sequence. Operations performed on a sequence alter the values stored in these pointers, perform reads and writes directly to or from associated sequences, and alter <i>the stream position</i> and conversion state as needed to maintain this subsequence relationship. The three pointers are:</dd> 
<dt> •</dt> 
<dd>the <i>beginning pointer</i>, or lowest element address in the array (called <i>xbeg</i> here);</dd> 
<dt> •</dt> 
<dd>the <i>next pointer</i>, or next element address that is a current candidate for reading or writing (called <i>xnext</i> here);</dd> 
<dt> •</dt> 
<dd>the <i>end pointer</i>, or first element address beyond the end of the array (called <i>xend</i> here).</dd> 
<dt>3.</dt> 
<dd>The following semantic constraints shall always apply for any set of three pointers for a sequence, using the pointer names given immediately above:</dd> 
<dt> •</dt> 
<dd>If <i>xnext</i> is not a null pointer, then <i>xbeg</i> and <i>xend</i> shall also be non-null pointers into the same charT array, as described above; otherwise, <i>xbeg</i> and <i>xend</i> shall also be null.</dd> 
<dt> •</dt> 
<dd>If <i>xnext</i> is not a null pointer and <i>xnext</i> &lt; <i>xend</i> for an output sequence, then a <i>write position</i> is available. In this case, <i>*xnext</i> shall be assignable as the next element to write (to put, or to store a character value, into the sequence).</dd> 
<dt> •</dt> 
<dd>If <i>xnext</i> is not a null pointer and <i>xbeg</i> &lt; <i>xnext</i> for an input sequence, then a <i>putback position</i> is available. In this case, <i>xnext</i>[-1] shall have a defined value and is the next (preceding) element to store a character that is put back into the input sequence.</dd> 
<dt> •</dt> 
<dd>If <i>xnext</i> is not a null pointer and <i>xnext&lt;</i> <i>xend</i> for an input sequence, then a <i>read position</i> is available. In this case, <i>*xnext</i> shall have a defined value and is the next element to read (to get, or to obtain a character value, from the sequence).</dd>
</dl> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef <b>basic_streambuf</b>&lt;<b>char_type</b>, <b>traits_type</b>&gt; <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::__streambuf_type</h3>
<p>This is a non-standard type.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef _CharT <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::char_type</h3>
<p>These are standard types. They permit a standardized way of referring to names of (or names dependent on) the template parameters, which are specific to the implementation.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef traits_type::int_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::int_type</h3>
<p>These are standard types. They permit a standardized way of referring to names of (or names dependent on) the template parameters, which are specific to the implementation.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef traits_type::off_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::off_type</h3>
<p>These are standard types. They permit a standardized way of referring to names of (or names dependent on) the template parameters, which are specific to the implementation.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef traits_type::pos_type <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pos_type</h3>
<p>These are standard types. They permit a standardized way of referring to names of (or names dependent on) the template parameters, which are specific to the implementation.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef _Traits <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::traits_type</h3>
<p>These are standard types. They permit a standardized way of referring to names of (or names dependent on) the template parameters, which are specific to the implementation.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::~<b>basic_streambuf</b> () [inline], [virtual]</h3>
<p>Destructor deallocates no buffer space.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::basic_streambuf () [inline], [protected]</h3>
<p>Base constructor. Only called from derived constructors, and sets up all the buffer data to zero, including the pointers described in the basic_streambuf class description. Note that, as a result,</p>
<ul> <li>the class starts with no read nor write positions available,</li> <li>this is not an error</li>
</ul> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b> * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::eback () const [inline], [protected]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_destroy_pback()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::imbue()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::pbackfail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputbackc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sungetc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::underflow()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b> * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::egptr () const [inline], [protected]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_create_pback()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::in_avail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sbumpc()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sgetc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::showmanyc()</b>, <b>std::basic_stringbuf&lt; char &gt;::showmanyc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::underflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::underflow()</b>, <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::underflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b> * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::epptr () const [inline], [protected]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul>
<p>Referenced by <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::gbump (int __n) [inline], [protected]</h3>
<p>Moving the read position.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The delta by which to move.</p>
<p>This just advances the read position without returning any data.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::pbackfail()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sbumpc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputbackc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sungetc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::uflow()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>locale</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::getloc () const [inline]</h3>
<p>Locale access.</p>
<p><b>Returns</b></p>
<p>The current locale in effect.</p>
<p>If pubimbue(loc) has been called, then the most recent loc is returned. Otherwise the global locale in effect at the time of construction is returned.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubimbue()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b> * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::gptr () const [inline], [protected]</h3>
<p>Access to the get area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>eback() returns the beginning pointer for the input sequence</li> <li>gptr() returns the next pointer for the input sequence</li> <li>egptr() returns the end pointer for the input sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_create_pback()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_destroy_pback()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::imbue()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::in_avail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::pbackfail()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sbumpc()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sgetc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::showmanyc()</b>, <b>std::basic_stringbuf&lt; char &gt;::showmanyc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputbackc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sungetc()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::uflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::underflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::underflow()</b>, <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::underflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::imbue (const <b>locale</b> &amp; __loc) [inline], [protected], [virtual]</h3>
<p>Changes translations.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> A new locale.</p>
<p>Translations done during I/O which depend on the current locale are changed by this call. The standard adds, <i>Between invocations of this function a class derived from streambuf can safely cache results of calls to locale functions and to members of facets so obtained.</i></p>

<p><b>Note</b></p>
<p>Base class version does nothing.</p>
<p>Reimplemented in <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; _CharT, std::char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, and <b>std::basic_filebuf&lt; wchar_t &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubimbue()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>streamsize</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::in_avail () [inline]</h3>
<p>Looking ahead into the stream.</p>
<p><b>Returns</b></p>
<p>The number of characters available.</p>
<p>If a read position is available, returns the number of characters available for reading before the buffer must be refilled. Otherwise returns the derived showmanyc().</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::overflow (<b>int_type</b> __c = traits_type::eof()) [inline], [protected], [virtual]</h3>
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
<p>Reimplemented in <b>__gnu_cxx::stdio_sync_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, <b>std::basic_filebuf&lt; wchar_t &gt;</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;</b>, <b>std::basic_stringbuf&lt; char &gt;</b>, <b>std::basic_stringbuf&lt; wchar_t &gt;</b>, and <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputc()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pbackfail (<b>int_type</b> __c = traits_type::eof()) [inline], [protected], [virtual]</h3>
<p>Tries to back up the input sequence.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to be inserted back into the sequence.</p>
<p><b>Returns</b></p>
<p>eof() on failure, <i>some other value</i> on success</p>
<p><b>Postcondition</b></p>
<p>The constraints of gptr(), eback(), and pptr() are the same as for underflow().</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns eof().</p>
<p>Reimplemented in <b>__gnu_cxx::stdio_sync_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, <b>std::basic_filebuf&lt; wchar_t &gt;</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;</b>, <b>std::basic_stringbuf&lt; char &gt;</b>, and <b>std::basic_stringbuf&lt; wchar_t &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputbackc()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sungetc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b> * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pbase () const [inline], [protected]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; char &gt;::str()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::sync()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pbump (int __n) [inline], [protected]</h3>
<p>Moving the write position.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The delta by which to move.</p>
<p>This just advances the write position without returning any data.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b> * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pptr () const [inline], [protected]</h3>
<p>Access to the put area. These functions are only available to other protected functions, including derived classes.</p>

<ul> <li>pbase() returns the beginning pointer for the output sequence</li> <li>pptr() returns the next pointer for the output sequence</li> <li>epptr() returns the end pointer for the output sequence</li>
</ul>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputc()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::sync()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>locale</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubimbue (const <b>locale</b> &amp; __loc) [inline]</h3>
<p>Entry point for imbue().</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The new locale.</p>
<p><b>Returns</b></p>
<p>The previous locale.</p>
<p>Calls the derived imbue(__loc).</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>pos_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubseekoff (<b>off_type</b> __off, <b>ios_base::seekdir</b> __way, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b></b></h3>
<p>Alters the stream position.</p>
<p><b>Parameters</b></p>
<p><i>__off</i> Offset.
<br/>
<i>__way</i> Value for ios_base::seekdir.
<br/>
<i>__mode</i> Value for ios_base::openmode.</p>
<p>Calls virtual seekoff function.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>pos_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubseekpos (<b>pos_type</b> __sp, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b></b></h3>
<p>Alters the stream position.</p>
<p><b>Parameters</b></p>
<p><i>__sp</i> Position
<br/>
<i>__mode</i> Value for ios_base::openmode.</p>
<p>Calls virtual seekpos function.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_streambuf</b> * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubsetbuf (<b>char_type</b> * __s, <b>streamsize</b> __n) [inline]</h3>
<p>Entry points for derived buffer functions. The public versions of pubfoo dispatch to the protected derived foo member functions, passing the arguments (if any) and returning the result unchanged.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::pubsync () [inline]</h3>
<p>Calls virtual sync function.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::sync()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sbumpc () [inline]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>If the input read position is available, returns that character and increments the read pointer, otherwise calls and returns uflow().</p>
<p>Referenced by <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::snextc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>pos_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::seekoff (<b>off_type</b> , <b>ios_base::seekdir</b> , <b>ios_base::openmode</b> = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b>, </b> [protected]<b>, </b> [virtual]<b></b></h3>
<p>Alters the stream positions. Each derived class provides its own appropriate behavior.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns a pos_type that represents an invalid stream position.</p>
<p>Reimplemented in <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, <b>std::basic_filebuf&lt; wchar_t &gt;</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;</b>, <b>std::basic_stringbuf&lt; char &gt;</b>, and <b>std::basic_stringbuf&lt; wchar_t &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekoff()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>pos_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::seekpos (<b>pos_type</b> , <b>ios_base::openmode</b> = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b>, </b> [protected]<b>, </b> [virtual]<b></b></h3>
<p>Alters the stream positions. Each derived class provides its own appropriate behavior.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns a pos_type that represents an invalid stream position.</p>
<p>Reimplemented in <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, <b>std::basic_filebuf&lt; wchar_t &gt;</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;</b>, <b>std::basic_stringbuf&lt; char &gt;</b>, and <b>std::basic_stringbuf&lt; wchar_t &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekpos()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>basic_streambuf</b>&lt; <b>char_type</b>, _Traits &gt; * <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::setbuf (<b>char_type</b> * , <b>streamsize</b> ) [inline], [protected], [virtual]</h3>
<p>Manipulates the buffer. Each derived class provides its own appropriate behavior. See the next-to-last paragraph of https://gcc.gnu.org/onlinedocs/libstdc++/manual/streambufs.html#io.streambuf.buffering for more on this function.</p>

<p><b>Note</b></p>
<p>Base class version does nothing, returns this.</p>
<p>Reimplemented in <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; _CharT, std::char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;</b>, and <b>std::basic_stringbuf&lt; char &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubsetbuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::setg (<b>char_type</b> * __gbeg, <b>char_type</b> * __gnext, <b>char_type</b> * __gend) [inline], [protected]</h3>
<p>Setting the three read area pointers.</p>
<p><b>Parameters</b></p>
<p><i>__gbeg</i> A pointer.
<br/>
<i>__gnext</i> A pointer.
<br/>
<i>__gend</i> A pointer.</p>
<p><b>Postcondition</b></p>
<p><i>__gbeg</i> == eback(), <i>__gnext</i> == gptr(), and <i>__gend</i> == egptr()</p>
<p>Referenced by <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::wbuffer_convert()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_create_pback()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_destroy_pback()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::setp (<b>char_type</b> * __pbeg, <b>char_type</b> * __pend) [inline], [protected]</h3>
<p>Setting the three write area pointers.</p>
<p><b>Parameters</b></p>
<p><i>__pbeg</i> A pointer.
<br/>
<i>__pend</i> A pointer.</p>
<p><b>Postcondition</b></p>
<p><i>__pbeg</i> == pbase(), <i>__pbeg</i> == pptr(), and <i>__pend</i> == epptr()</p>
<p>Referenced by <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::wbuffer_convert()</b>, and <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sgetc () [inline]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>If the input read position is available, returns that character, otherwise calls and returns underflow(). Does not move the read position after fetching the character.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::ignore()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::seekg()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::snextc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>streamsize</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sgetn (<b>char_type</b> * __s, <b>streamsize</b> __n) [inline]</h3>
<p>Entry point for xsgetn.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> A count.</p>
<p>Returns xsgetn(__s,__n). The effect is to fill <i>__s</i>[0] through <i>__s</i>[__n-1] with characters from the input sequence, if possible.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>streamsize</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::showmanyc () [inline], [protected], [virtual]</h3>
<p>Investigating the data available.</p>
<p><b>Returns</b></p>
<p>An estimate of the number of characters available in the input sequence, or -1.</p>
<p><i>If it returns a positive value, then successive calls to </i>underflow()<i> will not return </i>traits::eof()<i> until at least that number of characters have been supplied. If </i>showmanyc()<i> returns -1, then calls to </i>underflow()<i> or </i>uflow()<i> will fail.</i> [27.5.2.4.3]/1</p>

<p><b>Note</b></p>
<p>Base class version does nothing, returns zero.</p>
<p>The standard adds that <i>the intention is not only that the calls [to underflow or uflow] will not return </i>eof()<i> but that they will return immediately.</i></p>

<p>The standard adds that <i>the morphemes of </i>showmanyc<i> are </i><b>es-how-many-see</b><i>, not </i><b>show-manic</b><i>.</i><b></b></p> <p>Reimplemented in <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; _CharT, std::char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, <b>std::basic_filebuf&lt; wchar_t &gt;</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;</b>, <b>std::basic_stringbuf&lt; char &gt;</b>, and <b>std::basic_stringbuf&lt; wchar_t &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::in_avail()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::snextc () [inline]</h3>
<p>Getting the next character.</p>
<p><b>Returns</b></p>
<p>The next character, or eof.</p>
<p>Calls sbumpc(), and if that function returns traits::eof(), so does this function. Otherwise, sgetc().</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::putback()</b>, and <b>std::basic_iostream&lt; char_type, traits_type &gt;::seekg()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sputbackc (<b>char_type</b> __c) [inline]</h3>
<p>Pushing characters back into the input stream.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to push back.</p>
<p><b>Returns</b></p>
<p>The previous character, if possible.</p>
<p>Similar to sungetc(), but <i>__c</i> is pushed onto the stream instead of <i>the previous character.</i> If successful, the next character fetched from the input stream will be <i>__c</i>.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sputc (<b>char_type</b> __c) [inline]</h3>
<p>Entry point for all single-character output functions.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> A character to output.</p>
<p><b>Returns</b></p>
<p><i>__c</i>, if possible.</p>
<p>One of two public output functions.</p>

<p>If a write position is available for the output sequence (i.e., the buffer is not full), stores <i>__c</i> in that position, increments the position, and returns traits::to_int_type(__c). If a write position is not available, returns overflow(__c).</p>
<p>Referenced by <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;::overflow()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>streamsize</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sputn (const <b>char_type</b> * __s, <b>streamsize</b> __n) [inline]</h3>
<p>Entry point for all single-character output functions.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer read area.
<br/>
<i>__n</i> A count.</p>
<p>One of two public output functions.</p>

<p>Returns xsputn(__s,__n). The effect is to write <i>__s</i>[0] through <i>__s</i>[__n-1] to the output sequence, if possible.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sungetc () [inline]</h3>
<p>Moving backwards in the input stream.</p>
<p><b>Returns</b></p>
<p>The previous character, if possible.</p>
<p>If a putback position is available, this function decrements the input pointer and returns that character. Otherwise, calls and returns pbackfail(). The effect is to <i>unget</i> the last character <i>gotten</i>.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual int <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::sync () [inline], [protected], [virtual]</h3>
<p>Synchronizes the buffer arrays with the controlled sequences.</p>
<p><b>Returns</b></p>
<p>-1 on failure.</p>
<p>Each derived class provides its own appropriate behavior, including the definition of <i>failure</i>.</p>
<p><b>Note</b></p>
<p>Base class version does nothing, returns zero.</p>
<p>Reimplemented in <b>__gnu_cxx::stdio_sync_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; _CharT, std::char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, <b>std::basic_filebuf&lt; wchar_t &gt;</b>, and <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubsync()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::uflow () [inline], [protected], [virtual]</h3>
<p>Fetches more data from the controlled sequence.</p>
<p><b>Returns</b></p>
<p>The first character from the <i>pending sequence</i>.</p>
<p>Informally, this function does the same thing as underflow(), and in fact is required to call that function. It also returns the new character, like underflow() does. However, this function also moves the read position forward by one.</p>
<p>Reimplemented in <b>__gnu_cxx::stdio_sync_filebuf&lt; _CharT, _Traits &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sbumpc()</b>, and <b>xsgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; virtual <b>int_type</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::underflow () [inline], [protected], [virtual]</h3>
<p>Fetches more data from the controlled sequence.</p>
<p><b>Returns</b></p>
<p>The first character from the <i>pending sequence</i>.</p>
<p>Informally, this function is called when the input buffer is exhausted (or does not exist, as buffering need not actually be done). If a buffer exists, it is <i>refilled</i>. In either case, the next available character is returned, or traits::eof() to indicate a null pending sequence.</p>

<p>For a formal definition of the pending sequence, see a good text such as Langer &amp; Kreft, or [27.5.2.4.3]/7-14.</p>

<p>A functioning input streambuf can be created by overriding only this function (no buffer area will be used). For an example, see https://gcc.gnu.org/onlinedocs/libstdc++/manual/streambufs.html</p>

<p><b>Note</b></p>
<p>Base class version does nothing, returns eof().</p>
<p>Reimplemented in <b>__gnu_cxx::stdio_sync_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; _CharT, std::char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>, <b>std::basic_filebuf&lt; wchar_t &gt;</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;</b>, <b>std::basic_stringbuf&lt; char &gt;</b>, <b>std::basic_stringbuf&lt; wchar_t &gt;</b>, and <b>std::wbuffer_convert&lt; _Codecvt, _Elem, _Tr &gt;</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sgetc()</b>, and <b>std::basic_streambuf&lt; char_type, traits_type &gt;::uflow()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>streamsize</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::xsgetn (<b>char_type</b> * __s, <b>streamsize</b> __n) [protected], [virtual]</h3>
<p>Multiple character extraction.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> Maximum number of characters to assign.</p>
<p><b>Returns</b></p>
<p>The number of characters assigned.</p>
<p>Fills <i>__s</i>[0] through <i>__s</i>[__n-1] with characters from the input sequence, as if by sbumpc(). Stops when either <i>__n</i> characters have been copied, or when traits::eof() would be copied.</p>

<p>It is expected that derived classes provide a more efficient implementation by overriding this definition.</p>
<p>Reimplemented in <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; _CharT, std::char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, and <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>.</p>
<p>References <b>egptr()</b>, <b>gptr()</b>, <b>std::min()</b>, and <b>uflow()</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sgetn()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>streamsize</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::xsputn (const <b>char_type</b> * __s, <b>streamsize</b> __n) [protected], [virtual]</h3>
<p>Multiple character insertion.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A buffer area.
<br/>
<i>__n</i> Maximum number of characters to write.</p>
<p><b>Returns</b></p>
<p>The number of characters written.</p>
<p>Writes <i>__s</i>[0] through <i>__s</i>[__n-1] to the output sequence, as if by sputc(). Stops when either <i>n</i> characters have been copied, or when sputc() would return traits::eof().</p>

<p>It is expected that derived classes provide a more efficient implementation by overriding this definition.</p>
<p>Reimplemented in <b>std::basic_filebuf&lt; _CharT, _Traits &gt;</b>, <b>std::basic_filebuf&lt; _CharT, encoding_char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; _CharT, std::char_traits&lt; _CharT &gt; &gt;</b>, <b>std::basic_filebuf&lt; char &gt;</b>, and <b>std::basic_filebuf&lt; char_type, traits_type &gt;</b>.</p>
<p>References <b>epptr()</b>, <b>std::min()</b>, <b>overflow()</b>, and <b>pptr()</b>.</p>
<p>Referenced by <b>std::basic_streambuf&lt; char_type, traits_type &gt;::sputn()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>locale</b> <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_buf_locale [protected]</h3>
<p>Current locale setting.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::basic_filebuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b>* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_in_beg [protected]</h3>
<p>Start of get area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b>* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_in_cur [protected]</h3>
<p>Current read area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b>* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_in_end [protected]</h3>
<p>End of get area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b>* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_out_beg [protected]</h3>
<p>Start of put area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b>* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_out_cur [protected]</h3>
<p>Current put area.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b>* <b>std::basic_streambuf</b>&lt; _CharT, _Traits &gt;::_M_out_end [protected]</h3>
<p>End of put area.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
