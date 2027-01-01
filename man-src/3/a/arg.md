---
title: "Arg(3)"
name: "arg"
section: "3"
letter: "a"
url: "/docs/linux/man/3-arg/"
description: "Arg – Parsing of command line arguments."
---

<p>Arg – Parsing of command line arguments.</p> <h2>Module</h2>
<p>Module Arg</p> <h2>Documentation</h2>
<p>Module <b>Arg</b> <br/> : <b>sig end</b></p>

<p>Parsing of command line arguments.</p>
<p>This module provides a general mechanism for extracting options and arguments from the command line to the program. For example:</p>

<pre>     let usage_msg = &quot;append [-verbose] &lt;file1&gt; [&lt;file2&gt;] ... -o &lt;output&gt;&quot;
     let verbose = ref false
     let input_files = ref []
     let output_file = ref &quot;&quot;

     let anon_fun filename =
       input_files := filename::!input_files

     let speclist =
       [(&quot;-verbose&quot;, Arg.Set verbose, &quot;Output debug information&quot;);
        (&quot;-o&quot;, Arg.Set_string output_file, &quot;Set output file name&quot;)]

     let () =
       Arg.parse speclist anon_fun usage_msg;
       (* Main functionality here *)
</pre>
<p>Syntax of command lines: A keyword is a character string starting with a <b>-</b> . An option is a keyword alone or followed by an argument. The types of keywords are: <b>Unit</b> , <b>Bool</b> , <b>Set</b> , <b>Clear</b> , <b>String</b> , <b>Set_string</b> , <b>Int</b> , <b>Set_int</b> , <b>Float</b> , <b>Set_float</b> , <b>Tuple</b> , <b>Symbol</b> , <b>Rest</b> , <b>Rest_all</b> and <b>Expand</b> .</p>

<p><b>Unit</b> , <b>Set</b> and <b>Clear</b> keywords take no argument.</p>
<p>A <b>Rest</b> or <b>Rest_all</b> keyword takes the remainder of the command line as arguments. (More explanations below.)</p>
<p>Every other keyword takes the following word on the command line as argument. For compatibility with GNU getopt_long, <b>keyword=arg</b> is also allowed. Arguments not preceded by a keyword are called anonymous arguments.</p>
<p>Examples ( <b>cmd</b> is assumed to be the command name):</p>
<p>- <b>cmd -flag</b> (a unit option)</p>
<p>- <b>cmd -int 1</b> (an int option with argument <b>1</b> )</p>
<p>- <b>cmd -string foobar</b> (a string option with argument <b>&quot;foobar&quot;</b> )</p>
<p>- <b>cmd -float 12.34</b> (a float option with argument <b>12.34</b> )</p>
<p>- <b>cmd a b c</b> (three anonymous arguments: <b>&quot;a&quot;</b> , <b>&quot;b&quot;</b> , and <b>&quot;c&quot;</b> )</p>
<p>- <b>cmd a b -- c d</b> (two anonymous arguments and a rest option with two arguments)</p>
<p><b>Rest</b> takes a function that is called repeatedly for each remaining command line argument. <b>Rest_all</b> takes a function that is called once, with the list of all remaining arguments.</p>
<p>Note that if no arguments follow a <b>Rest</b> keyword then the function is not called at all whereas the function for a <b>Rest_all</b> keyword is called with an empty list.</p>

<p><b>Alert unsynchronized_access.</b> The Arg module relies on a mutable global state, parsing functions should only be called from a single domain.</p>

<p><i>type spec</i> = <br/> | Unit <b>of</b> <b>(unit -&gt; unit)</b> <i> </i> <br/> (* Call the function with unit argument <br/> *) <br/> | Bool <b>of</b> <b>(bool -&gt; unit)</b> <i> </i> <br/> (* Call the function with a bool argument <br/> *) <br/> | Set <b>of</b> <b>bool ref</b> <i> </i> <br/> (* Set the reference to true <br/> *) <br/> | Clear <b>of</b> <b>bool ref</b> <i> </i> <br/> (* Set the reference to false <br/> *) <br/> | String <b>of</b> <b>(string -&gt; unit)</b> <i> </i> <br/> (* Call the function with a string argument <br/> *) <br/> | Set_string <b>of</b> <b>string ref</b> <i> </i> <br/> (* Set the reference to the string argument <br/> *) <br/> | Int <b>of</b> <b>(int -&gt; unit)</b> <i> </i> <br/> (* Call the function with an int argument <br/> *) <br/> | Set_int <b>of</b> <b>int ref</b> <i> </i> <br/> (* Set the reference to the int argument <br/> *) <br/> | Float <b>of</b> <b>(float -&gt; unit)</b> <i> </i> <br/> (* Call the function with a float argument <br/> *) <br/> | Set_float <b>of</b> <b>float ref</b> <i> </i> <br/> (* Set the reference to the float argument <br/> *) <br/> | Tuple <b>of</b> <b>spec list</b> <i> </i> <br/> (* Take several arguments according to the spec list <br/> *) <br/> | Symbol <b>of</b> <b>string list * (string -&gt; unit)</b> <i> </i> <br/> (* Take one of the symbols as argument and call the function with the symbol <br/> *) <br/> | Rest <b>of</b> <b>(string -&gt; unit)</b> <i> </i> <br/> (* Stop interpreting keywords and call the function with each remaining argument <br/> *) <br/> | Rest_all <b>of</b> <b>(string list -&gt; unit)</b> <i> </i> <br/> (* Stop interpreting keywords and call the function with all remaining arguments <br/> *) <br/> | Expand <b>of</b> <b>(string -&gt; string array)</b> <i> </i> <br/> (* If the remaining arguments to process are of the form <b>[&quot;-foo&quot;; &quot;arg&quot;] @ rest</b> where &quot;foo&quot; is registered as <b>Expand f</b> , then the arguments <b>f &quot;arg&quot; @ rest</b> are processed. Only allowed in <b>parse_and_expand_argv_dynamic</b> . <br/> *)</p>

<p>The concrete type describing the behavior associated with a keyword.</p>

<p><i>type key</i> = <b>string</b></p>

<p><i>type doc</i> = <b>string</b></p>

<p><i>type usage_msg</i> = <b>string</b></p>

<p><i>type anon_fun</i> = <b>string -&gt; unit</b></p>

<p><i>val parse</i> : <b>(key * spec * doc) list -&gt; anon_fun -&gt; usage_msg -&gt; unit</b></p>

<p><b>Arg.parse speclist anon_fun usage_msg</b> parses the command line. <b>speclist</b> is a list of triples <b>(key, spec, doc)</b> . <b>key</b> is the option keyword, it must start with a <b>'-'</b> character. <b>spec</b> gives the option type and the function to call when this option is found on the command line. <b>doc</b> is a one-line description of this option. <b>anon_fun</b> is called on anonymous arguments. The functions in <b>spec</b> and <b>anon_fun</b> are called in the same order as their arguments appear on the command line.</p>
<p>If an error occurs, <b>Arg.parse</b> exits the program, after printing to standard error an error message as follows:</p>
<p>- The reason for the error: unknown option, invalid or missing argument, etc.</p>
<p>- <b>usage_msg</b></p>

<p>- The list of options, each followed by the corresponding <b>doc</b> string. Beware: options that have an empty <b>doc</b> string will not be included in the list.</p>
<p>For the user to be able to specify anonymous arguments starting with a <b>-</b> , include for example <b>(&quot;-&quot;, String anon_fun, doc)</b> in <b>speclist</b> .</p>
<p>By default, <b>parse</b> recognizes two unit options, <b>-help</b> and <b>--help</b> , which will print to standard output <b>usage_msg</b> and the list of options, and exit the program. You can override this behaviour by specifying your own <b>-help</b> and <b>--help</b> options in <b>speclist</b> .</p>

<p><i>val parse_dynamic</i> : <b>(key * spec * doc) list ref -&gt;</b> <b>anon_fun -&gt; usage_msg -&gt; unit</b></p>
<p>Same as <b>Arg.parse</b> , except that the <b>speclist</b> argument is a reference and may be updated during the parsing. A typical use for this feature is to parse command lines of the form:</p>
<p>- command subcommand <b>options</b> where the list of options depends on the value of the subcommand argument.</p>

<p><b>Since</b> 4.01</p>

<p><i>val parse_argv</i> : <b>?current:int ref -&gt;</b> <b>string array -&gt;</b> <b>(key * spec * doc) list -&gt; anon_fun -&gt; usage_msg -&gt; unit</b></p>

<p><b>Arg.parse_argv ~current args speclist anon_fun usage_msg</b> parses the array <b>args</b> as if it were the command line. It uses and updates the value of <b>~current</b> (if given), or <b>Arg.current</b> . You must set it before calling <b>parse_argv</b> . The initial value of <b>current</b> is the index of the program name (argument 0) in the array. If an error occurs, <b>Arg.parse_argv</b> raises <b>Arg.Bad</b> with the error message as argument. If option <b>-help</b> or <b>--help</b> is given, <b>Arg.parse_argv</b> raises <b>Arg.Help</b> with the help message as argument.</p>

<p><i>val parse_argv_dynamic</i> : <b>?current:int ref -&gt;</b> <b>string array -&gt;</b> <b>(key * spec * doc) list ref -&gt;</b> <b>anon_fun -&gt; string -&gt; unit</b></p>
<p>Same as <b>Arg.parse_argv</b> , except that the <b>speclist</b> argument is a reference and may be updated during the parsing. See <b>Arg.parse_dynamic</b> .</p>

<p><b>Since</b> 4.01</p>

<p><i>val parse_and_expand_argv_dynamic</i> : <b>int ref -&gt;</b> <b>string array ref -&gt;</b> <b>(key * spec * doc) list ref -&gt;</b> <b>anon_fun -&gt; string -&gt; unit</b></p>
<p>Same as <b>Arg.parse_argv_dynamic</b> , except that the <b>argv</b> argument is a reference and may be updated during the parsing of <b>Expand</b> arguments. See <b>Arg.parse_argv_dynamic</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val parse_expand</i> : <b>(key * spec * doc) list -&gt; anon_fun -&gt; usage_msg -&gt; unit</b></p>
<p>Same as <b>Arg.parse</b> , except that the <b>Expand</b> arguments are allowed and the <b>Arg.current</b> reference is not updated.</p>

<p><b>Since</b> 4.05</p>

<p><i>exception Help</i> <b>of</b> <b>string</b></p>

<p>Raised by <b>Arg.parse_argv</b> when the user asks for help.</p>

<p><i>exception Bad</i> <b>of</b> <b>string</b></p>

<p>Functions in <b>spec</b> or <b>anon_fun</b> can raise <b>Arg.Bad</b> with an error message to reject invalid arguments. <b>Arg.Bad</b> is also raised by <b>Arg.parse_argv</b> in case of an error.</p>

<p><i>val usage</i> : <b>(key * spec * doc) list -&gt; usage_msg -&gt; unit</b></p>

<p><b>Arg.usage speclist usage_msg</b> prints to standard error an error message that includes the list of valid options. This is the same message that <b>Arg.parse</b> prints in case of error. <b>speclist</b> and <b>usage_msg</b> are the same as for <b>Arg.parse</b> .</p>

<p><i>val usage_string</i> : <b>(key * spec * doc) list -&gt; usage_msg -&gt; string</b></p>
<p>Returns the message that would have been printed by <b>Arg.usage</b> , if provided with the same parameters.</p>

<p><i>val align</i> : <b>?limit:int -&gt;</b> <b>(key * spec * doc) list -&gt; (key * spec * doc) list</b></p>
<p>Align the documentation strings by inserting spaces at the first alignment separator (tab or, if tab is not found, space), according to the length of the keyword. Use a alignment separator as the first character in a doc string if you want to align the whole string. The doc strings corresponding to <b>Symbol</b> arguments are aligned on the next line.</p>

<p><i>val current</i> : <b>int ref</b></p>
<p>Position (in <b>Sys.argv</b> ) of the argument being processed. You can change this value, e.g. to force <b>Arg.parse</b> to skip some arguments. <b>Arg.parse</b> uses the initial value of <b>Arg.current</b> as the index of argument 0 (the program name) and starts parsing arguments at the next element.</p>

<p><i>val read_arg</i> : <b>string -&gt; string array</b></p>

<p><b>Arg.read_arg file</b> reads newline-terminated command line arguments from file <b>file</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val read_arg0</i> : <b>string -&gt; string array</b></p>
<p>Identical to <b>Arg.read_arg</b> but assumes null character terminated command line arguments.</p>

<p><b>Since</b> 4.05</p>

<p><i>val write_arg</i> : <b>string -&gt; string array -&gt; unit</b></p>

<p><b>Arg.write_arg file args</b> writes the arguments <b>args</b> newline-terminated into the file <b>file</b> . If any of the arguments in <b>args</b> contains a newline, use <b>Arg.write_arg0</b> instead.</p>

<p><b>Since</b> 4.05</p>

<p><i>val write_arg0</i> : <b>string -&gt; string array -&gt; unit</b></p>
<p>Identical to <b>Arg.write_arg</b> but uses the null character for terminator instead of newline.</p>

<p><b>Since</b> 4.05</p>
