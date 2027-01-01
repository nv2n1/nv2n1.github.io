---
title: "StringLabels(3)"
name: "stringlabels"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringlabels/"
description: "StringLabels – Strings."
---

<p>StringLabels – Strings.</p> <h2>Module</h2>
<p>Module StringLabels</p> <h2>Documentation</h2>
<p>Module <b>StringLabels</b> <br/> : <b>sig end</b></p>

<p>Strings.</p>
<p>A string <b>s</b> of length <b>n</b> is an indexable and immutable sequence of <b>n</b> bytes. For historical reasons these bytes are referred to as characters.</p>
<p>The semantics of string functions is defined in terms of indices and positions. These are depicted and described as follows.</p>
<p>positions 0 1 2 3 4 n-1 n +---+---+---+---+ +-----+ indices | 0 | 1 | 2 | 3 | ... | n-1 | +---+---+---+---+ +-----+</p>
<p>-An index <b>i</b> of <b>s</b> is an integer in the range [ <b>0</b> ; <b>n-1</b> ]. It represents the <b>i</b> th byte (character) of <b>s</b> which can be accessed using the constant time string indexing operator <b>s.[i]</b> .</p>
<p>-A position <b>i</b> of <b>s</b> is an integer in the range [ <b>0</b> ; <b>n</b> ]. It represents either the point at the beginning of the string, or the point between two indices, or the point at the end of the string. The <b>i</b> th byte index is between position <b>i</b> and <b>i+1</b> .</p>

<p>Two integers <b>start</b> and <b>len</b> are said to define a valid substring of <b>s</b> if <b>len &gt;= 0</b> and <b>start</b> , <b>start+len</b> are positions of <b>s</b> .</p>
<p>Unicode text. Strings being arbitrary sequences of bytes, they can hold any kind of textual encoding. However the recommended encoding for storing Unicode text in OCaml strings is UTF-8. This is the encoding used by Unicode escapes in string literals. For example the string <b>&quot;\u{1F42B}&quot;</b> is the UTF-8 encoding of the Unicode character U+1F42B.</p>
<p>Past mutability. Before OCaml 4.02, strings used to be modifiable in place like <b>Bytes.t</b> mutable sequences of bytes. OCaml 4 had various compiler flags and configuration options to support the transition period from mutable to immutable strings. Those options are no longer available, and strings are now always immutable.</p>
<p>The labeled version of this module can be used as described in the <b>StdLabels</b> module.</p>

 <h3>Strings</h3>
<p><i>type t</i> = <b>string</b></p>

<p>The type for strings.</p>

<p><i>val make</i> : <b>int -&gt; char -&gt; string</b></p>

<p><b>make n c</b> is a string of length <b>n</b> with each index holding the character <b>c</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt;</b> <b>Sys.max_string_length</b> .</p>

<p><i>val init</i> : <b>int -&gt; f:(int -&gt; char) -&gt; string</b></p>

<p><b>init n ~f</b> is a string of length <b>n</b> with index <b>i</b> holding the character <b>f i</b> (called in increasing index order).</p>

<p><b>Since</b> 4.02</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt;</b> <b>Sys.max_string_length</b> .</p>

<p><i>val empty</i> : <b>string</b></p>
<p>The empty string.</p>

<p><b>Since</b> 4.13</p>

<p><i>val length</i> : <b>string -&gt; int</b></p>

<p><b>length s</b> is the length (number of bytes/characters) of <b>s</b> .</p>

<p><i>val get</i> : <b>string -&gt; int -&gt; char</b></p>

<p><b>get s i</b> is the character at index <b>i</b> in <b>s</b> . This is the same as writing <b>s.[i]</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>i</b> not an index of <b>s</b> .</p>

<p><i>val of_bytes</i> : <b>bytes -&gt; string</b></p>
<p>Return a new string that contains the same bytes as the given byte sequence.</p>

<p><b>Since</b> 4.13</p>

<p><i>val to_bytes</i> : <b>string -&gt; bytes</b></p>
<p>Return a new byte sequence that contains the same bytes as the given string.</p>

<p><b>Since</b> 4.13</p>

<p><i>val blit</i> : <b>src:string -&gt; src_pos:int -&gt; dst:bytes -&gt; dst_pos:int -&gt; len:int -&gt; unit</b></p>
<p>Same as <b>Bytes.blit_string</b> which should be preferred.</p>

 <h3>Concatenating</h3>
<p>Note. The <b>(^)</b> binary operator concatenates two strings.</p>
<p><i>val concat</i> : <b>sep:string -&gt; string list -&gt; string</b></p>

<p><b>concat ~sep ss</b> concatenates the list of strings <b>ss</b> , inserting the separator string <b>sep</b> between each.</p>

<p><b>Raises Invalid_argument</b> if the result is longer than <b>Sys.max_string_length</b> bytes.</p>

<p><i>val cat</i> : <b>string -&gt; string -&gt; string</b></p>

<p><b>cat s1 s2</b> concatenates s1 and s2 ( <b>s1 ^ s2</b> ).</p>

<p><b>Since</b> 4.13</p>

<p><b>Raises Invalid_argument</b> if the result is longer than <b>Sys.max_string_length</b> bytes.</p>

 <h3>Predicates and comparisons</h3>
<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>

<p><b>equal s0 s1</b> is <b>true</b> if and only if <b>s0</b> and <b>s1</b> are character-wise equal.</p>

<p><b>Since</b> 4.05</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>

<p><b>compare s0 s1</b> sorts <b>s0</b> and <b>s1</b> in lexicographical order. <b>compare</b> behaves like <b>compare</b> on strings but may be more efficient.</p>

<p><i>val starts_with</i> : <b>prefix:string -&gt; string -&gt; bool</b></p>

<p><b>starts_with</b> <b>~prefix s</b> is <b>true</b> if and only if <b>s</b> starts with <b>prefix</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val ends_with</i> : <b>suffix:string -&gt; string -&gt; bool</b></p>

<p><b>ends_with</b> <b>~suffix s</b> is <b>true</b> if and only if <b>s</b> ends with <b>suffix</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val contains_from</i> : <b>string -&gt; int -&gt; char -&gt; bool</b></p>

<p><b>contains_from s start c</b> is <b>true</b> if and only if <b>c</b> appears in <b>s</b> after position <b>start</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>start</b> is not a valid position in <b>s</b> .</p>

<p><i>val rcontains_from</i> : <b>string -&gt; int -&gt; char -&gt; bool</b></p>

<p><b>rcontains_from s stop c</b> is <b>true</b> if and only if <b>c</b> appears in <b>s</b> before position <b>stop+1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>stop &lt; 0</b> or <b>stop+1</b> is not a valid position in <b>s</b> .</p>

<p><i>val contains</i> : <b>string -&gt; char -&gt; bool</b></p>

<p><b>contains s c</b> is <b>String.contains_from</b> <b>s 0 c</b> .</p>

 <h3>Extracting substrings</h3>
<p><i>val sub</i> : <b>string -&gt; pos:int -&gt; len:int -&gt; string</b></p>

<p><b>sub s ~pos ~len</b> is a string of length <b>len</b> , containing the substring of <b>s</b> that starts at position <b>pos</b> and has length <b>len</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid substring of <b>s</b> .</p>

<p><i>val split_on_char</i> : <b>sep:char -&gt; string -&gt; string list</b></p>

<p><b>split_on_char ~sep s</b> is the list of all (possibly empty) substrings of <b>s</b> that are delimited by the character <b>sep</b> . If <b>s</b> is empty, the result is the singleton list <b>[&quot;&quot;]</b> .</p>
<p>The function's result is specified by the following invariants:</p>
<p>-The list is not empty.</p>
<p>-Concatenating its elements using <b>sep</b> as a separator returns a string equal to the input ( <b>concat (make 1 sep)</b> <br/> (split_on_char sep s) = s ).</p>
<p>-No string in the result contains the <b>sep</b> character.</p>

<p><b>Since</b> 4.05</p>

 <h3>Transforming</h3>
<p><i>val map</i> : <b>f:(char -&gt; char) -&gt; string -&gt; string</b></p>

<p><b>map f s</b> is the string resulting from applying <b>f</b> to all the characters of <b>s</b> in increasing order.</p>

<p><b>Since</b> 4.00</p>

<p><i>val mapi</i> : <b>f:(int -&gt; char -&gt; char) -&gt; string -&gt; string</b></p>

<p><b>mapi ~f s</b> is like <b>StringLabels.map</b> but the index of the character is also passed to <b>f</b> .</p>

<p><b>Since</b> 4.02</p>

<p><i>val fold_left</i> : <b>f:('acc -&gt; char -&gt; 'acc) -&gt; init:'acc -&gt; string -&gt; 'acc</b></p>

<p><b>fold_left f x s</b> computes <b>f (... (f (f x s.[0]) s.[1]) ...) s.[n-1]</b> , where <b>n</b> is the length of the string <b>s</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val fold_right</i> : <b>f:(char -&gt; 'acc -&gt; 'acc) -&gt; string -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>fold_right f s x</b> computes <b>f s.[0] (f s.[1] ( ... (f s.[n-1] x) ...))</b> , where <b>n</b> is the length of the string <b>s</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val for_all</i> : <b>f:(char -&gt; bool) -&gt; string -&gt; bool</b></p>

<p><b>for_all p s</b> checks if all characters in <b>s</b> satisfy the predicate <b>p</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val exists</i> : <b>f:(char -&gt; bool) -&gt; string -&gt; bool</b></p>

<p><b>exists p s</b> checks if at least one character of <b>s</b> satisfies the predicate <b>p</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val trim</i> : <b>string -&gt; string</b></p>

<p><b>trim s</b> is <b>s</b> without leading and trailing whitespace. Whitespace characters are: <b>' '</b> , <b>'\x0C'</b> (form feed), <b>'\n'</b> , <b>'\r'</b> , and <b>'\t'</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>val escaped</i> : <b>string -&gt; string</b></p>

<p><b>escaped s</b> is <b>s</b> with special characters represented by escape sequences, following the lexical conventions of OCaml.</p>
<p>All characters outside the US-ASCII printable range [0x20;0x7E] are escaped, as well as backslash (0x2F) and double-quote (0x22).</p>
<p>The function <b>Scanf.unescaped</b> is a left inverse of <b>escaped</b> , i.e. <b>Scanf.unescaped (escaped s) = s</b> for any string <b>s</b> (unless <b>escaped s</b> fails).</p>

<p><b>Raises Invalid_argument</b> if the result is longer than <b>Sys.max_string_length</b> bytes.</p>

<p><i>val uppercase_ascii</i> : <b>string -&gt; string</b></p>

<p><b>uppercase_ascii s</b> is <b>s</b> with all lowercase letters translated to uppercase, using the US-ASCII character set.</p>

<p><b>Since</b> 4.05</p>

<p><i>val lowercase_ascii</i> : <b>string -&gt; string</b></p>

<p><b>lowercase_ascii s</b> is <b>s</b> with all uppercase letters translated to lowercase, using the US-ASCII character set.</p>

<p><b>Since</b> 4.05</p>

<p><i>val capitalize_ascii</i> : <b>string -&gt; string</b></p>

<p><b>capitalize_ascii s</b> is <b>s</b> with the first character set to uppercase, using the US-ASCII character set.</p>

<p><b>Since</b> 4.05</p>

<p><i>val uncapitalize_ascii</i> : <b>string -&gt; string</b></p>

<p><b>uncapitalize_ascii s</b> is <b>s</b> with the first character set to lowercase, using the US-ASCII character set.</p>

<p><b>Since</b> 4.05</p>

 <h3>Traversing</h3>
<p><i>val iter</i> : <b>f:(char -&gt; unit) -&gt; string -&gt; unit</b></p>

<p><b>iter ~f s</b> applies function <b>f</b> in turn to all the characters of <b>s</b> . It is equivalent to <b>f s.[0]; f s.[1]; ...; f s.[length s - 1]; ()</b> .</p>

<p><i>val iteri</i> : <b>f:(int -&gt; char -&gt; unit) -&gt; string -&gt; unit</b></p>

<p><b>iteri</b> is like <b>StringLabels.iter</b> , but the function is also given the corresponding character index.</p>

<p><b>Since</b> 4.00</p>

 <h3>Searching</h3>
<p><i>val index_from</i> : <b>string -&gt; int -&gt; char -&gt; int</b></p>

<p><b>index_from s i c</b> is the index of the first occurrence of <b>c</b> in <b>s</b> after position <b>i</b> .</p>

<p><b>Raises Not_found</b> if <b>c</b> does not occur in <b>s</b> after position <b>i</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>i</b> is not a valid position in <b>s</b> .</p>

<p><i>val index_from_opt</i> : <b>string -&gt; int -&gt; char -&gt; int option</b></p>

<p><b>index_from_opt s i c</b> is the index of the first occurrence of <b>c</b> in <b>s</b> after position <b>i</b> (if any).</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if <b>i</b> is not a valid position in <b>s</b> .</p>

<p><i>val rindex_from</i> : <b>string -&gt; int -&gt; char -&gt; int</b></p>

<p><b>rindex_from s i c</b> is the index of the last occurrence of <b>c</b> in <b>s</b> before position <b>i+1</b> .</p>

<p><b>Raises Not_found</b> if <b>c</b> does not occur in <b>s</b> before position <b>i+1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>i+1</b> is not a valid position in <b>s</b> .</p>

<p><i>val rindex_from_opt</i> : <b>string -&gt; int -&gt; char -&gt; int option</b></p>

<p><b>rindex_from_opt s i c</b> is the index of the last occurrence of <b>c</b> in <b>s</b> before position <b>i+1</b> (if any).</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if <b>i+1</b> is not a valid position in <b>s</b> .</p>

<p><i>val index</i> : <b>string -&gt; char -&gt; int</b></p>

<p><b>index s c</b> is <b>String.index_from</b> <b>s 0 c</b> .</p>

<p><i>val index_opt</i> : <b>string -&gt; char -&gt; int option</b></p>

<p><b>index_opt s c</b> is <b>String.index_from_opt</b> <b>s 0 c</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val rindex</i> : <b>string -&gt; char -&gt; int</b></p>

<p><b>rindex s c</b> is <b>String.rindex_from</b> <b>s (length s - 1) c</b> .</p>

<p><i>val rindex_opt</i> : <b>string -&gt; char -&gt; int option</b></p>

<p><b>rindex_opt s c</b> is <b>String.rindex_from_opt</b> <b>s (length s - 1) c</b> .</p>

<p><b>Since</b> 4.05</p>

 <h3>Strings and Sequences</h3>
<p><i>val to_seq</i> : <b>t -&gt; char Seq.t</b></p>

<p><b>to_seq s</b> is a sequence made of the string's characters in increasing order.</p>

<p><b>Since</b> 4.07</p>

<p><i>val to_seqi</i> : <b>t -&gt; (int * char) Seq.t</b></p>

<p><b>to_seqi s</b> is like <b>StringLabels.to_seq</b> but also tuples the corresponding index.</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>char Seq.t -&gt; t</b></p>

<p><b>of_seq s</b> is a string made of the sequence's characters.</p>

<p><b>Since</b> 4.07</p>

 <h3>UTF decoding and validations</h3> <h3>UTF-8</h3>
<p><i>val get_utf_8_uchar</i> : <b>t -&gt; int -&gt; Uchar.utf_decode</b></p>

<p><b>get_utf_8_uchar b i</b> decodes an UTF-8 character at index <b>i</b> in <b>b</b> .</p>

<p><i>val is_valid_utf_8</i> : <b>t -&gt; bool</b></p>

<p><b>is_valid_utf_8 b</b> is <b>true</b> if and only if <b>b</b> contains valid UTF-8 data.</p>

 <h3>UTF-16BE</h3>
<p><i>val get_utf_16be_uchar</i> : <b>t -&gt; int -&gt; Uchar.utf_decode</b></p>

<p><b>get_utf_16be_uchar b i</b> decodes an UTF-16BE character at index <b>i</b> in <b>b</b> .</p>

<p><i>val is_valid_utf_16be</i> : <b>t -&gt; bool</b></p>

<p><b>is_valid_utf_16be b</b> is <b>true</b> if and only if <b>b</b> contains valid UTF-16BE data.</p>

 <h3>UTF-16LE</h3>
<p><i>val get_utf_16le_uchar</i> : <b>t -&gt; int -&gt; Uchar.utf_decode</b></p>

<p><b>get_utf_16le_uchar b i</b> decodes an UTF-16LE character at index <b>i</b> in <b>b</b> .</p>

<p><i>val is_valid_utf_16le</i> : <b>t -&gt; bool</b></p>

<p><b>is_valid_utf_16le b</b> is <b>true</b> if and only if <b>b</b> contains valid UTF-16LE data.</p>

 <h3>Spellchecking</h3>
<p><i>val edit_distance</i> : <b>?limit:int -&gt; t -&gt; t -&gt; int</b></p>

<p><b>edit_distance s0 s1</b> is the number of single character edits (understood as insertion, deletion, substitution, transposition) that are needed to change <b>s0</b> into <b>s1</b> .</p>
<p>If <b>limit</b> is provided the function returns with <b>limit</b> as soon as it was determined that <b>s0</b> and <b>s1</b> have distance of at least <b>limit</b> . This is faster if you have a fixed limit, for example for spellchecking.</p>
<p>The function assumes the strings are UTF-8 encoded and uses <b>Uchar.t</b> for the notion of character. Decoding errors are replaced by <b>Uchar.rep</b> . Normalizing the strings to NFC gives better results.</p>
<p>Note. This implements the simpler Optimal String Alignement (OSA) distance, not the Damerau-Levenshtein distance. With this function <b>&quot;ca&quot;</b> and <b>&quot;abc&quot;</b> have a distance of 3 not 2.</p>

<p><b>Since</b> 5.4</p>

<p><i>val spellcheck</i> : <b>?max_dist:(string -&gt; int) -&gt;</b> <b>((string -&gt; unit) -&gt; unit) -&gt; string -&gt; string list</b></p>

<p><b>spellcheck iter_dict s</b> are the strings enumerated by the iterator <b>iter_dict</b> whose <b>StringLabels.edit_distance</b> to <b>s</b> is the smallest and at most <b>max_dist s</b> . If multiple corrections are returned their order is as found in <b>iter_dict</b> . The default <b>max_dist s</b> is:</p>

<p>- <b>0</b> if <b>s</b> has 0 to 2 Unicode characters.</p>
<p>- <b>1</b> if <b>s</b> has 3 to 4 Unicode characters.</p>
<p>- <b>2</b> otherwise.</p>

<p>If your dictionary is a list <b>l</b> , a suitable <b>iter_dict</b> is given by <b>(fun yield -&gt; List.iter yield l)</b> .</p>
<p>All strings are assumed to be UTF-8 encoded, decoding errors are replaced by <b>Uchar.rep</b> characters.</p>

<p><b>Since</b> 5.4</p>

 <h3>Binary decoding of integers</h3>
<p>The functions in this section binary decode integers from strings.</p>
<p>All following functions raise <b>Invalid_argument</b> if the characters needed at index <b>i</b> to decode the integer are not available.</p>
<p>Little-endian (resp. big-endian) encoding means that least (resp. most) significant bytes are stored first. Big-endian is also known as network byte order. Native-endian encoding is either little-endian or big-endian depending on <b>Sys.big_endian</b> .</p>
<p>32-bit and 64-bit integers are represented by the <b>int32</b> and <b>int64</b> types, which can be interpreted either as signed or unsigned numbers.</p>
<p>8-bit and 16-bit integers are represented by the <b>int</b> type, which has more bits than the binary encoding. These extra bits are sign-extended (or zero-extended) for functions which decode 8-bit or 16-bit integers and represented them with <b>int</b> values.</p>
<p><i>val get_uint8</i> : <b>string -&gt; int -&gt; int</b></p>

<p><b>get_uint8 b i</b> is <b>b</b> 's unsigned 8-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int8</i> : <b>string -&gt; int -&gt; int</b></p>

<p><b>get_int8 b i</b> is <b>b</b> 's signed 8-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_uint16_ne</i> : <b>string -&gt; int -&gt; int</b></p>

<p><b>get_uint16_ne b i</b> is <b>b</b> 's native-endian unsigned 16-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_uint16_be</i> : <b>string -&gt; int -&gt; int</b></p>

<p><b>get_uint16_be b i</b> is <b>b</b> 's big-endian unsigned 16-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_uint16_le</i> : <b>string -&gt; int -&gt; int</b></p>

<p><b>get_uint16_le b i</b> is <b>b</b> 's little-endian unsigned 16-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int16_ne</i> : <b>string -&gt; int -&gt; int</b></p>

<p><b>get_int16_ne b i</b> is <b>b</b> 's native-endian signed 16-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int16_be</i> : <b>string -&gt; int -&gt; int</b></p>

<p><b>get_int16_be b i</b> is <b>b</b> 's big-endian signed 16-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int16_le</i> : <b>string -&gt; int -&gt; int</b></p>

<p><b>get_int16_le b i</b> is <b>b</b> 's little-endian signed 16-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int32_ne</i> : <b>string -&gt; int -&gt; int32</b></p>

<p><b>get_int32_ne b i</b> is <b>b</b> 's native-endian 32-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val hash</i> : <b>t -&gt; int</b></p>
<p>An unseeded hash function for strings, with the same output value as <b>Hashtbl.hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.Make</b> .</p>

<p><b>Since</b> 5.0</p>

<p><i>val seeded_hash</i> : <b>int -&gt; t -&gt; int</b></p>
<p>A seeded hash function for strings, with the same output value as <b>Hashtbl.seeded_hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 5.0</p>

<p><i>val get_int32_be</i> : <b>string -&gt; int -&gt; int32</b></p>

<p><b>get_int32_be b i</b> is <b>b</b> 's big-endian 32-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int32_le</i> : <b>string -&gt; int -&gt; int32</b></p>

<p><b>get_int32_le b i</b> is <b>b</b> 's little-endian 32-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int64_ne</i> : <b>string -&gt; int -&gt; int64</b></p>

<p><b>get_int64_ne b i</b> is <b>b</b> 's native-endian 64-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int64_be</i> : <b>string -&gt; int -&gt; int64</b></p>

<p><b>get_int64_be b i</b> is <b>b</b> 's big-endian 64-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val get_int64_le</i> : <b>string -&gt; int -&gt; int64</b></p>

<p><b>get_int64_le b i</b> is <b>b</b> 's little-endian 64-bit integer starting at character index <b>i</b> .</p>

<p><b>Since</b> 4.13</p>
