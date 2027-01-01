---
title: "Misc(3)"
name: "misc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misc/"
description: "Misc – Miscellaneous useful types and functions"
---

<p>Misc – Miscellaneous useful types and functions</p> <h2>Module</h2>
<p>Module Misc</p> <h2>Documentation</h2>
<p>Module <b>Misc</b> <br/> : <b>sig end</b></p>

<p>Miscellaneous useful types and functions</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

 <h3>Reporting fatal errors</h3>
<p><i>val fatal_error</i> : <b>string -&gt; 'a</b></p>
<p>Raise the <b>Fatal_error</b> exception with the given string.</p>

<p><i>val fatal_errorf</i> : <b>('a, Format.formatter, unit, 'b) format4 -&gt; 'a</b></p>
<p>Format the arguments according to the given format string and raise <b>Fatal_error</b> with the resulting string.</p>

<p><i>exception Fatal_error</i></p>

 <h3>Exceptions and finalization</h3>
<p><i>val try_finally</i> : <b>?always:(unit -&gt; unit) -&gt; ?exceptionally:(unit -&gt; unit) -&gt; (unit -&gt; 'a) -&gt; 'a</b></p>

<p><b>try_finally work ~always ~exceptionally</b> is designed to run code in <b>work</b> that may fail with an exception, and has two kind of cleanup routines: <b>always</b> , that must be run after any execution of the function (typically, freeing system resources), and <b>exceptionally</b> , that should be run only if <b>work</b> or <b>always</b> failed with an exception (typically, undoing user-visible state changes that would only make sense if the function completes correctly). For example:</p>

<pre>      let objfile = outputprefix ^ &quot;.cmo&quot; in
      let oc = open_out_bin objfile in
      Misc.try_finally
        (fun () -&gt;
           bytecode
           ++ Timings.(accumulate_time (Generate sourcefile))
               (Emitcode.to_file oc modulename objfile);
           Warnings.check_fatal ())
        ~always:(fun () -&gt; close_out oc)
        ~exceptionally:(fun _exn -&gt; remove_file objfile);
    
</pre>
<p>If <b>exceptionally</b> fail with an exception, it is propagated as usual.</p>
<p>If <b>always</b> or <b>exceptionally</b> use exceptions internally for control-flow but do not raise, then <b>try_finally</b> is careful to preserve any exception backtrace coming from <b>work</b> or <b>always</b> for easier debugging.</p>

<p><i>val reraise_preserving_backtrace</i> : <b>exn -&gt; (unit -&gt; unit) -&gt; 'a</b></p>

<p><b>reraise_preserving_backtrace e f</b> is (f (); raise e) except that the current backtrace is preserved, even if <b>f</b> uses exceptions internally.</p>

 <h3>List operations</h3>
<p><i>val map_end</i> : <b>('a -&gt; 'b) -&gt; 'a list -&gt; 'b list -&gt; 'b list</b></p>

<p><b>map_end f l t</b> is <b>map f l @ t</b> , just more efficient.</p>

<p><i>val rev_map_end</i> : <b>('a -&gt; 'b) -&gt; 'a list -&gt; 'b list -&gt; 'b list</b></p>

<p><b>map_end f l t</b> is <b>map f (rev l) @ t</b> , just more efficient.</p>

<p><i>val map_left_right</i> : <b>('a -&gt; 'b) -&gt; 'a list -&gt; 'b list</b></p>
<p>Like <b>List.map</b> , with guaranteed left-to-right evaluation order</p>

<p><i>val for_all2</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a list -&gt; 'b list -&gt; bool</b></p>
<p>Same as <b>List.for_all</b> but for a binary predicate. In addition, this <b>for_all2</b> never fails: given two lists with different lengths, it returns false.</p>

<p><i>val replicate_list</i> : <b>'a -&gt; int -&gt; 'a list</b></p>

<p><b>replicate_list elem n</b> is the list with <b>n</b> elements all identical to <b>elem</b> .</p>

<p><i>val list_remove</i> : <b>'a -&gt; 'a list -&gt; 'a list</b></p>

<p><b>list_remove x l</b> returns a copy of <b>l</b> with the first element equal to <b>x</b> removed.</p>

<p><i>val split_last</i> : <b>'a list -&gt; 'a list * 'a</b></p>
<p>Return the last element and the other elements of the given list.</p>

<p><i>val repeated_label</i> : <b>(string option * 'a) list -&gt; string option</b></p>
<p>Detects a repeated label - for use with labeled tuples.</p>

 <h3>Hash table operations</h3>
<p><i>val create_hashtable</i> : <b>int -&gt; ('a * 'b) list -&gt; ('a, 'b) Hashtbl.t</b></p>
<p>Create a hashtable with the given initial size and fills it with the given bindings.</p>

 <h3>Extensions to the standard library</h3>
<p><i>module Stdlib :</i> <b>sig end</b></p>

 <h3>Operations on files and file paths</h3>
<p><i>val find_in_path</i> : <b>string list -&gt; string -&gt; string</b></p>
<p>Search a file in a list of directories.</p>

<p><i>val find_in_path_rel</i> : <b>string list -&gt; string -&gt; string</b></p>
<p>Search a relative file in a list of directories.</p>

<p><i>val normalized_unit_filename</i> : <b>string -&gt; (string, string) Result.t</b></p>
<p>Normalize file name <b>Foo.ml</b> to <b>foo.ml</b> , using NFC and case-folding. Return <b>Error</b> if the input is not a valid utf-8 byte sequence</p>

<p><i>val find_in_path_normalized</i> : <b>string list -&gt; string -&gt; string</b></p>
<p>Same as <b>Misc.find_in_path_rel</b> , but search also for normalized unit filename, i.e. if name is <b>Foo.ml</b> , allow <b>/path/Foo.ml</b> and <b>/path/foo.ml</b> to match.</p>

<p><i>val remove_file</i> : <b>string -&gt; unit</b></p>
<p>Delete the given file if it exists and is a regular file. Does nothing for other kinds of files. Never raises an error.</p>

<p><i>val expand_directory</i> : <b>string -&gt; string -&gt; string</b></p>

<p><b>expand_directory alt file</b> eventually expands a <b>+</b> at the beginning of file into <b>alt</b> (an alternate root directory)</p>

<p><i>val split_path_contents</i> : <b>?sep:char -&gt; string -&gt; string list</b></p>

<p><b>split_path_contents ?sep s</b> interprets <b>s</b> as the value of a &quot;PATH&quot;-like variable and returns the corresponding list of directories. <b>s</b> is split using the platform-specific delimiter, or <b>~sep</b> if it is passed.</p>
<p>Returns the empty list if <b>s</b> is empty.</p>

<p><i>val copy_file</i> : <b>in_channel -&gt; out_channel -&gt; unit</b></p>

<p><b>copy_file ic oc</b> reads the contents of file <b>ic</b> and copies them to <b>oc</b> . It stops when encountering EOF on <b>ic</b> .</p>

<p><i>val copy_file_chunk</i> : <b>in_channel -&gt; out_channel -&gt; int -&gt; unit</b></p>

<p><b>copy_file_chunk ic oc n</b> reads <b>n</b> bytes from <b>ic</b> and copies them to <b>oc</b> . It raises <b>End_of_file</b> when encountering EOF on <b>ic</b> .</p>

<p><i>val string_of_file</i> : <b>in_channel -&gt; string</b></p>

<p><b>string_of_file ic</b> reads the contents of file <b>ic</b> and copies them to a string. It stops when encountering EOF on <b>ic</b> .</p>

<p><i>val output_to_file_via_temporary</i> : <b>?mode:open_flag list -&gt;</b> <b>string -&gt; (string -&gt; out_channel -&gt; 'a) -&gt; 'a</b></p>
<p>Produce output in temporary file, then rename it (as atomically as possible) to the desired output file name. <b>output_to_file_via_temporary filename fn</b> opens a temporary file which is passed to <b>fn</b> (name + output channel). When <b>fn</b> returns, the channel is closed and the temporary file is renamed to <b>filename</b> .</p>

<p><i>val protect_writing_to_file</i> : <b>filename:string -&gt; f:(out_channel -&gt; 'a) -&gt; 'a</b></p>
<p>Open the given <b>filename</b> for writing (in binary mode), pass the <b>out_channel</b> to the given function, then close the channel. If the function raises an exception then <b>filename</b> will be removed.</p>

<p><i>val concat_null_terminated</i> : <b>string list -&gt; string</b></p>

<p><b>concat_null_terminated [x1;x2; ... xn]</b> is <b>x1 ^ &quot;\000&quot; ^ x2 ^ &quot;\000&quot; ^ ... ^ xn ^ &quot;\000&quot;</b></p>

<p><i>val split_null_terminated</i> : <b>string -&gt; string list</b></p>

<p><b>split_null_terminated s</b> is similar <b>String.split_on_char '\000'</b> but ignores the trailing separator, if any</p>

<p><i>val chop_extensions</i> : <b>string -&gt; string</b></p>
<p>Return the given file name without its extensions. The extensions is the longest suffix starting with a period and not including a directory separator, <b>.xyz.uvw</b> for instance.</p>
<p>Return the given name if it does not contain an extension.</p>

 <h3>Integer operations</h3>
<p><i>val log2</i> : <b>int -&gt; int</b></p>

<p><b>log2 n</b> returns <b>s</b> such that <b>n = 1 lsl s</b> if <b>n</b> is a power of 2</p>

<p><i>val align</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>align n a</b> rounds <b>n</b> upwards to a multiple of <b>a</b> (a power of 2).</p>

<p><i>val no_overflow_add</i> : <b>int -&gt; int -&gt; bool</b></p>

<p><b>no_overflow_add n1 n2</b> returns <b>true</b> if the computation of <b>n1 + n2</b> does not overflow.</p>

<p><i>val no_overflow_sub</i> : <b>int -&gt; int -&gt; bool</b></p>

<p><b>no_overflow_sub n1 n2</b> returns <b>true</b> if the computation of <b>n1 - n2</b> does not overflow.</p>

<p><i>val no_overflow_mul</i> : <b>int -&gt; int -&gt; bool</b></p>

<p><b>no_overflow_mul n1 n2</b> returns <b>true</b> if the computation of <b>n1 * n2</b> does not overflow.</p>

<p><i>val no_overflow_lsl</i> : <b>int -&gt; int -&gt; bool</b></p>

<p><b>no_overflow_lsl n k</b> returns <b>true</b> if the computation of <b>n lsl k</b> does not overflow.</p>

<p><i>val letter_of_int</i> : <b>int -&gt; string</b></p>

<p><i>module Int_literal_converter :</i> <b>sig end</b></p>

<p><i>val find_first_mono</i> : <b>(int -&gt; bool) -&gt; int</b></p>

<p><b>find_first_mono p</b> takes an integer predicate <b>p : int -&gt; bool</b> that we assume: 1. is monotonic on natural numbers: if <b>a &lt;= b</b> then <b>p a</b> implies <b>p b</b> , 2. is satisfied for some natural numbers in range <b>0; max_int</b> (this is equivalent to: <b>p max_int = true</b> ).</p>

<p><b>find_first_mono p</b> is the smallest natural number N that satisfies <b>p</b> , computed in O(log(N)) calls to <b>p</b> .</p>
<p>Our implementation supports two cases where the preconditions on <b>p</b> are not respected:</p>
<p>-If <b>p</b> is always <b>false</b> , we silently return <b>max_int</b> instead of looping or crashing.</p>
<p>-If <b>p</b> is non-monotonic but eventually true, we return some satisfying value.</p>

 <h3>String operations</h3>
<p><i>val search_substring</i> : <b>string -&gt; string -&gt; int -&gt; int</b></p>

<p><b>search_substring pat str start</b> returns the position of the first occurrence of string <b>pat</b> in string <b>str</b> . Search starts at offset <b>start</b> in <b>str</b> . Raise <b>Not_found</b> if <b>pat</b> does not occur.</p>

<p><i>val replace_substring</i> : <b>before:string -&gt; after:string -&gt; string -&gt; string</b></p>

<p><b>replace_substring ~before ~after str</b> replaces all occurrences of <b>before</b> with <b>after</b> in <b>str</b> and returns the resulting string.</p>

<p><i>val rev_split_words</i> : <b>string -&gt; string list</b></p>

<p><b>rev_split_words s</b> splits <b>s</b> in blank-separated words, and returns the list of words in reverse order.</p>

<p><i>val cut_at</i> : <b>string -&gt; char -&gt; string * string</b></p>

<p><b>String.cut_at s c</b> returns a pair containing the sub-string before the first occurrence of <b>c</b> in <b>s</b> , and the sub-string after the first occurrence of <b>c</b> in <b>s</b> . <b>let (before, after) = String.cut_at s c in</b> <br/> before ^ String.make 1 c ^ after is the identity if <b>s</b> contains <b>c</b> .</p>
<p>Raise <b>Not_found</b> if the character does not appear in the string</p>

<p><b>Since</b> 4.01</p>

<p><i>val ordinal_suffix</i> : <b>int -&gt; string</b></p>

<p><b>ordinal_suffix n</b> is the appropriate suffix to append to the numeral <b>n</b> as an ordinal number: <b>1</b> -&gt; <b>&quot;st&quot;</b> , <b>2</b> -&gt; <b>&quot;nd&quot;</b> , <b>3</b> -&gt; <b>&quot;rd&quot;</b> , <b>4</b> -&gt; <b>&quot;th&quot;</b> , and so on. Handles larger numbers (e.g., <b>42</b> -&gt; <b>&quot;nd&quot;</b> ) and the numbers 11--13 (which all get <b>&quot;th&quot;</b> ) correctly.</p>

<p><i>val normalise_eol</i> : <b>string -&gt; string</b></p>

<p><b>normalise_eol s</b> returns a fresh copy of <b>s</b> with any '\r' characters removed. Intended for pre-processing text which will subsequently be printed on a channel which performs EOL transformations (i.e. Windows)</p>

<p><i>val delete_eol_spaces</i> : <b>string -&gt; string</b></p>

<p><b>delete_eol_spaces s</b> returns a fresh copy of <b>s</b> with any end of line spaces removed. Intended to normalize the output of the toplevel for tests.</p>

 <h3>Operations on references</h3>
<p><i>type ref_and_value</i> = <br/> | R <b>:</b> <b>'a ref * 'a</b> <b>-&gt;</b> <b>ref_and_value</b></p>

<p><i>val protect_refs</i> : <b>ref_and_value list -&gt; (unit -&gt; 'a) -&gt; 'a</b></p>

<p><b>protect_refs l f</b> temporarily sets <b>r</b> to <b>v</b> for each <b>R (r, v)</b> in <b>l</b> while executing <b>f</b> . The previous contents of the references is restored even if <b>f</b> raises an exception, without altering the exception backtrace.</p>

<p><i>val get_ref</i> : <b>'a list ref -&gt; 'a list</b></p>

<p><b>get_ref lr</b> returns the content of the list reference <b>lr</b> and reset its content to the empty list.</p>

<p><i>val set_or_ignore</i> : <b>('a -&gt; 'b option) -&gt; 'b option ref -&gt; 'a -&gt; unit</b></p>

<p><b>set_or_ignore f opt x</b> sets <b>opt</b> to <b>f x</b> if it returns <b>Some _</b> , or leaves it unmodified if it returns <b>None</b> .</p>

 <h3>Operations on triples and quadruples</h3>
<p><i>val fst3</i> : <b>'a * 'b * 'c -&gt; 'a</b></p>

<p><i>val snd3</i> : <b>'a * 'b * 'c -&gt; 'b</b></p>

<p><i>val thd3</i> : <b>'a * 'b * 'c -&gt; 'c</b></p>

<p><i>val fst4</i> : <b>'a * 'b * 'c * 'd -&gt; 'a</b></p>

<p><i>val snd4</i> : <b>'a * 'b * 'c * 'd -&gt; 'b</b></p>

<p><i>val thd4</i> : <b>'a * 'b * 'c * 'd -&gt; 'c</b></p>

<p><i>val for4</i> : <b>'a * 'b * 'c * 'd -&gt; 'd</b></p>

 <h3>Spell checking and ``did you mean'' suggestions</h3>
<p><i>val edit_distance</i> : <b>string -&gt; string -&gt; int -&gt; int option</b></p>

<p><b>edit_distance a b cutoff</b> computes the edit distance between strings <b>a</b> and <b>b</b> . To help efficiency, it uses a cutoff: if the distance <b>d</b> is smaller than <b>cutoff</b> , it returns <b>Some d</b> , else <b>None</b> .</p>
<p>The distance algorithm currently used is Damerau-Levenshtein: it computes the number of insertion, deletion, substitution of letters, or swapping of adjacent letters to go from one word to the other. The particular algorithm may change in the future.</p>

<p><i>val spellcheck</i> : <b>string list -&gt; string -&gt; string list</b></p>

<p><b>spellcheck env name</b> takes a list of names <b>env</b> that exist in the current environment and an erroneous <b>name</b> , and returns a list of suggestions taken from <b>env</b> , that are close enough to <b>name</b> that it may be a typo for one of them.</p>

<p><i>val align_hint</i> : <b>prefix:string -&gt;</b> <b>main:Format_doc.t -&gt; hint:Format_doc.t -&gt; Format_doc.t * Format_doc.t</b></p>

<p><b>aligned_hint main hint</b> vertically aligns a <b>main</b> message and a hint message. The vertical alignment is controlled by the use of <b>@{&lt;ralign&gt; ...</b> <br/> @} boxes: the start of one box, in either the hint or the main message, will be shifted on the left to ensure that the end of the two boxes are vertically aligned, taking in account a pre-existing <b>prefix</b> before the main message. For instance,</p>
<pre>let main, sub =
  align_hint
    ~prefix:&quot;Error: &quot;
    (doc_printf &quot;@{&lt;ralign&gt;The value @}%a is not an instance variable&quot;
      Style.inline_code &quot;foobar&quot;
    )
    (doc_printf
      &quot;@{&lt;ralign&gt;Did you mean @}%a&quot; Style.inline_code &quot;foobaz&quot;
    ) in
   printf &quot;Error: %a%a&quot; pp_doc main pp_doc sub
</pre>
<p>produces the following text:</p>

<pre>Error:   The value &quot;foobaz&quot; is not an instance variable
Hint: Did you mean &quot;foobar&quot;?
</pre>
<p>where the main message has been shifted to the left to align <b>&quot;foobaz&quot;</b> and <b>&quot;foobar&quot;</b> .</p>

<p><i>val align_error_hint</i> : <b>main:Format_doc.t -&gt; hint:Format_doc.t -&gt; Format_doc.t * Format_doc.t</b></p>
<p>Same as <b>align_hint ~prefix:&quot;Error: &quot;</b></p>

<p><i>val aligned_hint</i> : <b>prefix:string -&gt;</b> <b>Format_doc.formatter -&gt;</b> <b>('a, Format_doc.formatter, unit, Format_doc.t option -&gt; unit) format4 -&gt;</b> <b>'a</b></p>

<p><b>aligned_hint ~prefix fmt ... hint</b> align the potential hint with the main error message generated by the format string <b>fmt</b> before printing the two message.</p>

<p><i>val did_you_mean</i> : <b>?pp:string Format_doc.printer -&gt; string list -&gt; Format_doc.t option</b></p>

<p><b>did_you_mean ~pp choices</b> hints that the user may have meant one of the option in <b>choices</b> .</p>
<p>Each choice is printed with the <b>pp</b> function, or <b>Style.inline_code</b> if <b>pp</b> = <b>None</b> .</p>

<p><i>module Color :</i> <b>sig end</b></p>

 <h3>Color support detection</h3>
 <h3>Styling handling for terminal output</h3>
<p><i>module Style :</i> <b>sig end</b></p>

<p><i>module Error_style :</i> <b>sig end</b></p>

 <h3>Formatted output</h3>
<p><i>val print_if</i> : <b>Format.formatter -&gt;</b> <b>bool ref -&gt; (Format.formatter -&gt; 'a -&gt; unit) -&gt; 'a -&gt; 'a</b></p>

<p><b>print_if ppf flag fmt x</b> prints <b>x</b> with <b>fmt</b> on <b>ppf</b> if <b>b</b> is true.</p>

<p><i>val print_see_manual</i> : <b>int list Format_doc.printer</b></p>
<p>See manual section</p>

 <h3>Displaying configuration variables</h3>
<p><i>val show_config_and_exit</i> : <b>unit -&gt; unit</b></p>
<p>Display the values of all compiler configuration variables from module <b>Config</b> , then exit the program with code 0.</p>

<p><i>val show_config_variable_and_exit</i> : <b>string -&gt; unit</b></p>
<p>Display the value of the given configuration variable, then exit the program with code 0.</p>

 <h3>Handling of build maps</h3>
<p>Build maps cause the compiler to normalize file names embedded in object files, thus leading to more reproducible builds.</p>
<p><i>val get_build_path_prefix_map</i> : <b>unit -&gt; Build_path_prefix_map.map option</b></p>
<p>Returns the map encoded in the <b>BUILD_PATH_PREFIX_MAP</b> environment variable.</p>

<p><i>val debug_prefix_map_flags</i> : <b>unit -&gt; string list</b></p>
<p>Returns the list of <b>--debug-prefix-map</b> flags to be passed to the assembler, built from the <b>BUILD_PATH_PREFIX_MAP</b> environment variable.</p>

 <h3>Handling of magic numbers</h3>
<p><i>module Magic_number :</i> <b>sig end</b></p>

 <h3>Minimal support for Unicode characters in identifiers</h3>
<p>Characters allowed in identifiers are, currently:</p>
<p>-ASCII letters A-Z a-z</p>
<p>-Latin-1 letters (U+00C0 - U+00FF except U+00D7 and U+00F7)</p>
<p>-Character sequences which normalize to the above character under NFC</p>
<p>-digits 0-9, underscore, single quote</p>

<p><i>module Utf8_lexeme :</i> <b>sig end</b></p>

 <h3>Miscellaneous type aliases</h3>
<p><i>type filepath</i> = <b>string</b></p>

<p><i>type modname</i> = <b>string</b></p>

<p><i>type crcs</i> = <b>(modname * Digest.t option) list</b></p>

<p><i>type alerts</i> = <b>string Stdlib.String.Map.t</b></p>
