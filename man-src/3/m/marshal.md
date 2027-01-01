---
title: "Marshal(3)"
name: "marshal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marshal/"
description: "Marshal – Marshaling of data structures."
---

<p>Marshal – Marshaling of data structures.</p> <h2>Module</h2>
<p>Module Marshal</p> <h2>Documentation</h2>
<p>Module <b>Marshal</b> <br/> : <b>sig end</b></p>

<p>Marshaling of data structures.</p>
<p>This module provides functions to encode arbitrary data structures as sequences of bytes, which can then be written on a file or sent over a pipe or network connection. The bytes can then be read back later, possibly in another process, and decoded back into a data structure. The format for the byte sequences is compatible across all machines for a given version of OCaml.</p>
<p>Warning: marshaling is currently not type-safe. The type of marshaled data is not transmitted along the value of the data, making it impossible to check that the data read back possesses the type expected by the context. In particular, the result type of the <b>Marshal.from_*</b> functions is given as <b>'a</b> , but this is misleading: the returned OCaml value does not possess type <b>'a</b> for all <b>'a</b> ; it has one, unique type which cannot be determined at compile-time. The programmer should explicitly give the expected type of the returned value, using the following syntax:</p>
<p>- <b>(Marshal.from_channel chan : type)</b> . Anything can happen at run-time if the object in the file does not belong to the given type.</p>
<p>Values of extensible variant types, for example exceptions (of extensible type <b>exn</b> ), returned by the unmarshaller should not be pattern-matched over through <b>match ... with</b> or <b>try ... with</b> , because unmarshalling does not preserve the information required for matching their constructors. Structural equalities with other extensible variant values does not work either. Most other uses such as Printexc.to_string, will still work as expected.</p>
<p>The representation of marshaled values is not human-readable, and uses bytes that are not printable characters. Therefore, input and output channels used in conjunction with <b>Marshal.to_channel</b> and <b>Marshal.from_channel</b> must be opened in binary mode, using e.g. <b>open_out_bin</b> or <b>open_in_bin</b> ; channels opened in text mode will cause unmarshaling errors on platforms where text channels behave differently than binary channels, e.g. Windows.</p>

<p><i>type extern_flags</i> = <br/> | No_sharing (* Don't preserve sharing <br/> *) <br/> | Closures (* Send function closures <br/> *) <br/> | Compat_32 (* Ensure 32-bit compatibility <br/> *)</p>

<p>The flags to the <b>Marshal.to_*</b> functions below.</p>
<p><i>val to_channel</i> : <b>out_channel -&gt; 'a -&gt; extern_flags list -&gt; unit</b></p>

<p><b>Marshal.to_channel chan v flags</b> writes the representation of <b>v</b> on channel <b>chan</b> . The <b>flags</b> argument is a possibly empty list of flags that governs the marshaling behavior with respect to sharing, functional values, and compatibility between 32- and 64-bit platforms.</p>
<p>If <b>flags</b> does not contain <b>Marshal.No_sharing</b> , circularities and sharing inside the value <b>v</b> are detected and preserved in the sequence of bytes produced. In particular, this guarantees that marshaling always terminates. Sharing between values marshaled by successive calls to <b>Marshal.to_channel</b> is neither detected nor preserved, though. If <b>flags</b> contains <b>Marshal.No_sharing</b> , sharing is ignored. This results in faster marshaling if <b>v</b> contains no shared substructures, but may cause slower marshaling and larger byte representations if <b>v</b> actually contains sharing, or even non-termination if <b>v</b> contains cycles.</p>
<p>If <b>flags</b> does not contain <b>Marshal.Closures</b> , marshaling fails when it encounters a functional value inside <b>v</b> : only 'pure' data structures, containing neither functions nor objects, can safely be transmitted between different programs. If <b>flags</b> contains <b>Marshal.Closures</b> , functional values will be marshaled as a the position in the code of the program together with the values corresponding to the free variables captured in the closure. In this case, the output of marshaling can only be read back in processes that run exactly the same program, with exactly the same compiled code. (This is checked at un-marshaling time, using an MD5 digest of the code transmitted along with the code position.)</p>
<p>The exact definition of which free variables are captured in a closure is not specified and can vary between bytecode and native code (and according to optimization flags). In particular, a function value accessing a global reference may or may not include the reference in its closure. If it does, unmarshaling the corresponding closure will create a new reference, different from the global one.</p>
<p>If <b>flags</b> contains <b>Marshal.Compat_32</b> , marshaling fails when it encounters an integer value outside the range <b>-2</b> ^ <b>30</b> , <b>2</b> ^ <b>30</b> <b>-1</b> of integers that are representable on a 32-bit platform. This ensures that marshaled data generated on a 64-bit platform can be safely read back on a 32-bit platform. If <b>flags</b> does not contain <b>Marshal.Compat_32</b> , integer values outside the range <b>-2</b> ^ <b>30</b> , <b>2</b> ^ <b>30</b> <b>-1</b> are marshaled, and can be read back on a 64-bit platform, but will cause an error at un-marshaling time when read back on a 32-bit platform. The <b>Mashal.Compat_32</b> flag only matters when marshaling is performed on a 64-bit platform; it has no effect if marshaling is performed on a 32-bit platform.</p>

<p><b>Raises Failure</b> if <b>chan</b> is not in binary mode.</p>

<p><i>val to_bytes</i> : <b>'a -&gt; extern_flags list -&gt; bytes</b></p>

<p><b>Marshal.to_bytes v flags</b> returns a byte sequence containing the representation of <b>v</b> . The <b>flags</b> argument has the same meaning as for <b>Marshal.to_channel</b> .</p>

<p><b>Since</b> 4.02</p>

<p><i>val to_string</i> : <b>'a -&gt; extern_flags list -&gt; string</b></p>
<p>Same as <b>to_bytes</b> but return the result as a string instead of a byte sequence.</p>

<p><i>val to_buffer</i> : <b>bytes -&gt; int -&gt; int -&gt; 'a -&gt; extern_flags list -&gt; int</b></p>

<p><b>Marshal.to_buffer buff ofs len v flags</b> marshals the value <b>v</b> , storing its byte representation in the sequence <b>buff</b> , starting at index <b>ofs</b> , and writing at most <b>len</b> bytes. It returns the number of bytes actually written to the sequence. If the byte representation of <b>v</b> does not fit in <b>len</b> characters, the exception <b>Failure</b> is raised.</p>

<p><i>val from_channel</i> : <b>in_channel -&gt; 'a</b></p>

<p><b>Marshal.from_channel chan</b> reads from channel <b>chan</b> the byte representation of a structured value, as produced by one of the <b>Marshal.to_*</b> functions, and reconstructs and returns the corresponding value.</p>

<p><b>Raises End_of_file</b> if <b>chan</b> is already at the end of the file.</p>

<p><b>Raises Failure</b> if the end of the file is reached during unmarshalling itself or if <b>chan</b> is not in binary mode.</p>

<p><i>val from_bytes</i> : <b>bytes -&gt; int -&gt; 'a</b></p>

<p><b>Marshal.from_bytes buff ofs</b> unmarshals a structured value like <b>Marshal.from_channel</b> does, except that the byte representation is not read from a channel, but taken from the byte sequence <b>buff</b> , starting at position <b>ofs</b> . The byte sequence is not mutated.</p>

<p><b>Since</b> 4.02</p>

<p><i>val from_string</i> : <b>string -&gt; int -&gt; 'a</b></p>
<p>Same as <b>from_bytes</b> but take a string as argument instead of a byte sequence.</p>

<p><i>val header_size</i> : <b>int</b></p>
<p>The bytes representing a marshaled value are composed of a fixed-size header and a variable-sized data part, whose size can be determined from the header. <b>Marshal.header_size</b> is the size, in bytes, of the header. <b>Marshal.data_size</b> <b>buff ofs</b> is the size, in bytes, of the data part, assuming a valid header is stored in <b>buff</b> starting at position <b>ofs</b> . Finally, <b>Marshal.total_size</b> <b>buff ofs</b> is the total size, in bytes, of the marshaled value. Both <b>Marshal.data_size</b> and <b>Marshal.total_size</b> raise <b>Failure</b> if <b>buff</b> , <b>ofs</b> does not contain a valid header.</p>
<p>To read the byte representation of a marshaled value into a byte sequence, the program needs to read first <b>Marshal.header_size</b> bytes into the sequence, then determine the length of the remainder of the representation using <b>Marshal.data_size</b> , make sure the sequence is large enough to hold the remaining data, then read it, and finally call <b>Marshal.from_bytes</b> to unmarshal the value.</p>

<p><i>val data_size</i> : <b>bytes -&gt; int -&gt; int</b></p>
<p>See <b>Marshal.header_size</b> .</p>

<p><i>val total_size</i> : <b>bytes -&gt; int -&gt; int</b></p>
<p>See <b>Marshal.header_size</b> .</p>

 <h3>Marshal and domain safety</h3>
<p>Care must be taken when marshaling a mutable value that may be modified by a different domain. Mutating a value that is being marshaled (i.e., turned into a sequence of bytes) is a programming error and might result in surprising values (when unmarshaling) due to tearing, since marshaling involves byte-per-byte copy.</p>
