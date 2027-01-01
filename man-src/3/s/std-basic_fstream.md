---
title: "std::basic_fstream(3)"
name: "std-basic_fstream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-basic_fstream/"
description: "std::basic_fstream< _CharT, _Traits > – Controlling input and output for files."
---

<p>std::basic_fstream&lt; _CharT, _Traits &gt; – Controlling input and output for files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fstream&gt;</code></pre><p>Inherits std::basic_iostream&lt; _CharT, _Traits &gt;.</p><h3>Public Types</h3><pre><code>typedef ctype&lt; _CharT &gt; __ctype_type
typedef ctype&lt; _CharT &gt; __ctype_type
typedef basic_filebuf&lt; char_type, traits_type &gt; __filebuf_type
typedef basic_ios&lt; char_type, traits_type &gt; __ios_type
typedef basic_iostream&lt; char_type, traits_type &gt; __iostream_type
typedef basic_istream&lt; _CharT, _Traits &gt; __istream_type
typedef num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt; __num_get_type
typedef num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt; __num_put_type
typedef basic_ostream&lt; _CharT, _Traits &gt; __ostream_type
typedef basic_streambuf&lt; _CharT, _Traits &gt; __streambuf_type
typedef basic_streambuf&lt; _CharT, _Traits &gt; __streambuf_type
typedef _CharT char_type
enum event { erase_event, imbue_event, copyfmt_event }
The set of events that may be passed to an event callback. typedef void(* event_callback) (event __e, ios_base &amp;__b, int __i)
The type of an event callback function. typedef _Ios_Fmtflags fmtflags
This is a bitmask type. typedef traits_type::int_type int_type
typedef _Ios_Iostate iostate
This is a bitmask type. typedef traits_type::off_type off_type
typedef _Ios_Openmode openmode
This is a bitmask type. typedef traits_type::pos_type pos_type
typedef _Ios_Seekdir seekdir
This is an enumerated type. typedef _Traits traits_type</code></pre><h3>Public Member Functions</h3><p>basic_fstream () Default constructor. basic_fstream (basic_fstream &amp;&amp;__rhs) template&lt;typename _Path, typename _Require = _If_fs_path&lt;_Path&gt;&gt; basic_fstream (const _Path &amp;__s, ios_base::openmode __mode=ios_base::in|ios_base::out) Create an input/output file stream. basic_fstream (const basic_fstream &amp;)=delete basic_fstream (const char *__s, ios_base::openmode __mode=ios_base::in|ios_base::out) Create an input/output file stream. basic_fstream (const std::string &amp;__s, ios_base::openmode __mode=ios_base::in|ios_base::out) Create an input/output file stream. ~basic_fstream () The destructor does nothing. template&lt;typename _ValueT&gt; basic_istream&lt; _CharT, _Traits &gt; &amp; _M_extract (_ValueT &amp;__v) const locale &amp; _M_getloc () const Locale access. template&lt;typename _ValueT&gt; basic_ostream&lt; _CharT, _Traits &gt; &amp; _M_insert (_ValueT __v) void _M_setstate (iostate __state) bool bad () const Fast error checking. void clear (iostate __state=goodbit) [Re]sets the error state. void close () Close the file. basic_ios &amp; copyfmt (const basic_ios &amp;__rhs) Copies fields of __rhs into this. bool eof () const Fast error checking. iostate exceptions () const Throwing exceptions on errors. void exceptions (iostate __except) Throwing exceptions on errors. bool fail () const Fast error checking. char_type fill () const Retrieves the empty character. char_type fill (char_type __ch) Sets a new empty character. fmtflags flags () const Access to format flags. fmtflags flags (fmtflags __fmtfl) Setting new format flags all at once. __ostream_type &amp; flush () Synchronizing the stream buffer. streamsize gcount () const Character counting. basic_istream&lt; wchar_t &gt; &amp; getline (char_type *__s, streamsize __n, char_type __delim) basic_istream&lt; char &gt; &amp; getline (char_type *__s, streamsize __n, char_type __delim) Explicit specialization declarations, defined in src/istream.cc. locale getloc () const Locale access. bool good () const Fast error checking. basic_istream&lt; wchar_t &gt; &amp; ignore (streamsize __n) basic_istream&lt; char &gt; &amp; ignore (streamsize __n) basic_istream&lt; wchar_t &gt; &amp; ignore (streamsize __n, int_type __delim) basic_istream&lt; char &gt; &amp; ignore (streamsize __n, int_type __delim) locale imbue (const locale &amp;__loc) Moves to a new locale. bool is_open () Wrapper to test for an open file. bool is_open () const long &amp; iword (int __ix) Access to integer array. char narrow (char_type __c, char __dfault) const Squeezes characters. template&lt;typename _Path&gt; _If_fs_path&lt; _Path, void &gt; open (const _Path &amp;__s, ios_base::openmode __mode=ios_base::in|ios_base::out) Opens an external file. void open (const char *__s, ios_base::openmode __mode=ios_base::in|ios_base::out) Opens an external file. void open (const std::string &amp;__s, ios_base::openmode __mode=ios_base::in|ios_base::out) Opens an external file. __ostream_type &amp; operator&lt;&lt; (__streambuf_type *__sb) Extracting from another streambuf. __ostream_type &amp; operator&lt;&lt; (const void *__p) Pointer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (nullptr_t) basic_fstream &amp; operator= (basic_fstream &amp;&amp;__rhs) basic_fstream &amp; operator= (const basic_fstream &amp;)=delete __istream_type &amp; operator&gt;&gt; (__streambuf_type *__sb) Extracting into another streambuf. __istream_type &amp; operator&gt;&gt; (void *&amp;__p) Basic arithmetic extractors. streamsize precision () const Flags access. streamsize precision (streamsize __prec) Changing flags. void *&amp; pword (int __ix) Access to void pointer array. __filebuf_type * rdbuf () const Accessing the underlying buffer. basic_streambuf&lt; _CharT, _Traits &gt; * rdbuf (basic_streambuf&lt; _CharT, _Traits &gt; *__sb) Changing the underlying buffer. iostate rdstate () const Returns the error state of the stream buffer. void register_callback (event_callback __fn, int __index) Add the callback __fn with parameter __index. __ostream_type &amp; seekp (off_type, ios_base::seekdir) Changing the current write position. __ostream_type &amp; seekp (pos_type) Changing the current write position. fmtflags setf (fmtflags __fmtfl) Setting new format flags. fmtflags setf (fmtflags __fmtfl, fmtflags __mask) Setting new format flags. void setstate (iostate __state) Sets additional flags in the error state. void swap (basic_fstream &amp;__rhs) pos_type tellp () Getting the current write position. basic_ostream&lt; _CharT, _Traits &gt; * tie () const Fetches the current tied stream. basic_ostream&lt; _CharT, _Traits &gt; * tie (basic_ostream&lt; _CharT, _Traits &gt; *__tiestr) Ties this stream to an output stream. void unsetf (fmtflags __mask) Clearing format flags. char_type widen (char __c) const Widens characters. streamsize width () const Flags access. streamsize width (streamsize __wide) Changing flags.</p><p>__istream_type &amp; operator&gt;&gt; (__istream_type &amp;(*__pf)(__istream_type &amp;)) Interface for manipulators. __istream_type &amp; operator&gt;&gt; (__ios_type &amp;(*__pf)(__ios_type &amp;)) Interface for manipulators. __istream_type &amp; operator&gt;&gt; (ios_base &amp;(*__pf)(ios_base &amp;)) Interface for manipulators.</p><p>Extractors All the operator&gt;&gt; functions (aka formatted input functions) have some common behavior. Each starts by constructing a temporary object of type std::basic_istream::sentry with the second argument (noskipws) set to false. This has several effects, concluding with the setting of a status flag; see the sentry documentation for more.</p><p>If the sentry status is good, the function tries to extract whatever data is appropriate for the type of the argument.</p><p>If an exception is thrown during extraction, ios_base::badbit will be turned on in the stream's error state (without causing an ios_base::failure to be thrown) and the original exception will be rethrown if badbit is set in the exceptions mask.</p><p>__istream_type &amp; operator&gt;&gt; (bool &amp;__n) Integer arithmetic extractors. __istream_type &amp; operator&gt;&gt; (short &amp;__n) Integer arithmetic extractors. __istream_type &amp; operator&gt;&gt; (unsigned short &amp;__n) Integer arithmetic extractors. __istream_type &amp; operator&gt;&gt; (int &amp;__n) Integer arithmetic extractors. __istream_type &amp; operator&gt;&gt; (unsigned int &amp;__n) Integer arithmetic extractors. __istream_type &amp; operator&gt;&gt; (long &amp;__n) Integer arithmetic extractors. __istream_type &amp; operator&gt;&gt; (unsigned long &amp;__n) Integer arithmetic extractors. __istream_type &amp; operator&gt;&gt; (long long &amp;__n) Integer arithmetic extractors. __istream_type &amp; operator&gt;&gt; (unsigned long long &amp;__n) Integer arithmetic extractors.</p><p>__istream_type &amp; operator&gt;&gt; (float &amp;__f) Floating point arithmetic extractors. __istream_type &amp; operator&gt;&gt; (double &amp;__f) Floating point arithmetic extractors. __istream_type &amp; operator&gt;&gt; (long double &amp;__f) Floating point arithmetic extractors.</p><p>Unformatted Input Functions All the unformatted input functions have some common behavior. Each starts by constructing a temporary object of type std::basic_istream::sentry with the second argument (noskipws) set to true. This has several effects, concluding with the setting of a status flag; see the sentry documentation for more.</p><p>If the sentry status is good, the function tries to extract whatever data is appropriate for the type of the argument.</p><p>The number of characters extracted is stored for later retrieval by gcount().</p><p>If an exception is thrown during extraction, ios_base::badbit will be turned on in the stream's error state (without causing an ios_base::failure to be thrown) and the original exception will be rethrown if badbit is set in the exceptions mask.</p><p>int_type get () Simple extraction. __istream_type &amp; get (char_type &amp;__c) Simple extraction. __istream_type &amp; get (char_type *__s, streamsize __n, char_type __delim) Simple multiple-character extraction. __istream_type &amp; get (char_type *__s, streamsize __n) Simple multiple-character extraction. __istream_type &amp; get (__streambuf_type &amp;__sb, char_type __delim) Extraction into another streambuf. __istream_type &amp; get (__streambuf_type &amp;__sb) Extraction into another streambuf. __istream_type &amp; getline (char_type *__s, streamsize __n, char_type __delim) String extraction. __istream_type &amp; getline (char_type *__s, streamsize __n) String extraction. __istream_type &amp; ignore (streamsize __n, int_type __delim) Discarding characters. __istream_type &amp; ignore (streamsize __n) Simple extraction. __istream_type &amp; ignore () Simple extraction. int_type peek () Looking ahead in the stream. __istream_type &amp; read (char_type *__s, streamsize __n) Extraction without delimiters. streamsize readsome (char_type *__s, streamsize __n) Extraction until the buffer is exhausted, but no more. __istream_type &amp; putback (char_type __c) Unextracting a single character. __istream_type &amp; unget () Unextracting the previous character. int sync () Synchronizing the stream buffer. pos_type tellg () Getting the current read position. __istream_type &amp; seekg (pos_type) Changing the current read position. __istream_type &amp; seekg (off_type, ios_base::seekdir) Changing the current read position.</p><p>operator bool () const The quick-and-easy status check. bool operator! () const The quick-and-easy status check.</p><p>__ostream_type &amp; operator&lt;&lt; (__ostream_type &amp;(*__pf)(__ostream_type &amp;)) Interface for manipulators. __ostream_type &amp; operator&lt;&lt; (__ios_type &amp;(*__pf)(__ios_type &amp;)) Interface for manipulators. __ostream_type &amp; operator&lt;&lt; (ios_base &amp;(*__pf)(ios_base &amp;)) Interface for manipulators.</p><p>Inserters All the operator&lt;&lt; functions (aka formatted output functions) have some common behavior. Each starts by constructing a temporary object of type std::basic_ostream::sentry. This can have several effects, concluding with the setting of a status flag; see the sentry documentation for more.</p><p>If the sentry status is good, the function tries to generate whatever data is appropriate for the type of the argument.</p><p>If an exception is thrown during insertion, ios_base::badbit will be turned on in the stream's error state without causing an ios_base::failure to be thrown. The original exception will then be rethrown.</p><p>__ostream_type &amp; operator&lt;&lt; (long __n) Integer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (unsigned long __n) Integer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (bool __n) Integer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (short __n) Integer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (unsigned short __n) Integer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (int __n) Integer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (unsigned int __n) Integer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (long long __n) Integer arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (unsigned long long __n) Integer arithmetic inserters.</p><p>__ostream_type &amp; operator&lt;&lt; (double __f) Floating point arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (float __f) Floating point arithmetic inserters. __ostream_type &amp; operator&lt;&lt; (long double __f) Floating point arithmetic inserters.</p><p>Unformatted Output Functions All the unformatted output functions have some common behavior. Each starts by constructing a temporary object of type std::basic_ostream::sentry. This has several effects, concluding with the setting of a status flag; see the sentry documentation for more.</p><p>If the sentry status is good, the function tries to generate whatever data is appropriate for the type of the argument.</p><p>If an exception is thrown during insertion, ios_base::badbit will be turned on in the stream's error state. If badbit is on in the stream's exceptions mask, the exception will be rethrown without completing its actions.</p><p>__ostream_type &amp; put (char_type __c) Simple insertion. void _M_write (const char_type *__s, streamsize __n) Core write functionality, without sentry. __ostream_type &amp; write (const char_type *__s, streamsize __n) Character string insertion.</p><h3>Static Public Member Functions</h3><p>static bool sync_with_stdio (bool __sync=true) Interaction with the standard C I/O objects. static int xalloc () throw () Access to unique indices.</p><h3>Static Public Attributes</h3><p>static const fmtflags adjustfield A mask of left|right|internal. Useful for the 2-arg form of setf. static const openmode app Seek to end before each write. static const openmode ate Open and seek to end immediately after opening. static const iostate badbit Indicates a loss of integrity in an input or output sequence (such as an irrecoverable read error from a file). static const fmtflags basefield A mask of dec|oct|hex. Useful for the 2-arg form of setf. static const seekdir beg Request a seek relative to the beginning of the stream. static const openmode binary Perform input and output in binary mode (as opposed to text mode). This is probably not what you think it is; see https://gcc.gnu.org/onlinedocs/libstdc++/manual/fstreams.html#std.io.filestreams.binary. static const fmtflags boolalpha Insert/extract bool in alphabetic rather than numeric format. static const seekdir cur Request a seek relative to the current position within the sequence. static const fmtflags dec Converts integer input or generates integer output in decimal base. static const seekdir end Request a seek relative to the current end of the sequence. static const iostate eofbit Indicates that an input operation reached the end of an input sequence. static const iostate failbit Indicates that an input operation failed to read the expected characters, or that an output operation failed to generate the desired characters. static const fmtflags fixed Generate floating-point output in fixed-point notation. static const fmtflags floatfield A mask of scientific|fixed. Useful for the 2-arg form of setf. static const iostate goodbit Indicates all is well. static const fmtflags hex Converts integer input or generates integer output in hexadecimal base. static const openmode in Open for input. Default for ifstream and fstream. static const fmtflags internal Adds fill characters at a designated internal point in certain generated output, or identical to right if no such point is designated. static const fmtflags left Adds fill characters on the right (final positions) of certain generated output. (I.e., the thing you print is flush left.). static const fmtflags oct Converts integer input or generates integer output in octal base. static const openmode out Open for output. Default for ofstream and fstream. static const fmtflags right Adds fill characters on the left (initial positions) of certain generated output. (I.e., the thing you print is flush right.). static const fmtflags scientific Generates floating-point output in scientific notation. static const fmtflags showbase Generates a prefix indicating the numeric base of generated integer output. static const fmtflags showpoint Generates a decimal-point character unconditionally in generated floating-point output. static const fmtflags showpos Generates a + sign in non-negative generated numeric output. static const fmtflags skipws Skips leading white space before certain input operations. static const openmode trunc Truncate an existing stream when opening. Default for ofstream. static const fmtflags unitbuf Flushes output after each output operation. static const fmtflags uppercase Replaces certain lowercase letters with their uppercase equivalents in generated output.</p><h3>Protected Types</h3><p>enum { _S_local_word_size }</p><h3>Protected Member Functions</h3><pre><code>void _M_cache_locale (const locale &amp;__loc)
void _M_call_callbacks (event __ev) throw ()
void _M_dispose_callbacks (void) throw ()
template&lt;typename _ValueT&gt; __istream_type &amp; _M_extract (_ValueT &amp;__v)
_Words &amp; _M_grow_words (int __index, bool __iword)
void _M_init () throw ()
template&lt;typename _ValueT&gt; __ostream_type &amp; _M_insert (_ValueT __v)
void _M_move (ios_base &amp;) noexcept
void _M_swap (ios_base &amp;__rhs) noexcept
void init (basic_streambuf&lt; _CharT, _Traits &gt; *__sb)
All setup is performed here. void move (basic_ios &amp;&amp;__rhs)
void move (basic_ios &amp;__rhs)
void set_rdbuf (basic_streambuf&lt; _CharT, _Traits &gt; *__sb)
void swap (basic_ios &amp;__rhs) noexcept
void swap (basic_iostream &amp;__rhs)
void swap (basic_istream &amp;__rhs)
void swap (basic_ostream &amp;__rhs)</code></pre><h3>Protected Attributes</h3><p>_Callback_list * _M_callbacks const __ctype_type * _M_ctype iostate _M_exception char_type _M_fill bool _M_fill_init fmtflags _M_flags streamsize _M_gcount locale _M_ios_locale _Words _M_local_word [_S_local_word_size] const __num_get_type * _M_num_get const __num_put_type * _M_num_put streamsize _M_precision basic_streambuf&lt; _CharT, _Traits &gt; * _M_streambuf iostate _M_streambuf_state basic_ostream&lt; _CharT, _Traits &gt; * _M_tie streamsize _M_width _Words * _M_word int _M_word_size _Words _M_word_zero</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits&gt;</h3>
<p>class std::basic_fstream&lt; _CharT, _Traits &gt;&quot;Controlling input and output for files.</p>

<p><b>Template Parameters</b></p>
<p><i>_CharT</i> Type of character stream.
<br/>
<i>_Traits</i> Traits for character type, defaults to char_traits&lt;_CharT&gt;.</p>
<p>This class supports reading from and writing to named files, using the inherited functions from std::basic_iostream. To control the associated sequence, an instance of std::basic_filebuf is used, which this page refers to as sb.</p> <h2>Member Typedef Documentation</h2> <h3>typedef void(* std::ios_base::event_callback) (<b>event</b> __e, <b>ios_base</b> &amp;__b, int __i) [inherited]</h3>
<p>The type of an event callback function.</p>
<p><b>Parameters</b></p>
<p><i>__e</i> One of the members of the event enum.
<br/>
<i>__b</i> Reference to the ios_base object.
<br/>
<i>__i</i> The integer provided when the callback was registered.</p>
<p>Event callbacks are user defined functions that get called during several ios_base and basic_ios functions, specifically imbue(), copyfmt(), and ~ios().</p> <h3>typedef _Ios_Fmtflags std::ios_base::fmtflags [inherited]</h3>
<p>This is a bitmask type. <i>_Ios_Fmtflags</i> is<i> implementation-defined, but it is valid to perform bitwise operations on these values and expect the Right Thing to happen. Defined objects of type fmtflags are:</i></p>
<ul> <li>boolalpha</li> <li>dec</li> <li>fixed</li> <li>hex</li> <li>internal</li> <li>left</li> <li>oct</li> <li>right</li> <li>scientific</li> <li>showbase</li> <li>showpoint</li> <li>showpos</li> <li>skipws</li> <li>unitbuf</li> <li>uppercase</li> <li>adjustfield</li> <li>basefield</li> <li>floatfield</li>
</ul> <h3>typedef _Ios_Iostate std::ios_base::iostate [inherited]</h3>
<p>This is a bitmask type. <i>_Ios_Iostate</i> is<i> implementation-defined, but it is valid to perform bitwise operations on these values and expect the Right Thing to happen. Defined objects of type iostate are:</i></p>
<ul> <li>badbit</li> <li>eofbit</li> <li>failbit</li> <li>goodbit</li>
</ul> <h3>typedef _Ios_Openmode std::ios_base::openmode [inherited]</h3>
<p>This is a bitmask type. <i>_Ios_Openmode</i> is<i> implementation-defined, but it is valid to perform bitwise operations on these values and expect the Right Thing to happen. Defined objects of type openmode are:</i></p>
<ul> <li>app</li> <li>ate</li> <li>binary</li> <li>in</li> <li>out</li> <li>trunc</li>
</ul> <h3>typedef _Ios_Seekdir std::ios_base::seekdir [inherited]</h3>
<p>This is an enumerated type. <i>_Ios_Seekdir</i> is<i> implementation-defined. Defined values of type seekdir are:</i></p>
<ul> <li>beg</li> <li>cur, equivalent to SEEK_CUR in the C standard library.</li> <li>end, equivalent to SEEK_END in the C standard library.</li>
</ul> <h2>Member Enumeration Documentation</h2> <h3>enum <b>std::ios_base::event</b> [inherited]</h3>
<p>The set of events that may be passed to an event callback. erase_event is used during ~ios() and copyfmt(). imbue_event is used during imbue(). copyfmt_event is used during copyfmt().</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::basic_fstream () [inline]</h3>
<p>Default constructor. Initializes sb using its default constructor, and passes &amp;sb to the base class initializer. Does not open any files (you haven't given it a filename to open).</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::basic_fstream (const char * __s, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Create an input/output file stream.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Null terminated string specifying the filename.
<br/>
<i>__mode</i> Open file in specified mode (see std::ios_base).</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::basic_fstream (const <b>std::string</b> &amp; __s, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Create an input/output file stream.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Null terminated string specifying the filename.
<br/>
<i>__mode</i> Open file in specified mode (see std::ios_base).</p> <h3>template&lt;typename _CharT, typename _Traits&gt; template&lt;typename _Path, typename _Require = _If_fs_path&lt;_Path&gt;&gt; <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::basic_fstream (const _Path &amp; __s, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b></b></h3>
<p>Create an input/output file stream.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> filesystem::path specifying the filename.
<br/>
<i>__mode</i> Open file in specified mode (see std::ios_base).</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::~<b>basic_fstream</b> () [inline]</h3>
<p>The destructor does nothing. The file is closed by the filebuf object, not the formatting stream.</p> <h2>Member Function Documentation</h2> <h3>const <b>locale</b> &amp; std::ios_base::_M_getloc () const [inline], [inherited]</h3>
<p>Locale access.</p>
<p><b>Returns</b></p>
<p>A reference to the current locale.</p>
<p>Like getloc above, but returns a reference instead of generating a copy.</p>
<p>Referenced by <b>std::money_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_date()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_monthname()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_time()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_weekday()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::time_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, and <b>std::time_put&lt; _CharT, _OutIter &gt;::put()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::_M_write (const char_type * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>Core write functionality, without sentry.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The array to insert.
<br/>
<i>__n</i> Maximum number of characters to insert.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::bad () const [inline], [inherited]</h3>
<p>Fast error checking.</p>
<p><b>Returns</b></p>
<p>True if the badbit is set.</p>
<p>Note that other iostate flags may also be set.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::clear (<b>iostate</b> __state = <b>goodbit</b><b>)</b> [inherited]<b></b></h3>
<p>[Re]sets the error state.</p>
<p><b>Parameters</b></p>
<p><i>__state</i> The new state flag(s) to set.</p>
<p>See std::ios_base::iostate for the possible bit values. Most users will not need to pass an argument.</p>
<p>References <b>std::ios_base::badbit</b>, <b>exceptions()</b>, <b>rdbuf()</b>, and <b>rdstate()</b>.</p>
<p>Referenced by <b>std::basic_ios&lt; char_type, traits_type &gt;::exceptions()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::__detail::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>rdbuf()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ios&lt; char_type, traits_type &gt;::setstate()</b>, and <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::close () [inline]</h3>
<p>Close the file. Calls std::basic_filebuf::close(). If that function fails, failbit is set in the stream's error state.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ios</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::copyfmt (const <b>basic_ios</b>&lt; _CharT, _Traits &gt; &amp; __rhs) [inherited]</h3>
<p>Copies fields of __rhs into this.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> The source values for the copies.</p>
<p><b>Returns</b></p>
<p>Reference to this object.</p>
<p>All fields of __rhs are copied into this object except that rdbuf() and rdstate() remain unchanged. All values in the pword and iword arrays are copied. Before copying, each callback is invoked with erase_event. After copying, each (new) callback is invoked with copyfmt_event. The final step is to copy exceptions().</p>
<p>References <b>basic_ios()</b>, <b>exceptions()</b>, <b>fill()</b>, <b>std::ios_base::flags()</b>, <b>std::ios_base::getloc()</b>, <b>std::ios_base::precision()</b>, <b>tie()</b>, <b>std::tie()</b>, and <b>std::ios_base::width()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::eof () const [inline], [inherited]</h3>
<p>Fast error checking.</p>
<p><b>Returns</b></p>
<p>True if the eofbit is set.</p>
<p>Note that other iostate flags may also be set.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>iostate</b> <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::exceptions () const [inline], [inherited]</h3>
<p>Throwing exceptions on errors.</p>
<p><b>Returns</b></p>
<p>The current exceptions mask.</p>
<p>This changes nothing in the stream. See the one-argument version of exceptions(iostate) for the meaning of the return value.</p>
<p>Referenced by <b>clear()</b>, and <b>copyfmt()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::exceptions (<b>iostate</b> __except) [inline], [inherited]</h3>
<p>Throwing exceptions on errors.</p>
<p><b>Parameters</b></p>
<p><i>__except</i> The new exceptions mask.</p>
<p>By default, error flags are set silently. You can set an exceptions mask for each stream; if a bit in the mask becomes set in the error flags, then an exception of type std::ios_base::failure is thrown.</p>

<p>If the error flag is already set when the exceptions mask is added, the exception is immediately thrown. Try running the following under GCC 3.1 or later:</p>

<pre>#include &lt;iostream&gt;
#include &lt;fstream&gt;
#include &lt;exception&gt;
int main()
{
    std::set_terminate (__gnu_cxx::__verbose_terminate_handler);
    std::ifstream f (&quot;/etc/motd&quot;);
    std::cerr &lt;&lt; &quot;Setting badbit\n&quot;;
    f.setstate (std::ios_base::badbit);
    std::cerr &lt;&lt; &quot;Setting exception mask\n&quot;;
    f.exceptions (std::ios_base::badbit);
}
</pre> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::fail () const [inline], [inherited]</h3>
<p>Fast error checking.</p>
<p><b>Returns</b></p>
<p>True if either the badbit or the failbit is set.</p>
<p>Checking the badbit in fail() is historical practice. Note that other iostate flags may also be set.</p>
<p>Referenced by <b>std::basic_ios&lt; char_type, traits_type &gt;::operator bool()</b>, <b>std::basic_ios&lt; char_type, traits_type &gt;::operator!()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::tellg()</b>, and <b>std::basic_ostream&lt; _CharT, _Traits &gt;::tellp()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::fill () const [inline], [inherited]</h3>
<p>Retrieves the <i>empty</i> character.</p>
<p><b>Returns</b></p>
<p>The current fill character.</p>
<p>It defaults to a space (' ') in the current locale.</p>
<p>Referenced by <b>copyfmt()</b>, and <b>std::basic_ios&lt; char_type, traits_type &gt;::fill()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::fill (<b>char_type</b> __ch) [inline], [inherited]</h3>
<p>Sets a new <i>empty</i> character.</p>
<p><b>Parameters</b></p>
<p><i>__ch</i> The new character.</p>
<p><b>Returns</b></p>
<p>The previous fill character.</p>
<p>The fill character is used to fill out space when P+ characters have been requested (e.g., via setw), Q characters are actually used, and Q&lt;P. It defaults to a space (' ') in the current locale.</p> <h3><b>fmtflags</b> std::ios_base::flags () const [inline], [inherited]</h3>
<p>Access to format flags.</p>
<p><b>Returns</b></p>
<p>The format control flags for both input and output.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::copyfmt()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::__detail::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, and <b>std::operator&gt;&gt;()</b>.</p> <h3><b>fmtflags</b> std::ios_base::flags (<b>fmtflags</b> __fmtfl) [inline], [inherited]</h3>
<p>Setting new format flags all at once.</p>
<p><b>Parameters</b></p>
<p><i>__fmtfl</i> The new flags to set.</p>
<p><b>Returns</b></p>
<p>The previous format control flags.</p>
<p>This function overwrites all the format flags with <i>__fmtfl</i>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::flush () [inherited]</h3>
<p>Synchronizing the stream buffer.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>If rdbuf() is a null pointer, changes nothing.</p>

<p>Otherwise, calls rdbuf()-&gt;pubsync(), and if that returns -1, sets badbit.</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p>
<p>Referenced by <b>std::flush()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>streamsize</b> <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::gcount () const [inline], [inherited]</h3>
<p>Character counting.</p>
<p><b>Returns</b></p>
<p>The number of characters extracted by the previous unformatted input function dispatched for this stream.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt;::int_type <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::get (void ) [inherited]</h3>
<p>Simple extraction.</p>
<p><b>Returns</b></p>
<p>A character, or eof().</p>
<p>Tries to extract a character. If none are available, sets failbit and returns traits::eof().</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::goodbit</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>.</p>
<p>Referenced by <b>std::basic_istream&lt; char_type, traits_type &gt;::get()</b>, and <b>std::basic_istream&lt; char_type, traits_type &gt;::get()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::get (__streambuf_type &amp; __sb) [inline], [inherited]</h3>
<p>Extraction into another streambuf.</p>
<p><b>Parameters</b></p>
<p><i>__sb</i> A streambuf in which to store data.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Returns get(__sb,widen('\n')).</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::get (__streambuf_type &amp; __sb, char_type __delim) [inherited]</h3>
<p>Extraction into another streambuf.</p>
<p><b>Parameters</b></p>
<p><i>__sb</i> A streambuf in which to store data.
<br/>
<i>__delim</i> A &quot;stop&quot; character.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Characters are extracted and inserted into <i>__sb</i> until one of the following happens:</p>

<ul> <li>the input sequence reaches EOF</li> <li>insertion into the output buffer fails (in this case, the character that would have been inserted is not extracted)</li> <li>the next character equals <i>__delim</i> (in this case, the character is not extracted)</li> <li>an exception occurs (and in this case is caught)</li>
</ul>
<p>If no characters are stored, failbit is set in the stream's error state.</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::sgetc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::get (char_type &amp; __c) [inherited]</h3>
<p>Simple extraction.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character in which to store data.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Tries to extract a character and store it in <i>__c</i>. If none are available, sets failbit and returns traits::eof().</p>

<p><b>Note</b></p>
<p>This function is not overloaded on signed char and unsigned char.</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::badbit</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::goodbit</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::get (char_type * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>Simple multiple-character extraction.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Pointer to an array.
<br/>
<i>__n</i> Maximum number of characters to store in <i>s</i>.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Returns get(__s,__n,widen('\n')).</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::get (char_type * __s, <b>streamsize</b> __n, char_type __delim) [inherited]</h3>
<p>Simple multiple-character extraction.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Pointer to an array.
<br/>
<i>__n</i> Maximum number of characters to store in <i>__s</i>.
<br/>
<i>__delim</i> A &quot;stop&quot; character.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Characters are extracted and stored into <i>__s</i> until one of the following happens:</p>

<ul> <li>__n-1 characters are stored</li> <li>the input sequence reaches EOF</li> <li>the next character equals <i>__delim</i>, in which case the character is not extracted</li>
</ul>
<p>If no characters are stored, failbit is set in the stream's error state.</p>

<p>In any case, a null character is stored into the next location in the array.</p>

<p><b>Note</b></p>
<p>This function is not overloaded on signed char and unsigned char.</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::sgetc()</b>, and <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::snextc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::getline (char_type * __s, <b>streamsize</b> __n) [inline], [inherited]</h3>
<p>String extraction.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A character array in which to store the data.
<br/>
<i>__n</i> Maximum number of characters to extract.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Returns getline(__s,__n,widen('\n')).</p> <h3><b>basic_istream</b>&lt; char &gt; &amp; <b>std::basic_istream</b>&lt; char &gt;::getline (char_type * __s, <b>streamsize</b> __n, char_type __delim) [inherited]</h3>
<p>Explicit specialization declarations, defined in src/istream.cc.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::getline (char_type * __s, <b>streamsize</b> __n, char_type __delim) [inherited]</h3>
<p>String extraction.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A character array in which to store the data.
<br/>
<i>__n</i> Maximum number of characters to extract.
<br/>
<i>__delim</i> A &quot;stop&quot; character.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Extracts and stores characters into <i>__s</i> until one of the following happens. Note that these criteria are required to be tested in the order listed here, to allow an input line to exactly fill the <i>__s</i> array without setting failbit.</p>

<dl> 
<dt>1.</dt> 
<dd>the input sequence reaches end-of-file, in which case eofbit is set in the stream error state</dd> 
<dt>2.</dt> 
<dd>the next character equals __delim, in which case the character is extracted (and therefore counted in gcount()) but not stored</dd> 
<dt>3.</dt> 
<dd>__n-1 characters are stored, in which case failbit is set in the stream error state</dd>
</dl>
<p>If no characters are extracted, failbit is set. (An empty line of input should therefore not cause failbit to be set.)</p>

<p>In any case, a null character is stored in the next location in the array.</p>
<p>Referenced by <b>std::basic_istream&lt; char_type, traits_type &gt;::getline()</b>.</p> <h3><b>locale</b> std::ios_base::getloc () const [inline], [inherited]</h3>
<p>Locale access.</p>
<p><b>Returns</b></p>
<p>A copy of the current locale.</p>
<p>If imbue(loc) has previously been called, then this function returns loc. Otherwise, it returns a copy of std::locale(), the global C++ locale.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::copyfmt()</b>, <b>std::money_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::imbue()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, and <b>std::ws()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::good () const [inline], [inherited]</h3>
<p>Fast error checking.</p>
<p><b>Returns</b></p>
<p>True if no error flags are set.</p>
<p>A wrapper around rdstate.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::sentry::sentry()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::sentry()</b>, and <b>std::__detail::operator&gt;&gt;()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::ignore (void ) [inherited]</h3>
<p>Simple extraction.</p>
<p><b>Returns</b></p>
<p>A character, or eof().</p>
<p>Tries to extract a character. If none are available, sets failbit and returns traits::eof().</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::goodbit</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::ignore (<b>streamsize</b> __n) [inherited]</h3>
<p>Simple extraction.</p>
<p><b>Returns</b></p>
<p>A character, or eof().</p>
<p>Tries to extract a character. If none are available, sets failbit and returns traits::eof().</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::sgetc()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::ignore (<b>streamsize</b> __n, int_type __delim) [inherited]</h3>
<p>Discarding characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of characters to discard.
<br/>
<i>__delim</i> A &quot;stop&quot; character.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Extracts characters and throws them away until one of the following happens:</p>
<ul> <li>if <i>__n</i> != std::numeric_limits&lt;int&gt;::max(), <i>__n</i> characters are extracted</li> <li>the input sequence reaches end-of-file</li> <li>the next character equals <i>__delim</i> (in this case, the character is extracted); note that this condition will never occur if <i>__delim</i> equals traits::eof().</li>
</ul>
<p>NB: Provide three overloads, instead of the single function (with defaults) mandated by the Standard: this leads to a better performing implementation, while still conforming to the Standard.</p>
<p>References <b>_M_gcount</b>, and <b>std::ios_base::goodbit</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>locale</b> <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::imbue (const <b>locale</b> &amp; __loc) [inherited]</h3>
<p>Moves to a new locale.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The new locale.</p>
<p><b>Returns</b></p>
<p>The previous locale.</p>
<p>Calls ios_base::imbue(loc), and if a stream buffer is associated with this stream, calls that buffer's pubimbue(loc).</p>

<p>Additional l10n notes are at http://gcc.gnu.org/onlinedocs/libstdc++/manual/localization.html</p>
<p>References <b>std::ios_base::getloc()</b>, <b>std::ios_base::imbue()</b>, and <b>rdbuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::init (<b>basic_streambuf</b>&lt; _CharT, _Traits &gt; * __sb) [protected], [inherited]</h3>
<p>All setup is performed here. This is called from the public constructor. It is not virtual and cannot be redefined.</p>
<p>Referenced by <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_ios&lt; char_type, traits_type &gt;::basic_ios()</b>, <b>std::basic_istream&lt; char_type, traits_type &gt;::basic_istream()</b>, <b>std::basic_istringstream&lt; char &gt;::basic_istringstream()</b>, <b>std::basic_istringstream&lt; char &gt;::basic_istringstream()</b>, <b>std::basic_istringstream&lt; char &gt;::basic_istringstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ostream&lt; char_type, traits_type &gt;::basic_ostream()</b>, <b>std::basic_ostringstream&lt; char &gt;::basic_ostringstream()</b>, <b>std::basic_ostringstream&lt; char &gt;::basic_ostringstream()</b>, <b>std::basic_ostringstream&lt; char &gt;::basic_ostringstream()</b>, <b>std::basic_stringstream&lt; char &gt;::basic_stringstream()</b>, <b>std::basic_stringstream&lt; char &gt;::basic_stringstream()</b>, and <b>std::basic_stringstream&lt; char &gt;::basic_stringstream()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::is_open () [inline]</h3>
<p>Wrapper to test for an open file.</p>
<p><b>Returns</b></p>
<p>rdbuf()-&gt;is_open()</p> <h3>long &amp; std::ios_base::iword (int __ix) [inline], [inherited]</h3>
<p>Access to integer array.</p>
<p><b>Parameters</b></p>
<p><i>__ix</i> Index into the array.</p>
<p><b>Returns</b></p>
<p>A reference to an integer associated with the index.</p>
<p>The iword function provides access to an array of integers that can be used for any purpose. The array grows as required to hold the supplied index. All integers in the array are initialized to 0.</p>

<p>The implementation reserves several indices. You should use xalloc to obtain an index that is safe to use. Also note that since the array can grow dynamically, it is not safe to hold onto the reference.</p>
<p>References <b>iword()</b>.</p>
<p>Referenced by <b>iword()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::narrow (<b>char_type</b> __c, char __dfault) const [inline], [inherited]</h3>
<p>Squeezes characters.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to narrow.
<br/>
<i>__dfault</i> The character to narrow.</p>
<p><b>Returns</b></p>
<p>The narrowed character.</p>
<p>Maps a character of char_type to a character of char, if possible.</p>

<p>Returns the result of</p>

<pre>std::use_facet&lt;ctype&lt;char_type&gt; &gt;(getloc()).narrow(c,dfault)
</pre>
<p>Additional l10n notes are at http://gcc.gnu.org/onlinedocs/libstdc++/manual/localization.html</p> <h3>template&lt;typename _CharT, typename _Traits&gt; template&lt;typename _Path&gt; _If_fs_path&lt; _Path, void &gt; <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::open (const _Path &amp; __s, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b></b></h3>
<p>Opens an external file.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The name of the file, as a filesystem::path.
<br/>
<i>__mode</i> The open mode flags.</p>
<p>Calls std::basic_filebuf::open(__s,__mode). If that function fails, failbit is set in the stream's error state.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::open (const char * __s, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b></b></h3>
<p>Opens an external file.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The name of the file.
<br/>
<i>__mode</i> The open mode flags.</p>
<p>Calls std::basic_filebuf::open(__s,__mode). If that function fails, failbit is set in the stream's error state.</p>
<p>Referenced by <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, and <b>std::basic_fstream&lt; char &gt;::open()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::open (const <b>std::string</b> &amp; __s, <b>ios_base::openmode</b> __mode = <b>ios_base::in</b> | <b>ios_base::out</b><b>)</b> [inline]<b></b></h3>
<p>Opens an external file.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The name of the file.
<br/>
<i>__mode</i> The open mode flags.</p>
<p>Calls std::basic_filebuf::open(__s,__mode). If that function fails, failbit is set in the stream's error state.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::operator bool () const [inline], [explicit], [inherited]</h3>
<p>The quick-and-easy status check. This allows you to write constructs such as if (!a_stream) ... and while (a_stream) ...</p> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::operator! () const [inline], [inherited]</h3>
<p>The quick-and-easy status check. This allows you to write constructs such as if (!a_stream) ... and while (a_stream) ...</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (__ios_type &amp;(* __pf )(__ios_type &amp;)) [inline], [inherited]</h3>
<p>Interface for manipulators. Manipulators such as std::endl and std::hex use these functions in constructs like &quot;std::cout &lt;&lt; std::endl&quot;. For more information, see the iomanip header.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (__ostream_type &amp;(* __pf )(__ostream_type &amp;)) [inline], [inherited]</h3>
<p>Interface for manipulators. Manipulators such as std::endl and std::hex use these functions in constructs like &quot;std::cout &lt;&lt; std::endl&quot;. For more information, see the iomanip header.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (__streambuf_type * __sb) [inherited]</h3>
<p>Extracting from another streambuf.</p>
<p><b>Parameters</b></p>
<p><i>__sb</i> A pointer to a streambuf</p>
<p>This function behaves like one of the basic arithmetic extractors, in that it also constructs a sentry object and has the same error handling behavior.</p>

<p>If __sb is NULL, the stream will set failbit in its error state.</p>

<p>Characters are extracted from __sb and inserted into *this until one of the following occurs:</p>

<ul> <li>the input stream reaches end-of-file,</li> <li>insertion into the output sequence fails (in this case, the character that would have been inserted is not extracted), or</li> <li>an exception occurs while getting a character from __sb, which sets failbit in the error state</li>
</ul>
<p>If the function inserts no characters, failbit is set.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (bool __n) [inline], [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (const void * __p) [inline], [inherited]</h3>
<p>Pointer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A variable of pointer type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (double __f) [inline], [inherited]</h3>
<p>Floating point arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__f</i> A variable of builtin floating point type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (float __f) [inline], [inherited]</h3>
<p>Floating point arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__f</i> A variable of builtin floating point type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (int __n) [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (<b>ios_base</b> &amp;(* __pf )(<b>ios_base</b> &amp;)) [inline], [inherited]</h3>
<p>Interface for manipulators. Manipulators such as std::endl and std::hex use these functions in constructs like &quot;std::cout &lt;&lt; std::endl&quot;. For more information, see the iomanip header.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (long __n) [inline], [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (long double __f) [inline], [inherited]</h3>
<p>Floating point arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__f</i> A variable of builtin floating point type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (long long __n) [inline], [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (short __n) [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p>
<p>References <b>basic_ostream()</b>, <b>std::ios_base::badbit</b>, <b>std::ostreambuf_iterator&lt; _CharT, _Traits &gt;::failed()</b>, <b>std::ios_base::goodbit</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::put()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (unsigned int __n) [inline], [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (unsigned long __n) [inline], [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (unsigned long long __n) [inline], [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __ostream_type &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::operator&lt;&lt; (unsigned short __n) [inline], [inherited]</h3>
<p>Integer arithmetic inserters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to perform numeric formatting.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (__ios_type &amp;(* __pf )(__ios_type &amp;)) [inline], [inherited]</h3>
<p>Interface for manipulators. Manipulators such as std::ws and std::dec use these functions in constructs like std::cin &gt;&gt; std::ws. For more information, see the iomanip header.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (__istream_type &amp;(* __pf )(__istream_type &amp;)) [inline], [inherited]</h3>
<p>Interface for manipulators. Manipulators such as std::ws and std::dec use these functions in constructs like std::cin &gt;&gt; std::ws. For more information, see the iomanip header.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (__streambuf_type * __sb) [inherited]</h3>
<p>Extracting into another streambuf.</p>
<p><b>Parameters</b></p>
<p><i>__sb</i> A pointer to a streambuf</p>
<p>This function behaves like one of the basic arithmetic extractors, in that it also constructs a sentry object and has the same error handling behavior.</p>

<p>If __sb is NULL, the stream will set failbit in its error state.</p>

<p>Characters are extracted from this stream and inserted into the __sb streambuf until one of the following occurs:</p>

<ul> <li>the input stream reaches end-of-file,</li> <li>insertion into the output buffer fails (in this case, the character that would have been inserted is not extracted), or</li> <li>an exception occurs (and in this case is caught)</li>
</ul>
<p>If the function inserts no characters, failbit is set.</p>
<p>References <b>std::ios_base::eofbit</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (bool &amp; __n) [inline], [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (double &amp; __f) [inline], [inherited]</h3>
<p>Floating point arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__f</i> A variable of builtin floating point type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (float &amp; __f) [inline], [inherited]</h3>
<p>Floating point arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__f</i> A variable of builtin floating point type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (int &amp; __n) [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (<b>ios_base</b> &amp;(* __pf )(<b>ios_base</b> &amp;)) [inline], [inherited]</h3>
<p>Interface for manipulators. Manipulators such as std::ws and std::dec use these functions in constructs like std::cin &gt;&gt; std::ws. For more information, see the iomanip header.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (long &amp; __n) [inline], [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (long double &amp; __f) [inline], [inherited]</h3>
<p>Floating point arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__f</i> A variable of builtin floating point type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (long long &amp; __n) [inline], [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (short &amp; __n) [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::ios_base::failbit</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::get()</b>, <b>std::ios_base::goodbit</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (unsigned int &amp; __n) [inline], [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (unsigned long &amp; __n) [inline], [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (unsigned long long &amp; __n) [inline], [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (unsigned short &amp; __n) [inline], [inherited]</h3>
<p>Integer arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> A variable of builtin integral type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __istream_type &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::operator&gt;&gt; (void *&amp; __p) [inline], [inherited]</h3>
<p>Basic arithmetic extractors.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A variable of pointer type.</p>
<p><b>Returns</b></p>
<p>*this if successful</p>
<p>These functions use the stream's current locale (specifically, the num_get facet) to parse the input data.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt;::int_type <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::peek (void ) [inherited]</h3>
<p>Looking ahead in the stream.</p>
<p><b>Returns</b></p>
<p>The next character, or eof().</p>
<p>If, after constructing the sentry object, good() is false, returns traits::eof(). Otherwise reads but does not extract the next input character.</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::badbit</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3><b>streamsize</b> std::ios_base::precision () const [inline], [inherited]</h3>
<p>Flags access.</p>
<p><b>Returns</b></p>
<p>The precision to generate on certain output operations.</p>
<p>Be careful if you try to give a definition of <i>precision</i> here; see DR 189.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::copyfmt()</b>.</p> <h3><b>streamsize</b> std::ios_base::precision (<b>streamsize</b> __prec) [inline], [inherited]</h3>
<p>Changing flags.</p>
<p><b>Parameters</b></p>
<p><i>__prec</i> The new precision value.</p>
<p><b>Returns</b></p>
<p>The previous value of precision().</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::put (char_type __c) [inherited]</h3>
<p>Simple insertion.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to insert.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Tries to insert __c.</p>

<p><b>Note</b></p>
<p>This function is not overloaded on signed char and unsigned char.</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p>
<p>Referenced by <b>std::endl()</b>, and <b>std::ends()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::putback (char_type __c) [inherited]</h3>
<p>Unextracting a single character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to push back into the input stream.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>If rdbuf() is not null, calls rdbuf()-&gt;sputbackc(c).</p>

<p>If rdbuf() is null or if sputbackc() fails, sets badbit in the error state.</p>

<p><b>Note</b></p>
<p>This function first clears eofbit. Since no characters are extracted, the next call to gcount() will return 0, as required by DR 60.</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::badbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::clear()</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdstate()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>, and <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::sputbackc()</b>.</p>
<p>Referenced by <b>std::operator&lt;&lt;()</b>.</p> <h3>void *&amp; std::ios_base::pword (int __ix) [inline], [inherited]</h3>
<p>Access to void pointer array.</p>
<p><b>Parameters</b></p>
<p><i>__ix</i> Index into the array.</p>
<p><b>Returns</b></p>
<p>A reference to a void* associated with the index.</p>
<p>The pword function provides access to an array of pointers that can be used for any purpose. The array grows as required to hold the supplied index. All pointers in the array are initialized to 0.</p>

<p>The implementation reserves several indices. You should use xalloc to obtain an index that is safe to use. Also note that since the array can grow dynamically, it is not safe to hold onto the reference.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; __filebuf_type * <b>std::basic_fstream</b>&lt; _CharT, _Traits &gt;::rdbuf () const [inline]</h3>
<p>Accessing the underlying buffer.</p>
<p><b>Returns</b></p>
<p>The current basic_filebuf buffer.</p>
<p>This hides both signatures of std::basic_ios::rdbuf().</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_streambuf</b>&lt; _CharT, _Traits &gt; * <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;<b>::rdbuf</b> (<b>basic_streambuf</b>&lt; _CharT, _Traits &gt; * __sb) [inherited]</h3>
<p>Changing the underlying buffer.</p>
<p><b>Parameters</b></p>
<p><i>__sb</i> The new stream buffer.</p>
<p><b>Returns</b></p>
<p>The previous stream buffer.</p>
<p>Associates a new buffer with the current stream, and clears the error state.</p>

<p>Due to historical accidents which the LWG refuses to correct, the I/O library suffers from a design error: this function is hidden in derived classes by overrides of the zero-argument rdbuf(), which is non-virtual for hysterical raisins. As a result, you must use explicit qualifications to access this function via any derived class. For example:</p>

<pre>std::fstream     foo;         // or some other derived type
std::streambuf*  p = .....;
foo.ios::rdbuf(p);            // ios == basic_ios&lt;char&gt;</pre>
<p>References <b>clear()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>iostate</b> <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::rdstate () const [inline], [inherited]</h3>
<p>Returns the error state of the stream buffer.</p>
<p><b>Returns</b></p>
<p>A bit pattern (well, isn't everything?)</p>
<p>See std::ios_base::iostate for the possible bit values. Most users will call one of the interpreting wrappers, e.g., good().</p>
<p>Referenced by <b>std::basic_ios&lt; char_type, traits_type &gt;::bad()</b>, <b>clear()</b>, <b>std::basic_ios&lt; char_type, traits_type &gt;::eof()</b>, <b>std::basic_ios&lt; char_type, traits_type &gt;::fail()</b>, <b>std::basic_ios&lt; char_type, traits_type &gt;::good()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ios&lt; char_type, traits_type &gt;::setstate()</b>, and <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::read (char_type * __s, <b>streamsize</b> __n) [inherited]</h3>
<p>Extraction without delimiters.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A character array.
<br/>
<i>__n</i> Maximum number of characters to store.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>If the stream state is good(), extracts characters and stores them into <i>__s</i> until one of the following happens:</p>
<ul> <li><i>__n</i> characters are stored</li> <li>the input sequence reaches end-of-file, in which case the error state is set to failbit|eofbit.</li>
</ul>
<p><b>Note</b></p>
<p>This function is not overloaded on signed char and unsigned char.</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::badbit</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>streamsize</b> <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::readsome (char_type * __s, <b>streamsize</b> __n) [inherited]</h3>
<p>Extraction until the buffer is exhausted, but no more.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A character array.
<br/>
<i>__n</i> Maximum number of characters to store.</p>
<p><b>Returns</b></p>
<p>The number of characters extracted.</p>
<p>Extracts characters and stores them into <i>__s</i> depending on the number of characters remaining in the streambuf's buffer, rdbuf()-&gt;in_avail(), called A here:</p>
<ul> <li>if A == -1, sets eofbit and extracts no characters</li> <li>if A == 0, extracts no characters</li> <li>if A &gt; 0, extracts min(A,n)</li>
</ul>
<p>The goal is to empty the current buffer, and to not request any more from the external input sequence controlled by the streambuf.</p>
<p>References <b>_M_gcount</b>, and <b>std::ios_base::goodbit</b>.</p> <h3>void std::ios_base::register_callback (<b>event_callback</b> __fn, int __index) [inherited]</h3>
<p>Add the callback __fn with parameter __index.</p>
<p><b>Parameters</b></p>
<p><i>__fn</i> The function to add.
<br/>
<i>__index</i> The integer to pass to the function when invoked.</p>
<p>Registers a function as an event callback with an integer parameter to be passed to the function when invoked. Multiple copies of the function are allowed. If there are multiple callbacks, they are invoked in the order they were registered.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::seekg (off_type __off, <b>ios_base::seekdir</b> __dir) [inherited]</h3>
<p>Changing the current read position.</p>
<p><b>Parameters</b></p>
<p><i>__off</i> A file offset object.
<br/>
<i>__dir</i> The direction in which to seek.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>If fail() is not true, calls rdbuf()-&gt;pubseekoff(__off,__dir). If that function fails, sets failbit.</p>

<p><b>Note</b></p>
<p>This function first clears eofbit. It does not count the number of characters extracted, if any, and therefore does not affect the next call to gcount().</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::clear()</b>, <b>std::ios_base::eofbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::fail()</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, <b>std::ios_base::in</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdstate()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::seekg (pos_type __pos) [inherited]</h3>
<p>Changing the current read position.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> A file position object.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>If fail() is not true, calls rdbuf()-&gt;pubseekpos(__pos). If that function fails, sets failbit.</p>

<p><b>Note</b></p>
<p>This function first clears eofbit. It does not count the number of characters extracted, if any, and therefore does not affect the next call to gcount().</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::clear()</b>, <b>std::ios_base::eofbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::fail()</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, <b>std::ios_base::in</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdstate()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::seekp (off_type __off, <b>ios_base::seekdir</b> __dir) [inherited]</h3>
<p>Changing the current write position.</p>
<p><b>Parameters</b></p>
<p><i>__off</i> A file offset object.
<br/>
<i>__dir</i> The direction in which to seek.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>If fail() is not true, calls rdbuf()-&gt;pubseekoff(off,dir). If that function fails, sets failbit.</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::fail()</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, <b>std::ios_base::out</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::seekp (pos_type __pos) [inherited]</h3>
<p>Changing the current write position.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> A file position object.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>If fail() is not true, calls rdbuf()-&gt;pubseekpos(pos). If that function fails, sets failbit.</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::fail()</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, <b>std::ios_base::out</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>.</p> <h3><b>fmtflags</b> std::ios_base::setf (<b>fmtflags</b> __fmtfl) [inline], [inherited]</h3>
<p>Setting new format flags.</p>
<p><b>Parameters</b></p>
<p><i>__fmtfl</i> Additional flags to set.</p>
<p><b>Returns</b></p>
<p>The previous format control flags.</p>
<p>This function sets additional flags in format control. Flags that were previously set remain set.</p>
<p>Referenced by <b>std::__detail::operator&gt;&gt;()</b>.</p> <h3><b>fmtflags</b> std::ios_base::setf (<b>fmtflags</b> __fmtfl, <b>fmtflags</b> __mask) [inline], [inherited]</h3>
<p>Setting new format flags.</p>
<p><b>Parameters</b></p>
<p><i>__fmtfl</i> Additional flags to set.
<br/>
<i>__mask</i> The flags mask for <i>fmtfl</i>.</p>
<p><b>Returns</b></p>
<p>The previous format control flags.</p>
<p>This function clears <i>mask</i> in the format flags, then sets <i>fmtfl</i> &amp; <i>mask</i>. An example mask is ios_base::adjustfield.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; void <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::setstate (<b>iostate</b> __state) [inline], [inherited]</h3>
<p>Sets additional flags in the error state.</p>
<p><b>Parameters</b></p>
<p><i>__state</i> The additional state flag(s) to set.</p>
<p>See std::ios_base::iostate for the possible bit values.</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::sentry()</b>, <b>std::basic_ostream&lt; char_type, traits_type &gt;::_M_write()</b>, <b>std::basic_fstream&lt; char &gt;::close()</b>, <b>std::basic_ifstream&lt; char &gt;::close()</b>, <b>std::basic_ofstream&lt; char &gt;::close()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::flush()</b>, <b>std::getline()</b>, <b>std::getline()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::operator&lt;&lt;()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::tr2::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::peek()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::put()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::sync()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>, and <b>std::ws()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; int <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::sync (void ) [inherited]</h3>
<p>Synchronizing the stream buffer.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p>
<p>If rdbuf() is a null pointer, returns -1.</p>

<p>Otherwise, calls rdbuf()-&gt;pubsync(), and if that returns -1, sets badbit and returns -1.</p>

<p>Otherwise, returns 0.</p>

<p><b>Note</b></p>
<p>This function does not count the number of characters extracted, if any, and therefore does not affect the next call to gcount().</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::pubsync()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>.</p> <h3>bool std::ios_base::sync_with_stdio (bool __sync = true) [static], [inherited]</h3>
<p>Interaction with the standard C I/O objects.</p>
<p><b>Parameters</b></p>
<p><i>__sync</i> Whether to synchronize or not.</p>
<p><b>Returns</b></p>
<p>True if the standard streams were previously synchronized.</p>
<p>The synchronization referred to is <i>only</i> that between the standard C facilities (e.g., stdout) and the standard C++ objects (e.g., cout). User-declared streams are unaffected. See https://gcc.gnu.org/onlinedocs/libstdc++/manual/fstreams.html#std.io.filestreams.binary</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt;::pos_type <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::tellg (void ) [inherited]</h3>
<p>Getting the current read position.</p>
<p><b>Returns</b></p>
<p>A file position object.</p>
<p>If fail() is not false, returns pos_type(-1) to indicate failure. Otherwise returns rdbuf()-&gt;pubseekoff(0,cur,in).</p>

<p><b>Note</b></p>
<p>This function does not count the number of characters extracted, if any, and therefore does not affect the next call to gcount(). At variance with putback, unget and seekg, eofbit is not cleared first.</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::ios_base::cur</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::fail()</b>, <b>std::ios_base::in</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt;::pos_type <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::tellp () [inherited]</h3>
<p>Getting the current write position.</p>
<p><b>Returns</b></p>
<p>A file position object.</p>
<p>If fail() is not false, returns pos_type(-1) to indicate failure. Otherwise returns rdbuf()-&gt;pubseekoff(0,cur,out).</p>
<p>References <b>std::ios_base::badbit</b>, <b>std::ios_base::cur</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::fail()</b>, <b>std::ios_base::out</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; * <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;<b>::tie</b> () const [inline], [inherited]</h3>
<p>Fetches the current <i>tied</i> stream.</p>
<p><b>Returns</b></p>
<p>A pointer to the tied stream, or NULL if the stream is not tied.</p>
<p>A stream may be <i>tied</i> (or synchronized) to a second output stream. When this stream performs any I/O, the tied stream is first flushed. For example, std::cin is tied to std::cout.</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::sentry()</b>, and <b>copyfmt()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; * <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;<b>::tie</b> (<b>basic_ostream</b>&lt; _CharT, _Traits &gt; * __tiestr) [inline], [inherited]</h3>
<p>Ties this stream to an output stream.</p>
<p><b>Parameters</b></p>
<p><i>__tiestr</i> The output stream.</p>
<p><b>Returns</b></p>
<p>The previously tied output stream, or NULL if the stream was not tied.</p>
<p>This sets up a new tie; see tie() for more.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::unget (void ) [inherited]</h3>
<p>Unextracting the previous character.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>If rdbuf() is not null, calls rdbuf()-&gt;sungetc(c).</p>

<p>If rdbuf() is null or if sungetc() fails, sets badbit in the error state.</p>

<p><b>Note</b></p>
<p>This function first clears eofbit. Since no characters are extracted, the next call to gcount() will return 0, as required by DR 60.</p>
<p>References <b>_M_gcount</b>, <b>std::ios_base::badbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::clear()</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::goodbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdbuf()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::rdstate()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>, and <b>std::basic_streambuf&lt; _CharT, _Traits &gt;::sungetc()</b>.</p>
<p>Referenced by <b>std::__detail::operator&gt;&gt;()</b>.</p> <h3>void std::ios_base::unsetf (<b>fmtflags</b> __mask) [inline], [inherited]</h3>
<p>Clearing format flags.</p>
<p><b>Parameters</b></p>
<p><i>__mask</i> The flags to unset.</p>
<p>This function clears <i>__mask</i> in the format flags.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; char_type <b>std::basic_ios</b>&lt; _CharT, _Traits &gt;::widen (char __c) const [inline], [inherited]</h3>
<p>Widens characters.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to widen.</p>
<p><b>Returns</b></p>
<p>The widened character.</p>
<p>Maps a character of char to a character of char_type.</p>

<p>Returns the result of</p>

<pre>std::use_facet&lt;ctype&lt;char_type&gt; &gt;(getloc()).widen(c)
</pre>
<p>Additional l10n notes are at http://gcc.gnu.org/onlinedocs/libstdc++/manual/localization.html</p>
<p>Referenced by <b>std::endl()</b>, <b>std::basic_ios&lt; char_type, traits_type &gt;::fill()</b>, <b>std::basic_istream&lt; char_type, traits_type &gt;::get()</b>, <b>std::basic_istream&lt; char_type, traits_type &gt;::get()</b>, <b>std::basic_istream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::getline()</b>, <b>std::getline()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::operator&lt;&lt;()</b>, and <b>std::tr2::operator&gt;&gt;()</b>.</p> <h3><b>streamsize</b> std::ios_base::width () const [inline], [inherited]</h3>
<p>Flags access.</p>
<p><b>Returns</b></p>
<p>The minimum field width to generate on output operations.</p>
<p><i>Minimum field width</i> refers to the number of characters.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::copyfmt()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::operator&gt;&gt;()</b>, and <b>std::operator&gt;&gt;()</b>.</p> <h3><b>streamsize</b> std::ios_base::width (<b>streamsize</b> __wide) [inline], [inherited]</h3>
<p>Changing flags.</p>
<p><b>Parameters</b></p>
<p><i>__wide</i> The new width value.</p>
<p><b>Returns</b></p>
<p>The previous value of width().</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::write (const char_type * __s, <b>streamsize</b> __n) [inherited]</h3>
<p>Character string insertion.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The array to insert.
<br/>
<i>__n</i> Maximum number of characters to insert.</p>
<p><b>Returns</b></p>
<p>*this</p>
<p>Characters are copied from __s and inserted into the stream until one of the following happens:</p>

<ul> <li>__n characters are inserted</li> <li>inserting into the output sequence fails (in this case, badbit will be set in the stream's error state)</li>
</ul>
<p><b>Note</b></p>
<p>This function is not overloaded on signed char and unsigned char.</p> <h3>int std::ios_base::xalloc () [static], [inherited]</h3>
<p>Access to unique indices.</p>
<p><b>Returns</b></p>
<p>An integer different from all previous calls.</p>
<p>This function returns a unique integer every time it is called. It can be used for any purpose, but is primarily intended to be a unique index for the iword and pword functions. The expectation is that an application calls xalloc in order to obtain an index in the iword and pword arrays that can be used without fear of conflict.</p>

<p>The implementation maintains a static variable that is incremented and returned on each invocation. xalloc is guaranteed to return an index that is safe to use in the iword and pword arrays.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>streamsize</b> <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::_M_gcount [protected], [inherited]</h3>
<p>The number of characters extracted in the previous unformatted function; see gcount().</p>
<p>Referenced by <b>get()</b>, <b>get()</b>, <b>get()</b>, <b>get()</b>, <b>ignore()</b>, <b>ignore()</b>, <b>ignore()</b>, <b>peek()</b>, <b>putback()</b>, <b>read()</b>, <b>readsome()</b>, and <b>unget()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::adjustfield [static], [inherited]</h3>
<p>A mask of left|right|internal. Useful for the 2-arg form of setf.</p>
<p>Referenced by <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::internal()</b>, <b>std::left()</b>, and <b>std::right()</b>.</p> <h3>const <b>openmode</b> std::ios_base::app [static], [inherited]</h3>
<p>Seek to end before each write.</p>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>.</p> <h3>const <b>openmode</b> std::ios_base::ate [static], [inherited]</h3>
<p>Open and seek to end immediately after opening.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::open()</b>.</p> <h3>const <b>iostate</b> std::ios_base::badbit [static], [inherited]</h3>
<p>Indicates a loss of integrity in an input or output sequence (such as an irrecoverable read error from a file).</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::~sentry()</b>, <b>std::basic_ostream&lt; char_type, traits_type &gt;::_M_write()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::clear()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::flush()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::ignore()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::operator&lt;&lt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::peek()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::put()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::sync()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::tellg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::tellp()</b>, and <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::basefield [static], [inherited]</h3>
<p>A mask of dec|oct|hex. Useful for the 2-arg form of setf.</p>
<p>Referenced by <b>std::dec()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::hex()</b>, and <b>std::oct()</b>.</p> <h3>const <b>seekdir</b> std::ios_base::beg [static], [inherited]</h3>
<p>Request a seek relative to the beginning of the stream.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::seekpos()</b>.</p> <h3>const <b>openmode</b> std::ios_base::binary [static], [inherited]</h3>
<p>Perform input and output in binary mode (as opposed to text mode). This is probably not what you think it is; see https://gcc.gnu.org/onlinedocs/libstdc++/manual/fstreams.html#std.io.filestreams.binary.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::showmanyc()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::boolalpha [static], [inherited]</h3>
<p>Insert/extract bool in alphabetic rather than numeric format.</p>
<p>Referenced by <b>std::boolalpha()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, and <b>std::noboolalpha()</b>.</p> <h3>const <b>seekdir</b> std::ios_base::cur [static], [inherited]</h3>
<p>Request a seek relative to the current position within the sequence.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::imbue()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::tellg()</b>, and <b>std::basic_ostream&lt; _CharT, _Traits &gt;::tellp()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::dec [static], [inherited]</h3>
<p>Converts integer input or generates integer output in decimal base.</p>
<p>Referenced by <b>std::dec()</b>.</p> <h3>const <b>seekdir</b> std::ios_base::end [static], [inherited]</h3>
<p>Request a seek relative to the current end of the sequence.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::open()</b>, and <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>.</p> <h3>const <b>iostate</b> std::ios_base::eofbit [static], [inherited]</h3>
<p>Indicates that an input operation reached the end of an input sequence.</p>
<p>Referenced by <b>std::basic_istream&lt; char_type, traits_type &gt;::sentry::sentry()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_date()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_monthname()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_time()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_weekday()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_year()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::peek()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::sync()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>, and <b>std::ws()</b>.</p> <h3>const <b>iostate</b> std::ios_base::failbit [static], [inherited]</h3>
<p>Indicates that an input operation failed to read the expected characters, or that an output operation failed to generate the desired characters.</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::sentry()</b>, <b>std::basic_fstream&lt; char &gt;::close()</b>, <b>std::basic_ifstream&lt; char &gt;::close()</b>, <b>std::basic_ofstream&lt; char &gt;::close()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_monthname()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_weekday()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_year()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, and <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::fixed [static], [inherited]</h3>
<p>Generate floating-point output in fixed-point notation.</p>
<p>Referenced by <b>std::fixed()</b>, and <b>std::hexfloat()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::floatfield [static], [inherited]</h3>
<p>A mask of scientific|fixed. Useful for the 2-arg form of setf.</p>
<p>Referenced by <b>std::defaultfloat()</b>, <b>std::fixed()</b>, <b>std::hexfloat()</b>, and <b>std::scientific()</b>.</p> <h3>const <b>iostate</b> std::ios_base::goodbit [static], [inherited]</h3>
<p>Indicates all is well.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::sentry::sentry()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_monthname()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_weekday()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_year()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::flush()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::ignore()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::ignore()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::ignore()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::operator&lt;&lt;()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::peek()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::put()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::readsome()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::sync()</b>, and <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::hex [static], [inherited]</h3>
<p>Converts integer input or generates integer output in hexadecimal base.</p>
<p>Referenced by <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, and <b>std::hex()</b>.</p> <h3>const <b>openmode</b> std::ios_base::in [static], [inherited]</h3>
<p>Open for input. Default for ifstream and fstream.</p>
<p>Referenced by <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_istringstream&lt; char &gt;::basic_istringstream()</b>, <b>std::basic_stringbuf&lt; char &gt;::basic_stringbuf()</b>, <b>std::basic_stringstream&lt; char &gt;::basic_stringstream()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekpos()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; char &gt;::seekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; char &gt;::seekpos()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::showmanyc()</b>, <b>std::basic_stringbuf&lt; char &gt;::showmanyc()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::tellg()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::underflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::underflow()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::internal [static], [inherited]</h3>
<p>Adds fill characters at a designated internal point in certain generated output, or identical to right if no such point is designated.</p>
<p>Referenced by <b>std::internal()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::left [static], [inherited]</h3>
<p>Adds fill characters on the right (final positions) of certain generated output. (I.e., the thing you print is flush left.).</p>
<p>Referenced by <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, and <b>std::left()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::oct [static], [inherited]</h3>
<p>Converts integer input or generates integer output in octal base.</p>
<p>Referenced by <b>std::oct()</b>.</p> <h3>const <b>openmode</b> std::ios_base::out [static], [inherited]</h3>
<p>Open for output. Default for ofstream and fstream.</p>
<p>Referenced by <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ostringstream&lt; char &gt;::basic_ostringstream()</b>, <b>std::basic_stringbuf&lt; char &gt;::basic_stringbuf()</b>, <b>std::basic_stringstream&lt; char &gt;::basic_stringstream()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::pbackfail()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekpos()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; char &gt;::seekoff()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; char &gt;::seekpos()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::tellp()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::right [static], [inherited]</h3>
<p>Adds fill characters on the left (initial positions) of certain generated output. (I.e., the thing you print is flush right.).</p>
<p>Referenced by <b>std::right()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::scientific [static], [inherited]</h3>
<p>Generates floating-point output in scientific notation.</p>
<p>Referenced by <b>std::hexfloat()</b>, and <b>std::scientific()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::showbase [static], [inherited]</h3>
<p>Generates a prefix indicating the numeric base of generated integer output.</p>
<p>Referenced by <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::noshowbase()</b>, and <b>std::showbase()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::showpoint [static], [inherited]</h3>
<p>Generates a decimal-point character unconditionally in generated floating-point output.</p>
<p>Referenced by <b>std::noshowpoint()</b>, and <b>std::showpoint()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::showpos [static], [inherited]</h3>
<p>Generates a + sign in non-negative generated numeric output.</p>
<p>Referenced by <b>std::noshowpos()</b>, and <b>std::showpos()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::skipws [static], [inherited]</h3>
<p>Skips leading white space before certain input operations.</p>
<p>Referenced by <b>std::noskipws()</b>, <b>std::__detail::operator&gt;&gt;()</b>, and <b>std::skipws()</b>.</p> <h3>const <b>openmode</b> std::ios_base::trunc [static], [inherited]</h3>
<p>Truncate an existing stream when opening. Default for ofstream.</p> <h3>const <b>fmtflags</b> std::ios_base::unitbuf [static], [inherited]</h3>
<p>Flushes output after each output operation.</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::~sentry()</b>, <b>std::nounitbuf()</b>, and <b>std::unitbuf()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::uppercase [static], [inherited]</h3>
<p>Replaces certain lowercase letters with their uppercase equivalents in generated output.</p>
<p>Referenced by <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::nouppercase()</b>, and <b>std::uppercase()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
