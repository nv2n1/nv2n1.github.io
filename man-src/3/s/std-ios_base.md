---
title: "std::ios_base(3)"
name: "std-ios_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-ios_base/"
description: "std::ios_base – The base of the I/O class hierarchy."
---

<p>std::ios_base – The base of the I/O class hierarchy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ios_base.h&gt;</code></pre><p>Inherited by std::basic_ios&lt; char_type, traits_type &gt;, std::basic_ios&lt; char &gt;, std::basic_ios&lt; wchar_t &gt;, and std::basic_ios&lt; _CharT, _Traits &gt;.</p><h3>Classes</h3><p>class failure These are thrown to indicate problems with io.</p><h3>Public Types</h3><pre><code>enum event { erase_event, imbue_event, copyfmt_event }
The set of events that may be passed to an event callback. typedef void(* event_callback) (event __e, ios_base &amp;__b, int __i)
The type of an event callback function. typedef _Ios_Fmtflags fmtflags
This is a bitmask type. typedef _Ios_Iostate iostate
This is a bitmask type. typedef _Ios_Openmode openmode
This is a bitmask type. typedef _Ios_Seekdir seekdir
This is an enumerated type.</code></pre><h3>Public Member Functions</h3><p>ios_base (const ios_base &amp;)=delete virtual ~ios_base () const locale &amp; _M_getloc () const Locale access. fmtflags flags () const Access to format flags. fmtflags flags (fmtflags __fmtfl) Setting new format flags all at once. locale getloc () const Locale access. locale imbue (const locale &amp;__loc) throw () Setting a new locale. long &amp; iword (int __ix) Access to integer array. ios_base &amp; operator= (const ios_base &amp;)=delete streamsize precision () const Flags access. streamsize precision (streamsize __prec) Changing flags. void *&amp; pword (int __ix) Access to void pointer array. void register_callback (event_callback __fn, int __index) Add the callback __fn with parameter __index. fmtflags setf (fmtflags __fmtfl) Setting new format flags. fmtflags setf (fmtflags __fmtfl, fmtflags __mask) Setting new format flags. void unsetf (fmtflags __mask) Clearing format flags. streamsize width () const Flags access. streamsize width (streamsize __wide) Changing flags.</p><h3>Static Public Member Functions</h3><p>static bool sync_with_stdio (bool __sync=true) Interaction with the standard C I/O objects. static int xalloc () throw () Access to unique indices.</p><h3>Static Public Attributes</h3><p>static const fmtflags adjustfield A mask of left|right|internal. Useful for the 2-arg form of setf. static const openmode app Seek to end before each write. static const openmode ate Open and seek to end immediately after opening. static const iostate badbit Indicates a loss of integrity in an input or output sequence (such as an irrecoverable read error from a file). static const fmtflags basefield A mask of dec|oct|hex. Useful for the 2-arg form of setf. static const seekdir beg Request a seek relative to the beginning of the stream. static const openmode binary Perform input and output in binary mode (as opposed to text mode). This is probably not what you think it is; see https://gcc.gnu.org/onlinedocs/libstdc++/manual/fstreams.html#std.io.filestreams.binary. static const fmtflags boolalpha Insert/extract bool in alphabetic rather than numeric format. static const seekdir cur Request a seek relative to the current position within the sequence. static const fmtflags dec Converts integer input or generates integer output in decimal base. static const seekdir end Request a seek relative to the current end of the sequence. static const iostate eofbit Indicates that an input operation reached the end of an input sequence. static const iostate failbit Indicates that an input operation failed to read the expected characters, or that an output operation failed to generate the desired characters. static const fmtflags fixed Generate floating-point output in fixed-point notation. static const fmtflags floatfield A mask of scientific|fixed. Useful for the 2-arg form of setf. static const iostate goodbit Indicates all is well. static const fmtflags hex Converts integer input or generates integer output in hexadecimal base. static const openmode in Open for input. Default for ifstream and fstream. static const fmtflags internal Adds fill characters at a designated internal point in certain generated output, or identical to right if no such point is designated. static const fmtflags left Adds fill characters on the right (final positions) of certain generated output. (I.e., the thing you print is flush left.). static const fmtflags oct Converts integer input or generates integer output in octal base. static const openmode out Open for output. Default for ofstream and fstream. static const fmtflags right Adds fill characters on the left (initial positions) of certain generated output. (I.e., the thing you print is flush right.). static const fmtflags scientific Generates floating-point output in scientific notation. static const fmtflags showbase Generates a prefix indicating the numeric base of generated integer output. static const fmtflags showpoint Generates a decimal-point character unconditionally in generated floating-point output. static const fmtflags showpos Generates a + sign in non-negative generated numeric output. static const fmtflags skipws Skips leading white space before certain input operations. static const openmode trunc Truncate an existing stream when opening. Default for ofstream. static const fmtflags unitbuf Flushes output after each output operation. static const fmtflags uppercase Replaces certain lowercase letters with their uppercase equivalents in generated output.</p><h3>Protected Types</h3><p>enum { _S_local_word_size }</p><h3>Protected Member Functions</h3><p>void _M_call_callbacks (event __ev) throw () void _M_dispose_callbacks (void) throw () _Words &amp; _M_grow_words (int __index, bool __iword) void _M_init () throw () void _M_move (ios_base &amp;) noexcept void _M_swap (ios_base &amp;__rhs) noexcept</p><h3>Protected Attributes</h3><p>_Callback_list * _M_callbacks iostate _M_exception fmtflags _M_flags locale _M_ios_locale _Words _M_local_word [_S_local_word_size] streamsize _M_precision iostate _M_streambuf_state streamsize _M_width _Words * _M_word int _M_word_size _Words _M_word_zero</p><h2>Detailed Description</h2>
<p>The base of the I/O class hierarchy.</p>
<p>This class defines everything that can be defined about I/O that does not depend on the type of characters being input or output. Most people will only see ios_base when they need to specify the full name of the various I/O flags (e.g., the openmodes).</p> <h2>Member Typedef Documentation</h2> <h3>typedef void(* std::ios_base::event_callback) (<b>event</b> __e, ios_base &amp;__b, int __i)</h3>
<p>The type of an event callback function.</p>
<p><b>Parameters</b></p>
<p><i>__e</i> One of the members of the event enum.
<br/>
<i>__b</i> Reference to the ios_base object.
<br/>
<i>__i</i> The integer provided when the callback was registered.</p>
<p>Event callbacks are user defined functions that get called during several ios_base and basic_ios functions, specifically imbue(), copyfmt(), and ~ios().</p> <h3>typedef _Ios_Fmtflags std::ios_base::fmtflags</h3>
<p>This is a bitmask type. <i>_Ios_Fmtflags</i> is<i> implementation-defined, but it is valid to perform bitwise operations on these values and expect the Right Thing to happen. Defined objects of type fmtflags are:</i></p>
<ul> <li>boolalpha</li> <li>dec</li> <li>fixed</li> <li>hex</li> <li>internal</li> <li>left</li> <li>oct</li> <li>right</li> <li>scientific</li> <li>showbase</li> <li>showpoint</li> <li>showpos</li> <li>skipws</li> <li>unitbuf</li> <li>uppercase</li> <li>adjustfield</li> <li>basefield</li> <li>floatfield</li>
</ul> <h3>typedef _Ios_Iostate std::ios_base::iostate</h3>
<p>This is a bitmask type. <i>_Ios_Iostate</i> is<i> implementation-defined, but it is valid to perform bitwise operations on these values and expect the Right Thing to happen. Defined objects of type iostate are:</i></p>
<ul> <li>badbit</li> <li>eofbit</li> <li>failbit</li> <li>goodbit</li>
</ul> <h3>typedef _Ios_Openmode std::ios_base::openmode</h3>
<p>This is a bitmask type. <i>_Ios_Openmode</i> is<i> implementation-defined, but it is valid to perform bitwise operations on these values and expect the Right Thing to happen. Defined objects of type openmode are:</i></p>
<ul> <li>app</li> <li>ate</li> <li>binary</li> <li>in</li> <li>out</li> <li>trunc</li>
</ul> <h3>typedef _Ios_Seekdir std::ios_base::seekdir</h3>
<p>This is an enumerated type. <i>_Ios_Seekdir</i> is<i> implementation-defined. Defined values of type seekdir are:</i></p>
<ul> <li>beg</li> <li>cur, equivalent to SEEK_CUR in the C standard library.</li> <li>end, equivalent to SEEK_END in the C standard library.</li>
</ul> <h2>Member Enumeration Documentation</h2> <h3>enum <b>std::ios_base::event</b></h3>
<p>The set of events that may be passed to an event callback. erase_event is used during ~ios() and copyfmt(). imbue_event is used during imbue(). copyfmt_event is used during copyfmt().</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>virtual std::ios_base::~ios_base () [virtual]</h3>
<p>Invokes each callback with erase_event. Destroys local storage.</p>

<p>Note that the ios_base object for the standard streams never gets destroyed. As a result, any callbacks registered with the standard streams will not get invoked with erase_event (unless copyfmt is used).</p> <h2>Member Function Documentation</h2> <h3>const <b>locale</b> &amp; std::ios_base::_M_getloc () const [inline]</h3>
<p>Locale access.</p>
<p><b>Returns</b></p>
<p>A reference to the current locale.</p>
<p>Like getloc above, but returns a reference instead of generating a copy.</p>
<p>Referenced by <b>std::money_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_date()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_monthname()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_time()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_weekday()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::time_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, and <b>std::time_put&lt; _CharT, _OutIter &gt;::put()</b>.</p> <h3><b>fmtflags</b> std::ios_base::flags () const [inline]</h3>
<p>Access to format flags.</p>
<p><b>Returns</b></p>
<p>The format control flags for both input and output.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::copyfmt()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::__detail::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, and <b>std::operator&gt;&gt;()</b>.</p> <h3><b>fmtflags</b> std::ios_base::flags (<b>fmtflags</b> __fmtfl) [inline]</h3>
<p>Setting new format flags all at once.</p>
<p><b>Parameters</b></p>
<p><i>__fmtfl</i> The new flags to set.</p>
<p><b>Returns</b></p>
<p>The previous format control flags.</p>
<p>This function overwrites all the format flags with <i>__fmtfl</i>.</p> <h3><b>locale</b> std::ios_base::getloc () const [inline]</h3>
<p>Locale access.</p>
<p><b>Returns</b></p>
<p>A copy of the current locale.</p>
<p>If imbue(loc) has previously been called, then this function returns loc. Otherwise, it returns a copy of std::locale(), the global C++ locale.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::copyfmt()</b>, <b>std::money_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::imbue()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, and <b>std::ws()</b>.</p> <h3><b>locale</b> std::ios_base::imbue (const <b>locale</b> &amp; __loc)</h3>
<p>Setting a new locale.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The new locale.</p>
<p><b>Returns</b></p>
<p>The previous locale.</p>
<p>Sets the new locale for this stream, and then invokes each callback with imbue_event.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::imbue()</b>.</p> <h3>long &amp; std::ios_base::iword (int __ix) [inline]</h3>
<p>Access to integer array.</p>
<p><b>Parameters</b></p>
<p><i>__ix</i> Index into the array.</p>
<p><b>Returns</b></p>
<p>A reference to an integer associated with the index.</p>
<p>The iword function provides access to an array of integers that can be used for any purpose. The array grows as required to hold the supplied index. All integers in the array are initialized to 0.</p>

<p>The implementation reserves several indices. You should use xalloc to obtain an index that is safe to use. Also note that since the array can grow dynamically, it is not safe to hold onto the reference.</p>
<p>References <b>iword()</b>.</p>
<p>Referenced by <b>iword()</b>.</p> <h3><b>streamsize</b> std::ios_base::precision () const [inline]</h3>
<p>Flags access.</p>
<p><b>Returns</b></p>
<p>The precision to generate on certain output operations.</p>
<p>Be careful if you try to give a definition of <i>precision</i> here; see DR 189.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::copyfmt()</b>.</p> <h3><b>streamsize</b> std::ios_base::precision (<b>streamsize</b> __prec) [inline]</h3>
<p>Changing flags.</p>
<p><b>Parameters</b></p>
<p><i>__prec</i> The new precision value.</p>
<p><b>Returns</b></p>
<p>The previous value of precision().</p> <h3>void *&amp; std::ios_base::pword (int __ix) [inline]</h3>
<p>Access to void pointer array.</p>
<p><b>Parameters</b></p>
<p><i>__ix</i> Index into the array.</p>
<p><b>Returns</b></p>
<p>A reference to a void* associated with the index.</p>
<p>The pword function provides access to an array of pointers that can be used for any purpose. The array grows as required to hold the supplied index. All pointers in the array are initialized to 0.</p>

<p>The implementation reserves several indices. You should use xalloc to obtain an index that is safe to use. Also note that since the array can grow dynamically, it is not safe to hold onto the reference.</p> <h3>void std::ios_base::register_callback (<b>event_callback</b> __fn, int __index)</h3>
<p>Add the callback __fn with parameter __index.</p>
<p><b>Parameters</b></p>
<p><i>__fn</i> The function to add.
<br/>
<i>__index</i> The integer to pass to the function when invoked.</p>
<p>Registers a function as an event callback with an integer parameter to be passed to the function when invoked. Multiple copies of the function are allowed. If there are multiple callbacks, they are invoked in the order they were registered.</p> <h3><b>fmtflags</b> std::ios_base::setf (<b>fmtflags</b> __fmtfl) [inline]</h3>
<p>Setting new format flags.</p>
<p><b>Parameters</b></p>
<p><i>__fmtfl</i> Additional flags to set.</p>
<p><b>Returns</b></p>
<p>The previous format control flags.</p>
<p>This function sets additional flags in format control. Flags that were previously set remain set.</p>
<p>Referenced by <b>std::__detail::operator&gt;&gt;()</b>.</p> <h3><b>fmtflags</b> std::ios_base::setf (<b>fmtflags</b> __fmtfl, <b>fmtflags</b> __mask) [inline]</h3>
<p>Setting new format flags.</p>
<p><b>Parameters</b></p>
<p><i>__fmtfl</i> Additional flags to set.
<br/>
<i>__mask</i> The flags mask for <i>fmtfl</i>.</p>
<p><b>Returns</b></p>
<p>The previous format control flags.</p>
<p>This function clears <i>mask</i> in the format flags, then sets <i>fmtfl</i> &amp; <i>mask</i>. An example mask is ios_base::adjustfield.</p> <h3>bool std::ios_base::sync_with_stdio (bool __sync = true) [static]</h3>
<p>Interaction with the standard C I/O objects.</p>
<p><b>Parameters</b></p>
<p><i>__sync</i> Whether to synchronize or not.</p>
<p><b>Returns</b></p>
<p>True if the standard streams were previously synchronized.</p>
<p>The synchronization referred to is <i>only</i> that between the standard C facilities (e.g., stdout) and the standard C++ objects (e.g., cout). User-declared streams are unaffected. See https://gcc.gnu.org/onlinedocs/libstdc++/manual/fstreams.html#std.io.filestreams.binary</p> <h3>void std::ios_base::unsetf (<b>fmtflags</b> __mask) [inline]</h3>
<p>Clearing format flags.</p>
<p><b>Parameters</b></p>
<p><i>__mask</i> The flags to unset.</p>
<p>This function clears <i>__mask</i> in the format flags.</p> <h3><b>streamsize</b> std::ios_base::width () const [inline]</h3>
<p>Flags access.</p>
<p><b>Returns</b></p>
<p>The minimum field width to generate on output operations.</p>
<p><i>Minimum field width</i> refers to the number of characters.</p>
<p>Referenced by <b>std::basic_ios&lt; _CharT, _Traits &gt;::copyfmt()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::operator&gt;&gt;()</b>, and <b>std::operator&gt;&gt;()</b>.</p> <h3><b>streamsize</b> std::ios_base::width (<b>streamsize</b> __wide) [inline]</h3>
<p>Changing flags.</p>
<p><b>Parameters</b></p>
<p><i>__wide</i> The new width value.</p>
<p><b>Returns</b></p>
<p>The previous value of width().</p> <h3>int std::ios_base::xalloc () [static]</h3>
<p>Access to unique indices.</p>
<p><b>Returns</b></p>
<p>An integer different from all previous calls.</p>
<p>This function returns a unique integer every time it is called. It can be used for any purpose, but is primarily intended to be a unique index for the iword and pword functions. The expectation is that an application calls xalloc in order to obtain an index in the iword and pword arrays that can be used without fear of conflict.</p>

<p>The implementation maintains a static variable that is incremented and returned on each invocation. xalloc is guaranteed to return an index that is safe to use in the iword and pword arrays.</p> <h2>Member Data Documentation</h2> <h3>const <b>fmtflags</b> std::ios_base::adjustfield [static]</h3>
<p>A mask of left|right|internal. Useful for the 2-arg form of setf.</p>
<p>Referenced by <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::internal()</b>, <b>std::left()</b>, and <b>std::right()</b>.</p> <h3>const <b>openmode</b> std::ios_base::app [static]</h3>
<p>Seek to end before each write.</p>
<p>Referenced by <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>.</p> <h3>const <b>openmode</b> std::ios_base::ate [static]</h3>
<p>Open and seek to end immediately after opening.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::open()</b>.</p> <h3>const <b>iostate</b> std::ios_base::badbit [static]</h3>
<p>Indicates a loss of integrity in an input or output sequence (such as an irrecoverable read error from a file).</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::~sentry()</b>, <b>std::basic_ostream&lt; char_type, traits_type &gt;::_M_write()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::clear()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::flush()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::ignore()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::operator&lt;&lt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::peek()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::put()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::sync()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::tellg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::tellp()</b>, and <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::basefield [static]</h3>
<p>A mask of dec|oct|hex. Useful for the 2-arg form of setf.</p>
<p>Referenced by <b>std::dec()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::hex()</b>, and <b>std::oct()</b>.</p> <h3>const <b>seekdir</b> std::ios_base::beg [static]</h3>
<p>Request a seek relative to the beginning of the stream.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::seekpos()</b>.</p> <h3>const <b>openmode</b> std::ios_base::binary [static]</h3>
<p>Perform input and output in binary mode (as opposed to text mode). This is probably not what you think it is; see https://gcc.gnu.org/onlinedocs/libstdc++/manual/fstreams.html#std.io.filestreams.binary.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::showmanyc()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::boolalpha [static]</h3>
<p>Insert/extract bool in alphabetic rather than numeric format.</p>
<p>Referenced by <b>std::boolalpha()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, and <b>std::noboolalpha()</b>.</p> <h3>const <b>seekdir</b> std::ios_base::cur [static]</h3>
<p>Request a seek relative to the current position within the sequence.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::imbue()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::tellg()</b>, and <b>std::basic_ostream&lt; _CharT, _Traits &gt;::tellp()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::dec [static]</h3>
<p>Converts integer input or generates integer output in decimal base.</p>
<p>Referenced by <b>std::dec()</b>.</p> <h3>const <b>seekdir</b> std::ios_base::end [static]</h3>
<p>Request a seek relative to the current end of the sequence.</p>
<p>Referenced by <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::open()</b>, and <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>.</p> <h3>const <b>iostate</b> std::ios_base::eofbit [static]</h3>
<p>Indicates that an input operation reached the end of an input sequence.</p>
<p>Referenced by <b>std::basic_istream&lt; char_type, traits_type &gt;::sentry::sentry()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_date()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_monthname()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_time()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_weekday()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_year()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::peek()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::sync()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>, and <b>std::ws()</b>.</p> <h3>const <b>iostate</b> std::ios_base::failbit [static]</h3>
<p>Indicates that an input operation failed to read the expected characters, or that an output operation failed to generate the desired characters.</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::sentry()</b>, <b>std::basic_fstream&lt; char &gt;::close()</b>, <b>std::basic_ifstream&lt; char &gt;::close()</b>, <b>std::basic_ofstream&lt; char &gt;::close()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_monthname()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_weekday()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_year()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, and <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::fixed [static]</h3>
<p>Generate floating-point output in fixed-point notation.</p>
<p>Referenced by <b>std::fixed()</b>, and <b>std::hexfloat()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::floatfield [static]</h3>
<p>A mask of scientific|fixed. Useful for the 2-arg form of setf.</p>
<p>Referenced by <b>std::defaultfloat()</b>, <b>std::fixed()</b>, <b>std::hexfloat()</b>, and <b>std::scientific()</b>.</p> <h3>const <b>iostate</b> std::ios_base::goodbit [static]</h3>
<p>Indicates all is well.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::sentry::sentry()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_monthname()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_weekday()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get_year()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::flush()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::getline()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::ignore()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::ignore()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::ignore()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::operator&lt;&lt;()</b>, <b>std::basic_iostream&lt; char_type, traits_type &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::peek()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::put()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::putback()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::read()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::readsome()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::sync()</b>, and <b>std::basic_istream&lt; _CharT, _Traits &gt;::unget()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::hex [static]</h3>
<p>Converts integer input or generates integer output in hexadecimal base.</p>
<p>Referenced by <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, and <b>std::hex()</b>.</p> <h3>const <b>openmode</b> std::ios_base::in [static]</h3>
<p>Open for input. Default for ifstream and fstream.</p>
<p>Referenced by <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_ifstream&lt; char &gt;::basic_ifstream()</b>, <b>std::basic_istringstream&lt; char &gt;::basic_istringstream()</b>, <b>std::basic_stringbuf&lt; char &gt;::basic_stringbuf()</b>, <b>std::basic_stringstream&lt; char &gt;::basic_stringstream()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_ifstream&lt; char &gt;::open()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::pbackfail()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekpos()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::seekg()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; char &gt;::seekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; char &gt;::seekpos()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::showmanyc()</b>, <b>std::basic_stringbuf&lt; char &gt;::showmanyc()</b>, <b>std::basic_istream&lt; _CharT, _Traits &gt;::tellg()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::underflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::underflow()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsgetn()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::internal [static]</h3>
<p>Adds fill characters at a designated internal point in certain generated output, or identical to right if no such point is designated.</p>
<p>Referenced by <b>std::internal()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::left [static]</h3>
<p>Adds fill characters on the right (final positions) of certain generated output. (I.e., the thing you print is flush left.).</p>
<p>Referenced by <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, and <b>std::left()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::oct [static]</h3>
<p>Converts integer input or generates integer output in octal base.</p>
<p>Referenced by <b>std::oct()</b>.</p> <h3>const <b>openmode</b> std::ios_base::out [static]</h3>
<p>Open for output. Default for ofstream and fstream.</p>
<p>Referenced by <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_fstream&lt; char &gt;::basic_fstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ofstream&lt; char &gt;::basic_ofstream()</b>, <b>std::basic_ostringstream&lt; char &gt;::basic_ostringstream()</b>, <b>std::basic_stringbuf&lt; char &gt;::basic_stringbuf()</b>, <b>std::basic_stringstream&lt; char &gt;::basic_stringstream()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::_M_set_buffer()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_fstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_ofstream&lt; char &gt;::open()</b>, <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::pbackfail()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekoff()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::pubseekpos()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekoff()</b>, <b>std::basic_stringbuf&lt; char &gt;::seekoff()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::seekp()</b>, <b>std::basic_streambuf&lt; char_type, traits_type &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::seekpos()</b>, <b>std::basic_stringbuf&lt; char &gt;::seekpos()</b>, <b>std::basic_ostream&lt; _CharT, _Traits &gt;::tellp()</b>, and <b>std::basic_filebuf&lt; _CharT, _Traits &gt;::xsputn()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::right [static]</h3>
<p>Adds fill characters on the left (initial positions) of certain generated output. (I.e., the thing you print is flush right.).</p>
<p>Referenced by <b>std::right()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::scientific [static]</h3>
<p>Generates floating-point output in scientific notation.</p>
<p>Referenced by <b>std::hexfloat()</b>, and <b>std::scientific()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::showbase [static]</h3>
<p>Generates a prefix indicating the numeric base of generated integer output.</p>
<p>Referenced by <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::noshowbase()</b>, and <b>std::showbase()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::showpoint [static]</h3>
<p>Generates a decimal-point character unconditionally in generated floating-point output.</p>
<p>Referenced by <b>std::noshowpoint()</b>, and <b>std::showpoint()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::showpos [static]</h3>
<p>Generates a + sign in non-negative generated numeric output.</p>
<p>Referenced by <b>std::noshowpos()</b>, and <b>std::showpos()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::skipws [static]</h3>
<p>Skips leading white space before certain input operations.</p>
<p>Referenced by <b>std::noskipws()</b>, <b>std::__detail::operator&gt;&gt;()</b>, and <b>std::skipws()</b>.</p> <h3>const <b>openmode</b> std::ios_base::trunc [static]</h3>
<p>Truncate an existing stream when opening. Default for ofstream.</p> <h3>const <b>fmtflags</b> std::ios_base::unitbuf [static]</h3>
<p>Flushes output after each output operation.</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry::~sentry()</b>, <b>std::nounitbuf()</b>, and <b>std::unitbuf()</b>.</p> <h3>const <b>fmtflags</b> std::ios_base::uppercase [static]</h3>
<p>Replaces certain lowercase letters with their uppercase equivalents in generated output.</p>
<p>Referenced by <b>std::num_put&lt; _CharT, _OutIter &gt;::do_put()</b>, <b>std::nouppercase()</b>, and <b>std::uppercase()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
