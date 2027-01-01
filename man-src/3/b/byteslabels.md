---
title: "BytesLabels(3)"
name: "byteslabels"
section: "3"
letter: "b"
url: "/docs/linux/man/3-byteslabels/"
description: "BytesLabels – Byte sequence operations."
---

<p>BytesLabels – Byte sequence operations.</p> <h2>Module</h2>
<p>Module BytesLabels</p> <h2>Documentation</h2>
<p>Module <b>BytesLabels</b> <br/> : <b>sig end</b></p>

<p>Byte sequence operations.</p>
<p>A byte sequence is a mutable data structure that contains a fixed-length sequence of bytes. Each byte can be indexed in constant time for reading or writing.</p>
<p>Given a byte sequence <b>s</b> of length <b>l</b> , we can access each of the <b>l</b> bytes of <b>s</b> via its index in the sequence. Indexes start at <b>0</b> , and we will call an index valid in <b>s</b> if it falls within the range <b>[0...l-1]</b> (inclusive). A position is the point between two bytes or at the beginning or end of the sequence. We call a position valid in <b>s</b> if it falls within the range <b>[0...l]</b> (inclusive). Note that the byte at index <b>n</b> is between positions <b>n</b> and <b>n+1</b> .</p>
<p>Two parameters <b>start</b> and <b>len</b> are said to designate a valid range of <b>s</b> if <b>len &gt;= 0</b> and <b>start</b> and <b>start+len</b> are valid positions in <b>s</b> .</p>
<p>Byte sequences can be modified in place, for instance via the <b>set</b> and <b>blit</b> functions described below. See also strings (module <b>String</b> ), which are almost the same data structure, but cannot be modified in place.</p>
<p>Bytes are represented by the OCaml type <b>char</b> .</p>
<p>The labeled version of this module can be used as described in the <b>StdLabels</b> module.</p>

<p><b>Since</b> 4.02</p>

<p><i>val length</i> : <b>bytes -&gt; int</b></p>
<p>Return the length (number of bytes) of the argument.</p>

<p><i>val get</i> : <b>bytes -&gt; int -&gt; char</b></p>

<p><b>get s n</b> returns the byte at index <b>n</b> in argument <b>s</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is not a valid index in <b>s</b> .</p>

<p><i>val set</i> : <b>bytes -&gt; int -&gt; char -&gt; unit</b></p>

<p><b>set s n c</b> modifies <b>s</b> in place, replacing the byte at index <b>n</b> with <b>c</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is not a valid index in <b>s</b> .</p>

<p><i>val create</i> : <b>int -&gt; bytes</b></p>

<p><b>create n</b> returns a new byte sequence of length <b>n</b> . The sequence is uninitialized and contains arbitrary bytes.</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt;</b> <b>Sys.max_string_length</b> .</p>

<p><i>val make</i> : <b>int -&gt; char -&gt; bytes</b></p>

<p><b>make n c</b> returns a new byte sequence of length <b>n</b> , filled with the byte <b>c</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt;</b> <b>Sys.max_string_length</b> .</p>

<p><i>val init</i> : <b>int -&gt; f:(int -&gt; char) -&gt; bytes</b></p>

<p><b>init n f</b> returns a fresh byte sequence of length <b>n</b> , with character <b>i</b> initialized to the result of <b>f i</b> (in increasing index order).</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt;</b> <b>Sys.max_string_length</b> .</p>

<p><i>val empty</i> : <b>bytes</b></p>
<p>A byte sequence of size 0.</p>

<p><i>val copy</i> : <b>bytes -&gt; bytes</b></p>
<p>Return a new byte sequence that contains the same bytes as the argument.</p>

<p><i>val of_string</i> : <b>string -&gt; bytes</b></p>
<p>Return a new byte sequence that contains the same bytes as the given string.</p>

<p><i>val to_string</i> : <b>bytes -&gt; string</b></p>
<p>Return a new string that contains the same bytes as the given byte sequence.</p>

<p><i>val sub</i> : <b>bytes -&gt; pos:int -&gt; len:int -&gt; bytes</b></p>

<p><b>sub s ~pos ~len</b> returns a new byte sequence of length <b>len</b> , containing the subsequence of <b>s</b> that starts at position <b>pos</b> and has length <b>len</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid range of <b>s</b> .</p>

<p><i>val sub_string</i> : <b>bytes -&gt; pos:int -&gt; len:int -&gt; string</b></p>
<p>Same as <b>BytesLabels.sub</b> but return a string instead of a byte sequence.</p>

<p><i>val extend</i> : <b>bytes -&gt; left:int -&gt; right:int -&gt; bytes</b></p>

<p><b>extend s ~left ~right</b> returns a new byte sequence that contains the bytes of <b>s</b> , with <b>left</b> uninitialized bytes prepended and <b>right</b> uninitialized bytes appended to it. If <b>left</b> or <b>right</b> is negative, then bytes are removed (instead of appended) from the corresponding side of <b>s</b> .</p>

<p><b>Since</b> 4.05 in BytesLabels</p>

<p><b>Raises Invalid_argument</b> if the result length is negative or longer than <b>Sys.max_string_length</b> bytes.</p>

<p><i>val fill</i> : <b>bytes -&gt; pos:int -&gt; len:int -&gt; char -&gt; unit</b></p>

<p><b>fill s ~pos ~len c</b> modifies <b>s</b> in place, replacing <b>len</b> characters with <b>c</b> , starting at <b>pos</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid range of <b>s</b> .</p>

<p><i>val blit</i> : <b>src:bytes -&gt; src_pos:int -&gt; dst:bytes -&gt; dst_pos:int -&gt; len:int -&gt; unit</b></p>

<p><b>blit ~src ~src_pos ~dst ~dst_pos ~len</b> copies <b>len</b> bytes from byte sequence <b>src</b> , starting at index <b>src_pos</b> , to byte sequence <b>dst</b> , starting at index <b>dst_pos</b> . It works correctly even if <b>src</b> and <b>dst</b> are the same byte sequence, and the source and destination intervals overlap.</p>

<p><b>Raises Invalid_argument</b> if <b>src_pos</b> and <b>len</b> do not designate a valid range of <b>src</b> , or if <b>dst_pos</b> and <b>len</b> do not designate a valid range of <b>dst</b> .</p>

<p><i>val blit_string</i> : <b>src:string -&gt; src_pos:int -&gt; dst:bytes -&gt; dst_pos:int -&gt; len:int -&gt; unit</b></p>

<p><b>blit_string ~src ~src_pos ~dst ~dst_pos ~len</b> copies <b>len</b> bytes from string <b>src</b> , starting at index <b>src_pos</b> , to byte sequence <b>dst</b> , starting at index <b>dst_pos</b> .</p>

<p><b>Since</b> 4.05 in BytesLabels</p>

<p><b>Raises Invalid_argument</b> if <b>src_pos</b> and <b>len</b> do not designate a valid range of <b>src</b> , or if <b>dst_pos</b> and <b>len</b> do not designate a valid range of <b>dst</b> .</p>

<p><i>val concat</i> : <b>sep:bytes -&gt; bytes list -&gt; bytes</b></p>

<p><b>concat ~sep sl</b> concatenates the list of byte sequences <b>sl</b> , inserting the separator byte sequence <b>sep</b> between each, and returns the result as a new byte sequence.</p>

<p><b>Raises Invalid_argument</b> if the result is longer than <b>Sys.max_string_length</b> bytes.</p>

<p><i>val cat</i> : <b>bytes -&gt; bytes -&gt; bytes</b></p>

<p><b>cat s1 s2</b> concatenates <b>s1</b> and <b>s2</b> and returns the result as a new byte sequence.</p>

<p><b>Since</b> 4.05 in BytesLabels</p>

<p><b>Raises Invalid_argument</b> if the result is longer than <b>Sys.max_string_length</b> bytes.</p>

<p><i>val iter</i> : <b>f:(char -&gt; unit) -&gt; bytes -&gt; unit</b></p>

<p><b>iter ~f s</b> applies function <b>f</b> in turn to all the bytes of <b>s</b> . It is equivalent to <b>f (get s 0); f (get s 1); ...; f (get s</b> <br/> (length s - 1)); () .</p>

<p><i>val iteri</i> : <b>f:(int -&gt; char -&gt; unit) -&gt; bytes -&gt; unit</b></p>
<p>Same as <b>BytesLabels.iter</b> , but the function is applied to the index of the byte as first argument and the byte itself as second argument.</p>

<p><i>val map</i> : <b>f:(char -&gt; char) -&gt; bytes -&gt; bytes</b></p>

<p><b>map ~f s</b> applies function <b>f</b> in turn to all the bytes of <b>s</b> (in increasing index order) and stores the resulting bytes in a new sequence that is returned as the result.</p>

<p><i>val mapi</i> : <b>f:(int -&gt; char -&gt; char) -&gt; bytes -&gt; bytes</b></p>

<p><b>mapi ~f s</b> calls <b>f</b> with each character of <b>s</b> and its index (in increasing index order) and stores the resulting bytes in a new sequence that is returned as the result.</p>

<p><i>val fold_left</i> : <b>f:('acc -&gt; char -&gt; 'acc) -&gt; init:'acc -&gt; bytes -&gt; 'acc</b></p>

<p><b>fold_left f x s</b> computes <b>f (... (f (f x (get s 0)) (get s 1)) ...) (get s (n-1))</b> , where <b>n</b> is the length of <b>s</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val fold_right</i> : <b>f:(char -&gt; 'acc -&gt; 'acc) -&gt; bytes -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>fold_right f s x</b> computes <b>f (get s 0) (f (get s 1) ( ... (f (get s (n-1)) x) ...))</b> , where <b>n</b> is the length of <b>s</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val for_all</i> : <b>f:(char -&gt; bool) -&gt; bytes -&gt; bool</b></p>

<p><b>for_all p s</b> checks if all characters in <b>s</b> satisfy the predicate <b>p</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val exists</i> : <b>f:(char -&gt; bool) -&gt; bytes -&gt; bool</b></p>

<p><b>exists p s</b> checks if at least one character of <b>s</b> satisfies the predicate <b>p</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val trim</i> : <b>bytes -&gt; bytes</b></p>
<p>Return a copy of the argument, without leading and trailing whitespace. The bytes regarded as whitespace are the ASCII characters <b>' '</b> , <b>'\012'</b> , <b>'\n'</b> , <b>'\r'</b> , and <b>'\t'</b> .</p>

<p><i>val escaped</i> : <b>bytes -&gt; bytes</b></p>
<p>Return a copy of the argument, with special characters represented by escape sequences, following the lexical conventions of OCaml. All characters outside the ASCII printable range (32..126) are escaped, as well as backslash and double-quote.</p>

<p><b>Raises Invalid_argument</b> if the result is longer than <b>Sys.max_string_length</b> bytes.</p>

<p><i>val index</i> : <b>bytes -&gt; char -&gt; int</b></p>

<p><b>index s c</b> returns the index of the first occurrence of byte <b>c</b> in <b>s</b> .</p>

<p><b>Raises Not_found</b> if <b>c</b> does not occur in <b>s</b> .</p>

<p><i>val index_opt</i> : <b>bytes -&gt; char -&gt; int option</b></p>

<p><b>index_opt s c</b> returns the index of the first occurrence of byte <b>c</b> in <b>s</b> or <b>None</b> if <b>c</b> does not occur in <b>s</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val rindex</i> : <b>bytes -&gt; char -&gt; int</b></p>

<p><b>rindex s c</b> returns the index of the last occurrence of byte <b>c</b> in <b>s</b> .</p>

<p><b>Raises Not_found</b> if <b>c</b> does not occur in <b>s</b> .</p>

<p><i>val rindex_opt</i> : <b>bytes -&gt; char -&gt; int option</b></p>

<p><b>rindex_opt s c</b> returns the index of the last occurrence of byte <b>c</b> in <b>s</b> or <b>None</b> if <b>c</b> does not occur in <b>s</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val index_from</i> : <b>bytes -&gt; int -&gt; char -&gt; int</b></p>

<p><b>index_from s i c</b> returns the index of the first occurrence of byte <b>c</b> in <b>s</b> after position <b>i</b> . <b>index s c</b> is equivalent to <b>index_from s 0 c</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>i</b> is not a valid position in <b>s</b> .</p>

<p><b>Raises Not_found</b> if <b>c</b> does not occur in <b>s</b> after position <b>i</b> .</p>

<p><i>val index_from_opt</i> : <b>bytes -&gt; int -&gt; char -&gt; int option</b></p>

<p><b>index_from_opt s i c</b> returns the index of the first occurrence of byte <b>c</b> in <b>s</b> after position <b>i</b> or <b>None</b> if <b>c</b> does not occur in <b>s</b> after position <b>i</b> . <b>index_opt s c</b> is equivalent to <b>index_from_opt s 0 c</b> .</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if <b>i</b> is not a valid position in <b>s</b> .</p>

<p><i>val rindex_from</i> : <b>bytes -&gt; int -&gt; char -&gt; int</b></p>

<p><b>rindex_from s i c</b> returns the index of the last occurrence of byte <b>c</b> in <b>s</b> before position <b>i+1</b> . <b>rindex s c</b> is equivalent to <b>rindex_from s (length s - 1) c</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>i+1</b> is not a valid position in <b>s</b> .</p>

<p><b>Raises Not_found</b> if <b>c</b> does not occur in <b>s</b> before position <b>i+1</b> .</p>

<p><i>val rindex_from_opt</i> : <b>bytes -&gt; int -&gt; char -&gt; int option</b></p>

<p><b>rindex_from_opt s i c</b> returns the index of the last occurrence of byte <b>c</b> in <b>s</b> before position <b>i+1</b> or <b>None</b> if <b>c</b> does not occur in <b>s</b> before position <b>i+1</b> . <b>rindex_opt s c</b> is equivalent to <b>rindex_from s (length s - 1) c</b> .</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if <b>i+1</b> is not a valid position in <b>s</b> .</p>

<p><i>val contains</i> : <b>bytes -&gt; char -&gt; bool</b></p>

<p><b>contains s c</b> tests if byte <b>c</b> appears in <b>s</b> .</p>

<p><i>val contains_from</i> : <b>bytes -&gt; int -&gt; char -&gt; bool</b></p>

<p><b>contains_from s start c</b> tests if byte <b>c</b> appears in <b>s</b> after position <b>start</b> . <b>contains s c</b> is equivalent to <b>contains_from</b> <br/> s 0 c .</p>

<p><b>Raises Invalid_argument</b> if <b>start</b> is not a valid position in <b>s</b> .</p>

<p><i>val rcontains_from</i> : <b>bytes -&gt; int -&gt; char -&gt; bool</b></p>

<p><b>rcontains_from s stop c</b> tests if byte <b>c</b> appears in <b>s</b> before position <b>stop+1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>stop &lt; 0</b> or <b>stop+1</b> is not a valid position in <b>s</b> .</p>

<p><i>val uppercase_ascii</i> : <b>bytes -&gt; bytes</b></p>
<p>Return a copy of the argument, with all lowercase letters translated to uppercase, using the US-ASCII character set.</p>

<p><b>Since</b> 4.05</p>

<p><i>val lowercase_ascii</i> : <b>bytes -&gt; bytes</b></p>
<p>Return a copy of the argument, with all uppercase letters translated to lowercase, using the US-ASCII character set.</p>

<p><b>Since</b> 4.05</p>

<p><i>val capitalize_ascii</i> : <b>bytes -&gt; bytes</b></p>
<p>Return a copy of the argument, with the first character set to uppercase, using the US-ASCII character set.</p>

<p><b>Since</b> 4.05</p>

<p><i>val uncapitalize_ascii</i> : <b>bytes -&gt; bytes</b></p>
<p>Return a copy of the argument, with the first character set to lowercase, using the US-ASCII character set.</p>

<p><b>Since</b> 4.05</p>

<p><i>type t</i> = <b>bytes</b></p>

<p>An alias for the type of byte sequences.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>The comparison function for byte sequences, with the same specification as <b>compare</b> . Along with the type <b>t</b> , this function <b>compare</b> allows the module <b>Bytes</b> to be passed as argument to the functors <b>Set.Make</b> and <b>Map.Make</b> .</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equality function for byte sequences.</p>

<p><b>Since</b> 4.05</p>

<p><i>val starts_with</i> : <b>prefix:bytes -&gt; bytes -&gt; bool</b></p>

<p><b>starts_with</b> <b>~prefix s</b> is <b>true</b> if and only if <b>s</b> starts with <b>prefix</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val ends_with</i> : <b>suffix:bytes -&gt; bytes -&gt; bool</b></p>

<p><b>ends_with</b> <b>~suffix s</b> is <b>true</b> if and only if <b>s</b> ends with <b>suffix</b> .</p>

<p><b>Since</b> 4.13</p>

 <h3>Unsafe conversions (for advanced users)</h3>
<p>This section describes unsafe, low-level conversion functions between <b>bytes</b> and <b>string</b> . They do not copy the internal data; used improperly, they can break the immutability invariant on strings. They are available for expert library authors, but for most purposes you should use the always-correct <b>BytesLabels.to_string</b> and <b>BytesLabels.of_string</b> instead.</p>
<p><i>val unsafe_to_string</i> : <b>bytes -&gt; string</b></p>
<p>Unsafely convert a byte sequence into a string.</p>
<p>To reason about the use of <b>unsafe_to_string</b> , it is convenient to consider an &quot;ownership&quot; discipline. A piece of code that manipulates some data &quot;owns&quot; it; there are several disjoint ownership modes, including:</p>
<p>-Unique ownership: the data may be accessed and mutated</p>
<p>-Shared ownership: the data has several owners, that may only access it, not mutate it.</p>
<p>Unique ownership is linear: passing the data to another piece of code means giving up ownership (we cannot write the data again). A unique owner may decide to make the data shared (giving up mutation rights on it), but shared data may not become uniquely-owned again.</p>

<p><b>unsafe_to_string s</b> can only be used when the caller owns the byte sequence <b>s</b> -- either uniquely or as shared immutable data. The caller gives up ownership of <b>s</b> , and gains ownership of the returned string.</p>
<p>There are two valid use-cases that respect this ownership discipline:</p>
<p>1. Creating a string by initializing and mutating a byte sequence that is never changed after initialization is performed.</p>

<pre>let string_init len f : string =
  let s = Bytes.create len in
  for i = 0 to len - 1 do Bytes.set s i (f i) done;
  Bytes.unsafe_to_string s
   
</pre>
<p>This function is safe because the byte sequence <b>s</b> will never be accessed or mutated after <b>unsafe_to_string</b> is called. The <b>string_init</b> code gives up ownership of <b>s</b> , and returns the ownership of the resulting string to its caller.</p>
<p>Note that it would be unsafe if <b>s</b> was passed as an additional parameter to the function <b>f</b> as it could escape this way and be mutated in the future -- <b>string_init</b> would give up ownership of <b>s</b> to pass it to <b>f</b> , and could not call <b>unsafe_to_string</b> safely.</p>
<p>We have provided the <b>String.init</b> , <b>String.map</b> and <b>String.mapi</b> functions to cover most cases of building new strings. You should prefer those over <b>to_string</b> or <b>unsafe_to_string</b> whenever applicable.</p>
<p>2. Temporarily giving ownership of a byte sequence to a function that expects a uniquely owned string and returns ownership back, so that we can mutate the sequence again after the call ended.</p>

<pre>let bytes_length (s : bytes) =
  String.length (Bytes.unsafe_to_string s)
   
</pre>
<p>In this use-case, we do not promise that <b>s</b> will never be mutated after the call to <b>bytes_length s</b> . The <b>String.length</b> function temporarily borrows unique ownership of the byte sequence (and sees it as a <b>string</b> ), but returns this ownership back to the caller, which may assume that <b>s</b> is still a valid byte sequence after the call. Note that this is only correct because we know that <b>String.length</b> does not capture its argument -- it could escape by a side-channel such as a memoization combinator.</p>
<p>The caller may not mutate <b>s</b> while the string is borrowed (it has temporarily given up ownership). This affects concurrent programs, but also higher-order functions: if <b>String.length</b> returned a closure to be called later, <b>s</b> should not be mutated until this closure is fully applied and returns ownership.</p>

<p><i>val unsafe_of_string</i> : <b>string -&gt; bytes</b></p>
<p>Unsafely convert a shared string to a byte sequence that should not be mutated.</p>
<p>The same ownership discipline that makes <b>unsafe_to_string</b> correct applies to <b>unsafe_of_string</b> : you may use it if you were the owner of the <b>string</b> value, and you will own the return <b>bytes</b> in the same mode.</p>
<p>In practice, unique ownership of string values is extremely difficult to reason about correctly. You should always assume strings are shared, never uniquely owned.</p>
<p>For example, string literals are implicitly shared by the compiler, so you never uniquely own them.</p>

<pre>let incorrect = Bytes.unsafe_of_string &quot;hello&quot;
let s = Bytes.of_string &quot;hello&quot;
    
</pre>
<p>The first declaration is incorrect, because the string literal <b>&quot;hello&quot;</b> could be shared by the compiler with other parts of the program, and mutating <b>incorrect</b> is a bug. You must always use the second version, which performs a copy and is thus correct.</p>
<p>Assuming unique ownership of strings that are not string literals, but are (partly) built from string literals, is also incorrect. For example, mutating <b>unsafe_of_string (&quot;foo&quot; ^ s)</b> could mutate the shared string <b>&quot;foo&quot;</b> -- assuming a rope-like representation of strings. More generally, functions operating on strings will assume shared ownership, they do not preserve unique ownership. It is thus incorrect to assume unique ownership of the result of <b>unsafe_of_string</b> .</p>
<p>The only case we have reasonable confidence is safe is if the produced <b>bytes</b> is shared -- used as an immutable byte sequence. This is possibly useful for incremental migration of low-level programs that manipulate immutable sequences of bytes (for example <b>Marshal.from_bytes</b> ) and previously used the <b>string</b> type for this purpose.</p>

<p><i>val split_on_char</i> : <b>sep:char -&gt; bytes -&gt; bytes list</b></p>

<p><b>split_on_char sep s</b> returns the list of all (possibly empty) subsequences of <b>s</b> that are delimited by the <b>sep</b> character. If <b>s</b> is empty, the result is the singleton list <b>[empty]</b> .</p>
<p>The function's output is specified by the following invariants:</p>

<p>-The list is not empty.</p>
<p>-Concatenating its elements using <b>sep</b> as a separator returns a byte sequence equal to the input ( <b>Bytes.concat (Bytes.make 1 sep)</b> <br/> (Bytes.split_on_char sep s) = s ).</p>
<p>-No byte sequence in the result contains the <b>sep</b> character.</p>

<p><b>Since</b> 4.13</p>

 <h3>Iterators</h3>
<p><i>val to_seq</i> : <b>t -&gt; char Seq.t</b></p>
<p>Iterate on the string, in increasing index order. Modifications of the string during iteration will be reflected in the sequence.</p>

<p><b>Since</b> 4.07</p>

<p><i>val to_seqi</i> : <b>t -&gt; (int * char) Seq.t</b></p>
<p>Iterate on the string, in increasing order, yielding indices along chars</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>char Seq.t -&gt; t</b></p>
<p>Create a string from the generator</p>

<p><b>Since</b> 4.07</p>

 <h3>UTF codecs and validations</h3> <h3>UTF-8</h3>
<p><i>val get_utf_8_uchar</i> : <b>t -&gt; int -&gt; Uchar.utf_decode</b></p>

<p><b>get_utf_8_uchar b i</b> decodes an UTF-8 character at index <b>i</b> in <b>b</b> .</p>

<p><i>val set_utf_8_uchar</i> : <b>t -&gt; int -&gt; Uchar.t -&gt; int</b></p>

<p><b>set_utf_8_uchar b i u</b> UTF-8 encodes <b>u</b> at index <b>i</b> in <b>b</b> and returns the number of bytes <b>n</b> that were written starting at <b>i</b> . If <b>n</b> is <b>0</b> there was not enough space to encode <b>u</b> at <b>i</b> and <b>b</b> was left untouched. Otherwise a new character can be encoded at <b>i + n</b> .</p>

<p><i>val is_valid_utf_8</i> : <b>t -&gt; bool</b></p>

<p><b>is_valid_utf_8 b</b> is <b>true</b> if and only if <b>b</b> contains valid UTF-8 data.</p>

 <h3>UTF-16BE</h3>
<p><i>val get_utf_16be_uchar</i> : <b>t -&gt; int -&gt; Uchar.utf_decode</b></p>

<p><b>get_utf_16be_uchar b i</b> decodes an UTF-16BE character at index <b>i</b> in <b>b</b> .</p>

<p><i>val set_utf_16be_uchar</i> : <b>t -&gt; int -&gt; Uchar.t -&gt; int</b></p>

<p><b>set_utf_16be_uchar b i u</b> UTF-16BE encodes <b>u</b> at index <b>i</b> in <b>b</b> and returns the number of bytes <b>n</b> that were written starting at <b>i</b> . If <b>n</b> is <b>0</b> there was not enough space to encode <b>u</b> at <b>i</b> and <b>b</b> was left untouched. Otherwise a new character can be encoded at <b>i + n</b> .</p>

<p><i>val is_valid_utf_16be</i> : <b>t -&gt; bool</b></p>

<p><b>is_valid_utf_16be b</b> is <b>true</b> if and only if <b>b</b> contains valid UTF-16BE data.</p>

 <h3>UTF-16LE</h3>
<p><i>val get_utf_16le_uchar</i> : <b>t -&gt; int -&gt; Uchar.utf_decode</b></p>

<p><b>get_utf_16le_uchar b i</b> decodes an UTF-16LE character at index <b>i</b> in <b>b</b> .</p>

<p><i>val set_utf_16le_uchar</i> : <b>t -&gt; int -&gt; Uchar.t -&gt; int</b></p>

<p><b>set_utf_16le_uchar b i u</b> UTF-16LE encodes <b>u</b> at index <b>i</b> in <b>b</b> and returns the number of bytes <b>n</b> that were written starting at <b>i</b> . If <b>n</b> is <b>0</b> there was not enough space to encode <b>u</b> at <b>i</b> and <b>b</b> was left untouched. Otherwise a new character can be encoded at <b>i + n</b> .</p>

<p><i>val is_valid_utf_16le</i> : <b>t -&gt; bool</b></p>

<p><b>is_valid_utf_16le b</b> is <b>true</b> if and only if <b>b</b> contains valid UTF-16LE data.</p>

 <h3>Binary encoding/decoding of integers</h3>
<p>The functions in this section binary encode and decode integers to and from byte sequences.</p>
<p>All following functions raise <b>Invalid_argument</b> if the space needed at index <b>i</b> to decode or encode the integer is not available.</p>
<p>Little-endian (resp. big-endian) encoding means that least (resp. most) significant bytes are stored first. Big-endian is also known as network byte order. Native-endian encoding is either little-endian or big-endian depending on <b>Sys.big_endian</b> .</p>
<p>32-bit and 64-bit integers are represented by the <b>int32</b> and <b>int64</b> types, which can be interpreted either as signed or unsigned numbers.</p>
<p>8-bit and 16-bit integers are represented by the <b>int</b> type, which has more bits than the binary encoding. These extra bits are handled as follows:</p>
<p>-Functions that decode signed (resp. unsigned) 8-bit or 16-bit integers represented by <b>int</b> values sign-extend (resp. zero-extend) their result.</p>
<p>-Functions that encode 8-bit or 16-bit integers represented by <b>int</b> values truncate their input to their least significant bytes.</p>

<p><i>val get_uint8</i> : <b>bytes -&gt; int -&gt; int</b></p>

<p><b>get_uint8 b i</b> is <b>b</b> 's unsigned 8-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int8</i> : <b>bytes -&gt; int -&gt; int</b></p>

<p><b>get_int8 b i</b> is <b>b</b> 's signed 8-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_uint16_ne</i> : <b>bytes -&gt; int -&gt; int</b></p>

<p><b>get_uint16_ne b i</b> is <b>b</b> 's native-endian unsigned 16-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_uint16_be</i> : <b>bytes -&gt; int -&gt; int</b></p>

<p><b>get_uint16_be b i</b> is <b>b</b> 's big-endian unsigned 16-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_uint16_le</i> : <b>bytes -&gt; int -&gt; int</b></p>

<p><b>get_uint16_le b i</b> is <b>b</b> 's little-endian unsigned 16-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int16_ne</i> : <b>bytes -&gt; int -&gt; int</b></p>

<p><b>get_int16_ne b i</b> is <b>b</b> 's native-endian signed 16-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int16_be</i> : <b>bytes -&gt; int -&gt; int</b></p>

<p><b>get_int16_be b i</b> is <b>b</b> 's big-endian signed 16-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int16_le</i> : <b>bytes -&gt; int -&gt; int</b></p>

<p><b>get_int16_le b i</b> is <b>b</b> 's little-endian signed 16-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int32_ne</i> : <b>bytes -&gt; int -&gt; int32</b></p>

<p><b>get_int32_ne b i</b> is <b>b</b> 's native-endian 32-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int32_be</i> : <b>bytes -&gt; int -&gt; int32</b></p>

<p><b>get_int32_be b i</b> is <b>b</b> 's big-endian 32-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int32_le</i> : <b>bytes -&gt; int -&gt; int32</b></p>

<p><b>get_int32_le b i</b> is <b>b</b> 's little-endian 32-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int64_ne</i> : <b>bytes -&gt; int -&gt; int64</b></p>

<p><b>get_int64_ne b i</b> is <b>b</b> 's native-endian 64-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int64_be</i> : <b>bytes -&gt; int -&gt; int64</b></p>

<p><b>get_int64_be b i</b> is <b>b</b> 's big-endian 64-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val get_int64_le</i> : <b>bytes -&gt; int -&gt; int64</b></p>

<p><b>get_int64_le b i</b> is <b>b</b> 's little-endian 64-bit integer starting at byte index <b>i</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_uint8</i> : <b>bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>set_uint8 b i v</b> sets <b>b</b> 's unsigned 8-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int8</i> : <b>bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>set_int8 b i v</b> sets <b>b</b> 's signed 8-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_uint16_ne</i> : <b>bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>set_uint16_ne b i v</b> sets <b>b</b> 's native-endian unsigned 16-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_uint16_be</i> : <b>bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>set_uint16_be b i v</b> sets <b>b</b> 's big-endian unsigned 16-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_uint16_le</i> : <b>bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>set_uint16_le b i v</b> sets <b>b</b> 's little-endian unsigned 16-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int16_ne</i> : <b>bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>set_int16_ne b i v</b> sets <b>b</b> 's native-endian signed 16-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int16_be</i> : <b>bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>set_int16_be b i v</b> sets <b>b</b> 's big-endian signed 16-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int16_le</i> : <b>bytes -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>set_int16_le b i v</b> sets <b>b</b> 's little-endian signed 16-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int32_ne</i> : <b>bytes -&gt; int -&gt; int32 -&gt; unit</b></p>

<p><b>set_int32_ne b i v</b> sets <b>b</b> 's native-endian 32-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int32_be</i> : <b>bytes -&gt; int -&gt; int32 -&gt; unit</b></p>

<p><b>set_int32_be b i v</b> sets <b>b</b> 's big-endian 32-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int32_le</i> : <b>bytes -&gt; int -&gt; int32 -&gt; unit</b></p>

<p><b>set_int32_le b i v</b> sets <b>b</b> 's little-endian 32-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int64_ne</i> : <b>bytes -&gt; int -&gt; int64 -&gt; unit</b></p>

<p><b>set_int64_ne b i v</b> sets <b>b</b> 's native-endian 64-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int64_be</i> : <b>bytes -&gt; int -&gt; int64 -&gt; unit</b></p>

<p><b>set_int64_be b i v</b> sets <b>b</b> 's big-endian 64-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val set_int64_le</i> : <b>bytes -&gt; int -&gt; int64 -&gt; unit</b></p>

<p><b>set_int64_le b i v</b> sets <b>b</b> 's little-endian 64-bit integer starting at byte index <b>i</b> to <b>v</b> .</p>

<p><b>Since</b> 4.08</p>

 <h3>Byte sequences and concurrency safety</h3>
<p>Care must be taken when concurrently accessing byte sequences from multiple domains: accessing a byte sequence will never crash a program, but unsynchronized accesses might yield surprising (non-sequentially-consistent) results.</p>
 <h3>Atomicity</h3>
<p>Every byte sequence operation that accesses more than one byte is not atomic. This includes iteration and scanning.</p>
<p>For example, consider the following program:</p>
<pre><b>let size = 100_000_000</b>
let b = Bytes.make size  ' '
let update b f ()  =
  Bytes.iteri (fun i x -&gt; Bytes.set b i (Char.chr (f (Char.code x)))) b
let d1 = Domain.spawn (update b (fun x -&gt; x + 1))
let d2 = Domain.spawn (update b (fun x -&gt; 2 * x + 1))
let () = Domain.join d1; Domain.join d2
</pre><p>the bytes sequence <b>b</b> may contain a non-deterministic mixture of <b>'!'</b> , <b>'A'</b> , <b>'B'</b> , and <b>'C'</b> values.</p><p>After executing this code, each byte of the sequence <b>b</b> is either <b>'!'</b> , <b>'A'</b> , <b>'B'</b> , or <b>'C'</b> . If atomicity is required, then the user must implement their own synchronization (for example, using <b>Mutex.t</b> ).</p>
 <h3>Data races</h3>
<p>If two domains only access disjoint parts of a byte sequence, then the observed behaviour is the equivalent to some sequential interleaving of the operations from the two domains.</p>
<p>A data race is said to occur when two domains access the same byte without synchronization and at least one of the accesses is a write. In the absence of data races, the observed behaviour is equivalent to some sequential interleaving of the operations from different domains.</p>
<p>Whenever possible, data races should be avoided by using synchronization to mediate the accesses to the elements of the sequence.</p>
<p>Indeed, in the presence of data races, programs will not crash but the observed behaviour may not be equivalent to any sequential interleaving of operations from different domains. Nevertheless, even in the presence of data races, a read operation will return the value of some prior write to that location.</p>
 <h3>Mixed-size accesses</h3>
<p>Another subtle point is that if a data race involves mixed-size writes and reads to the same location, the order in which those writes and reads are observed by domains is not specified. For instance, the following code write sequentially a 32-bit integer and a <b>char</b> to the same index</p>
<pre>let b = Bytes.make 10 '\000'
let d1 = Domain.spawn (fun () -&gt; Bytes.set_int32_ne b 0 100; b.[0] &lt;- 'd' )
</pre>
<p>In this situation, a domain that observes the write of 'd' to b. <b>0</b> is not guaranteed to also observe the write to indices <b>1</b> , <b>2</b> , or <b>3</b> .</p>
