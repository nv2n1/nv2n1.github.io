---
title: "Location(3)"
name: "location"
section: "3"
letter: "l"
url: "/docs/linux/man/3-location/"
description: "Location – Source code locations (ranges of positions), used in parsetree."
---

<p>Location – Source code locations (ranges of positions), used in parsetree.</p> <h2>Module</h2>
<p>Module Location</p> <h2>Documentation</h2>
<p>Module <b>Location</b> <br/> : <b>sig end</b></p>

<p>Source code locations (ranges of positions), used in parsetree.</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type t</i> = <b>Warnings.loc</b> = { <br/> loc_start : <b>Lexing.position</b> ; <br/> loc_end : <b>Lexing.position</b> ; <br/> loc_ghost : <b>bool</b> ; <br/> }</p>

<p><b>t</b> represents a range of characters in the source code.</p>
<p>loc_ghost=false whenever the AST described by the location can be parsed from the location. In all other cases, loc_ghost must be true. Most locations produced by the parser have loc_ghost=false. When loc_ghost=true, the location is usually a best effort approximation.</p>
<p>This info is used by tools like merlin that want to relate source code with parsetrees or later asts. ocamlprof skips instrumentation of ghost nodes.</p>
<p>Example: in `let f x = x`, we have:</p>
<p>-a structure item at location &quot;let f x = x&quot;</p>
<p>-a pattern &quot;f&quot; at location &quot;f&quot;</p>
<p>-an expression &quot;fun x -&gt; x&quot; at location &quot;x = x&quot; with loc_ghost=true</p>
<p>-a pattern &quot;x&quot; at location &quot;x&quot;</p>
<p>-an expression &quot;x&quot; at location &quot;x&quot; In this case, every node has loc_ghost=false, except the node &quot;fun x -&gt; x&quot;, since <b>Parser.expression (Lexing.from_string &quot;x = x&quot;)</b> would fail to parse. By contrast, in `let f = fun x -&gt; x`, every node has loc_ghost=false.</p>
<p>Line directives can modify the filenames and line numbers arbitrarily, which is orthogonal to loc_ghost, which describes the range of characters from loc_start.pos_cnum to loc_end.pos_cnum in the parsed string.</p>

<p>Note on the use of Lexing.position in this module. If <b>pos_fname = &quot;&quot;</b> , then use <b>!input_name</b> instead. If <b>pos_lnum = -1</b> , then <b>pos_bol = 0</b> . Use <b>pos_cnum</b> and re-parse the file to get the line and character numbers. Else all fields are correct.</p>
<p><i>val none</i> : <b>t</b></p>
<p>An arbitrary value of type <b>t</b> ; describes an empty ghost range.</p>

<p><i>val is_none</i> : <b>t -&gt; bool</b></p>
<p>True for <b>Location.none</b> , false any other location</p>

<p><i>val in_file</i> : <b>string -&gt; t</b></p>
<p>Return an empty ghost range located in a given file.</p>

<p><i>val init</i> : <b>Lexing.lexbuf -&gt; string -&gt; unit</b></p>
<p>Set the file name and line number of the <b>lexbuf</b> to be the start of the named file.</p>

<p><i>val curr</i> : <b>Lexing.lexbuf -&gt; t</b></p>
<p>Get the location of the current token from the <b>lexbuf</b> .</p>

<p><i>val symbol_rloc</i> : <b>unit -&gt; t</b></p>

<p><i>val symbol_gloc</i> : <b>unit -&gt; t</b></p>

<p><i>val rhs_loc</i> : <b>int -&gt; t</b></p>

<p><b>rhs_loc n</b> returns the location of the symbol at position <b>n</b> , starting at 1, in the current parser rule.</p>

<p><i>val rhs_interval</i> : <b>int -&gt; int -&gt; t</b></p>

<p><i>val get_pos_info</i> : <b>Lexing.position -&gt; string * int * int</b></p>
<p>file, line, char</p>

<p><i>type</i> <b>'a</b> <i>loc</i> = { <br/> txt : <b>'a</b> ; <br/> loc : <b>t</b> ; <br/> }</p>

<p><i>val mknoloc</i> : <b>'a -&gt; 'a loc</b></p>

<p><i>val mkloc</i> : <b>'a -&gt; t -&gt; 'a loc</b></p>

 <h3>Input info</h3>
<p><i>val input_name</i> : <b>string ref</b></p>

<p><i>val input_lexbuf</i> : <b>Lexing.lexbuf option ref</b></p>

<p><i>val input_phrase_buffer</i> : <b>Buffer.t option ref</b></p>

 <h3>Toplevel-specific functions</h3>
<p><i>val echo_eof</i> : <b>unit -&gt; unit</b></p>

<p><i>val reset</i> : <b>unit -&gt; unit</b></p>

 <h3>Rewriting path</h3>
<p><i>val rewrite_absolute_path</i> : <b>string -&gt; string</b></p>

<p><b>rewrite_absolute_path path</b> rewrites <b>path</b> to honor the BUILD_PATH_PREFIX_MAP variable if it is set. It does not check whether <b>path</b> is absolute or not. The result is as follows:</p>
<p>-If BUILD_PATH_PREFIX_MAP is not set, just return <b>path</b> .</p>
<p>-otherwise, rewrite using the mapping (and if there are no matching prefixes that will just return <b>path</b> ).</p>
<p>See the BUILD_PATH_PREFIX_MAP spec</p>

<p><i>val rewrite_find_first_existing</i> : <b>string -&gt; string option</b></p>

<p><b>rewrite_find_first_existing path</b> uses a BUILD_PATH_PREFIX_MAP mapping and tries to find a source in mapping that maps to a result that exists in the file system. There are the following return values:</p>
<p>- <b>None</b> , means either</p>
<p>-BUILD_PATH_PREFIX_MAP is not set and <b>path</b> does not exists, or</p>
<p>-no source prefixes of <b>path</b> in the mapping were found,</p>

<p>- <b>Some target</b> , means <b>target</b> exists and either</p>
<p>-BUILD_PATH_PREFIX_MAP is not set and <b>target</b> = <b>path</b> , or</p>
<p>- <b>target</b> is the first file (in priority order) that <b>path</b> mapped to that exists in the file system.</p>

<p>- <b>Not_found</b> raised, means some source prefixes in the map were found that matched <b>path</b> , but none of them existed in the file system. The caller should catch this and issue an appropriate error message.</p>
<p>See the BUILD_PATH_PREFIX_MAP spec</p>

<p><i>val rewrite_find_all_existing_dirs</i> : <b>string -&gt; string list</b></p>

<p><b>rewrite_find_all_existing_dirs dir</b> accumulates a list of existing directories, <b>dirs</b> , that are the result of mapping a potentially abstract directory, <b>dir</b> , over all the mapping pairs in the BUILD_PATH_PREFIX_MAP environment variable, if any. The list <b>dirs</b> will be in priority order (head as highest priority).</p>
<p>The possible results are:</p>
<p>- <b>[]</b> , means either</p>
<p>-BUILD_PATH_PREFIX_MAP is not set and <b>dir</b> is not an existing directory, or</p>
<p>-if set, then there were no matching prefixes of <b>dir</b> .</p>

<p>- <b>Some dirs</b> , means dirs are the directories found. Either</p>
<p>-BUILD_PATH_PREFIX_MAP is not set and <b>dirs = [dir]</b> , or</p>
<p>-it was set and <b>dirs</b> are the mapped existing directories.</p>

<p>-Not_found raised, means some source prefixes in the map were found that matched <b>dir</b> , but none of mapping results were existing directories (possibly due to misconfiguration). The caller should catch this and issue an appropriate error message.</p>
<p>See the BUILD_PATH_PREFIX_MAP spec</p>

<p><i>val absolute_path</i> : <b>string -&gt; string</b></p>

<p><b>absolute_path path</b> first makes an absolute path, <b>s</b> from <b>path</b> , prepending the current working directory if <b>path</b> was relative. Then <b>s</b> is rewritten using <b>rewrite_absolute_path</b> . Finally the result is normalized by eliminating instances of <b>'.'</b> or <b>'..'</b> .</p>

 <h3>Printing locations</h3>
<p><i>val show_filename</i> : <b>string -&gt; string</b></p>
<p>In -absname mode, return the absolute path for this filename. Otherwise, returns the filename unchanged.</p>

<p><i>val print_filename</i> : <b>Format.formatter -&gt; string -&gt; unit</b></p>

<p><i>val print_loc</i> : <b>Format.formatter -&gt; t -&gt; unit</b></p>

<p><i>val print_locs</i> : <b>Format.formatter -&gt; t list -&gt; unit</b></p>

<p><i>val separate_new_message</i> : <b>Format.formatter -&gt; unit</b></p>

<p><i>module Doc :</i> <b>sig end</b></p>

 <h3>Toplevel-specific location highlighting</h3>
<p><i>val highlight_terminfo</i> : <b>Lexing.lexbuf -&gt; Format.formatter -&gt; t list -&gt; unit</b></p>

 <h3>Reporting errors and warnings</h3> <h3>The type of reports and report printers</h3>
<p><i>type msg</i> = <b>Format_doc.t loc</b></p>

<p><i>val msg</i> : <b>?loc:t -&gt;</b> <b>('a, Format_doc.formatter, unit, msg) format4 -&gt; 'a</b></p>

<p><i>type report_kind</i> = <br/> | Report_error <br/> | Report_warning <b>of</b> <b>string</b> <br/> | Report_warning_as_error <b>of</b> <b>string</b> <br/> | Report_alert <b>of</b> <b>string</b> <br/> | Report_alert_as_error <b>of</b> <b>string</b></p>

<p><i>type report</i> = { <br/> kind : <b>report_kind</b> ; <br/> main : <b>msg</b> ; <br/> sub : <b>msg list</b> ; <br/> footnote : <b>Format_doc.t option</b> ; <br/> }</p>

<p><i>type report_printer</i> = { <br/> pp : <b>report_printer -&gt; Format.formatter -&gt; report -&gt; unit</b> ; <br/> pp_report_kind : <b>report_printer -&gt;</b> <b>report -&gt; Format.formatter -&gt; report_kind -&gt; unit</b> ; <br/> pp_main_loc : <b>report_printer -&gt;</b> <b>report -&gt; Format.formatter -&gt; t -&gt; unit</b> ; <br/> pp_main_txt : <b>report_printer -&gt;</b> <b>report -&gt; Format.formatter -&gt; Format_doc.t -&gt; unit</b> ; <br/> pp_submsgs : <b>report_printer -&gt;</b> <b>report -&gt; Format.formatter -&gt; msg list -&gt; unit</b> ; <br/> pp_submsg : <b>report_printer -&gt;</b> <b>report -&gt; Format.formatter -&gt; msg -&gt; unit</b> ; <br/> pp_submsg_loc : <b>report_printer -&gt;</b> <b>report -&gt; Format.formatter -&gt; t -&gt; unit</b> ; <br/> pp_submsg_txt : <b>report_printer -&gt;</b> <b>report -&gt; Format.formatter -&gt; Format_doc.t -&gt; unit</b> ; <br/> }</p>

<p>A printer for <b>report</b> s, defined using open-recursion. The goal is to make it easy to define new printers by re-using code from existing ones.</p>

 <h3>Report printers used in the compiler</h3>
<p><i>val batch_mode_printer</i> : <b>report_printer</b></p>

<p><i>val terminfo_toplevel_printer</i> : <b>Lexing.lexbuf -&gt; report_printer</b></p>

<p><i>val best_toplevel_printer</i> : <b>unit -&gt; report_printer</b></p>
<p>Detects the terminal capabilities and selects an adequate printer</p>

 <h3>Printing a report</h3>
<p><i>val print_report</i> : <b>Format.formatter -&gt; report -&gt; unit</b></p>
<p>Display an error or warning report.</p>

<p><i>val report_printer</i> : <b>(unit -&gt; report_printer) ref</b></p>
<p>Hook for redefining the printer of reports.</p>
<p>The hook is a <b>unit -&gt; report_printer</b> and not simply a <b>report_printer</b> : this is useful so that it can detect the type of the output (a file, a terminal, ...) and select a printer accordingly.</p>

<p><i>val default_report_printer</i> : <b>unit -&gt; report_printer</b></p>
<p>Original report printer for use in hooks.</p>

 <h3>Reporting warnings</h3> <h3>Converting a Warnings.t into a report</h3>
<p><i>val report_warning</i> : <b>t -&gt; Warnings.t -&gt; report option</b></p>

<p><b>report_warning loc w</b> produces a report for the given warning <b>w</b> , or <b>None</b> if the warning is not to be printed.</p>

<p><i>val warning_reporter</i> : <b>(t -&gt; Warnings.t -&gt; report option) ref</b></p>
<p>Hook for intercepting warnings.</p>

<p><i>val default_warning_reporter</i> : <b>t -&gt; Warnings.t -&gt; report option</b></p>
<p>Original warning reporter for use in hooks.</p>

 <h3>Printing warnings</h3>
<p><i>val formatter_for_warnings</i> : <b>Format.formatter ref</b></p>

<p><i>val print_warning</i> : <b>t -&gt; Format.formatter -&gt; Warnings.t -&gt; unit</b></p>
<p>Prints a warning. This is simply the composition of <b>report_warning</b> and <b>print_report</b> .</p>

<p><i>val prerr_warning</i> : <b>t -&gt; Warnings.t -&gt; unit</b></p>
<p>Same as <b>print_warning</b> , but uses <b>!formatter_for_warnings</b> as output formatter.</p>

 <h3>Reporting alerts</h3> <h3>Converting an Alert.t into a report</h3>
<p><i>val report_alert</i> : <b>t -&gt; Warnings.alert -&gt; report option</b></p>

<p><b>report_alert loc w</b> produces a report for the given alert <b>w</b> , or <b>None</b> if the alert is not to be printed.</p>

<p><i>val alert_reporter</i> : <b>(t -&gt; Warnings.alert -&gt; report option) ref</b></p>
<p>Hook for intercepting alerts.</p>

<p><i>val default_alert_reporter</i> : <b>t -&gt; Warnings.alert -&gt; report option</b></p>
<p>Original alert reporter for use in hooks.</p>

 <h3>Printing alerts</h3>
<p><i>val print_alert</i> : <b>t -&gt; Format.formatter -&gt; Warnings.alert -&gt; unit</b></p>
<p>Prints an alert. This is simply the composition of <b>report_alert</b> and <b>print_report</b> .</p>

<p><i>val prerr_alert</i> : <b>t -&gt; Warnings.alert -&gt; unit</b></p>
<p>Same as <b>print_alert</b> , but uses <b>!formatter_for_warnings</b> as output formatter.</p>

<p><i>val deprecated</i> : <b>?def:t -&gt; ?use:t -&gt; t -&gt; string -&gt; unit</b></p>
<p>Prints a deprecation alert.</p>

<p><i>val alert</i> : <b>?def:t -&gt;</b> <b>?use:t -&gt; kind:string -&gt; t -&gt; string -&gt; unit</b></p>
<p>Prints an arbitrary alert.</p>

<p><i>val auto_include_alert</i> : <b>string -&gt; unit</b></p>
<p>Prints an alert that -I +lib has been automatically added to the load path</p>

<p><i>val deprecated_script_alert</i> : <b>string -&gt; unit</b></p>

<p><b>deprecated_script_alert command</b> prints an alert that <b>command foo</b> has been deprecated in favour of <b>command ./foo</b></p>

 <h3>Reporting errors</h3>
<p><i>type error</i> = <b>report</b></p>

<p>An <b>error</b> is a <b>report</b> which <b>report_kind</b> must be <b>Report_error</b> .</p>

<p><i>type delayed_msg</i> = <b>unit -&gt; Format_doc.t option</b></p>

<p><i>val error</i> : <b>?loc:t -&gt;</b> <b>?sub:msg list -&gt;</b> <b>?footnote:delayed_msg -&gt; string -&gt; error</b></p>

<p><i>val errorf</i> : <b>?loc:t -&gt;</b> <b>?sub:msg list -&gt;</b> <b>?footnote:delayed_msg -&gt;</b> <b>('a, Format_doc.formatter, unit, error) format4 -&gt; 'a</b></p>

<p><i>val aligned_error_hint</i> : <b>?loc:t -&gt;</b> <b>?sub:msg list -&gt;</b> <b>?footnote:delayed_msg -&gt;</b> <b>('a, Format_doc.formatter, unit, Format_doc.t option -&gt; error)</b> <b>format4 -&gt; 'a</b></p>

<p><b>aligned_error_hint ?loc ?sub ?footnote fmt ... aligned_hint</b> produces an error report where the potential <b>aligned_hint</b> message has been aligned with the main error message before being added to the list of submessages.</p>

<p><i>val error_of_printer</i> : <b>?loc:t -&gt;</b> <b>?sub:msg list -&gt;</b> <b>?footnote:delayed_msg -&gt;</b> <b>(Format_doc.formatter -&gt; 'a -&gt; unit) -&gt; 'a -&gt; error</b></p>

<p><i>val error_of_printer_file</i> : <b>(Format_doc.formatter -&gt; 'a -&gt; unit) -&gt; 'a -&gt; error</b></p>

 <h3>Automatically reporting errors for raised exceptions</h3>
<p><i>val register_error_of_exn</i> : <b>(exn -&gt; error option) -&gt; unit</b></p>
<p>Each compiler module which defines a custom type of exception which can surface as a user-visible error should register a &quot;printer&quot; for this exception using <b>register_error_of_exn</b> . The result of the printer is an <b>error</b> value containing a location, a message, and optionally sub-messages (each of them being located as well).</p>

<p><i>val error_of_exn</i> : <b>exn -&gt; [ `Already_displayed | `Ok of error ] option</b></p>

<p><i>exception Error</i> <b>of</b> <b>error</b></p>

<p>Raising <b>Error e</b> signals an error <b>e</b> ; the exception will be caught and the error will be printed.</p>

<p><i>exception Already_displayed_error</i></p>

<p>Raising <b>Already_displayed_error</b> signals an error which has already been printed. The exception will be caught, but nothing will be printed</p>

<p><i>val raise_errorf</i> : <b>?loc:t -&gt;</b> <b>?sub:msg list -&gt;</b> <b>?footnote:delayed_msg -&gt;</b> <b>('a, Format_doc.formatter, unit, 'b) format4 -&gt; 'a</b></p>

<p><i>val report_exception</i> : <b>Format.formatter -&gt; exn -&gt; unit</b></p>
<p>Reraise the exception if it is unknown.</p>
