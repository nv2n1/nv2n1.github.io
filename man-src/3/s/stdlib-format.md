---
title: "Stdlib.Format(3)"
name: "stdlib-format"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-format/"
description: "Stdlib.Format – no description"
---

<p>Stdlib.Format – no description</p> <h2>Module</h2>
<p>Module Stdlib.Format</p> <h2>Documentation</h2>
<p>Module <b>Format</b> <br/> : <b>(module Stdlib__Format)</b></p>

 <h3>Introduction</h3>
<p>You may consider this module as providing an extension to the <b>printf</b> facility to provide automatic line splitting. The addition of pretty-printing annotations to your regular <b>printf</b> format strings gives you fancy indentation and line breaks. Pretty-printing annotations are described below in the documentation of the function <b>Format.fprintf</b> .</p>
<p>You may also use the explicit pretty-printing box management and printing functions provided by this module. This style is more basic but more verbose than the concise <b>fprintf</b> format strings.</p>
<p>For instance, the sequence <b>open_box 0; print_string &quot;x =&quot;; print_space ();</b> <br/> print_int 1; close_box (); print_newline () that prints <b>x = 1</b> within a pretty-printing box, can be abbreviated as <b>printf &quot;@[%s@ %i@]@.&quot; &quot;x =&quot; 1</b> , or even shorter <b>printf &quot;@[x =@ %i@]@.&quot; 1</b> .</p>
<p>Rule of thumb for casual users of this library:</p>
<p>-use simple pretty-printing boxes (as obtained by <b>open_box 0</b> );</p>
<p>-use simple break hints as obtained by <b>print_cut ()</b> that outputs a simple break hint, or by <b>print_space ()</b> that outputs a space indicating a break hint;</p>
<p>-once a pretty-printing box is open, display its material with basic printing functions (e. g. <b>print_int</b> and <b>print_string</b> );</p>
<p>-when the material for a pretty-printing box has been printed, call <b>close_box ()</b> to close the box;</p>
<p>-at the end of pretty-printing, flush the pretty-printer to display all the remaining material, e.g. evaluate <b>print_newline ()</b> .</p>
<p>The behavior of pretty-printing commands is unspecified if there is no open pretty-printing box. Each box opened by one of the <b>open_</b> functions below must be closed using <b>close_box</b> for proper formatting. Otherwise, some of the material printed in the boxes may not be output, or may be formatted incorrectly.</p>
<p>In case of interactive use, each phrase is executed in the initial state of the standard pretty-printer: after each phrase execution, the interactive system closes all open pretty-printing boxes, flushes all pending text, and resets the standard pretty-printer.</p>
<p>Warning: mixing calls to pretty-printing functions of this module with calls to <b>Stdlib</b> low level output functions is error prone.</p>
<p>The pretty-printing functions output material that is delayed in the pretty-printer queue and stacks in order to compute proper line splitting. In contrast, basic I/O output functions write directly in their output device. As a consequence, the output of a basic I/O function may appear before the output of a pretty-printing function that has been called before. For instance, <br/> Stdlib.print_string &quot;&lt;&quot;; <br/> Format.print_string &quot;PRETTY&quot;; <br/> Stdlib.print_string &quot;&gt;&quot;; <br/> Format.print_string &quot;TEXT&quot;; <br/> leads to output <b>&lt;&gt;PRETTYTEXT</b> .</p> <h3>Formatters</h3>
<p><i>type formatter</i></p>

<p>Abstract data corresponding to a pretty-printer (also called a formatter) and all its machinery. See also <b>Format.formatter</b> .</p>

 <h3>Pretty-printing boxes</h3>
<p>The pretty-printing engine uses the concepts of pretty-printing box and break hint to drive indentation and line splitting behavior of the pretty-printer.</p>
<p>Each different pretty-printing box kind introduces a specific line splitting policy:</p>

<p>-within an horizontal box, break hints never split the line (but the line may be split in a box nested deeper),</p>
<p>-within a vertical box, break hints always split the line,</p>
<p>-within an horizontal/vertical box, if the box fits on the current line then break hints never split the line, otherwise break hint always split the line,</p>
<p>-within a compacting box, a break hint never splits the line, unless there is no more room on the current line.</p>
<p>Note that line splitting policy is box specific: the policy of a box does not rule the policy of inner boxes. For instance, if a vertical box is nested in an horizontal box, all break hints within the vertical box will split the line.</p>
<p>Moreover, opening a box after the <b>Format.maxindent</b> splits the line whether or not the box would end up fitting on the line.</p>
<p><i>val pp_open_box</i> : <b>formatter -&gt; int -&gt; unit</b></p>

<p><i>val open_box</i> : <b>int -&gt; unit</b></p>

<p><b>pp_open_box ppf d</b> opens a new compacting pretty-printing box with offset <b>d</b> in the formatter <b>ppf</b> .</p>
<p>Within this box, the pretty-printer prints as much as possible material on every line.</p>
<p>A break hint splits the line if there is no more room on the line to print the remainder of the box.</p>
<p>Within this box, the pretty-printer emphasizes the box structure: if a structural box does not fit fully on a simple line, a break hint also splits the line if the splitting ``moves to the left'' (i.e. the new line gets an indentation smaller than the one of the current line).</p>
<p>This box is the general purpose pretty-printing box.</p>
<p>If the pretty-printer splits the line in the box, offset <b>d</b> is added to the current indentation.</p>

<p><i>val pp_close_box</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val close_box</i> : <b>unit -&gt; unit</b></p>
<p>Closes the most recently open pretty-printing box.</p>

<p><i>val pp_open_hbox</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val open_hbox</i> : <b>unit -&gt; unit</b></p>

<p><b>pp_open_hbox ppf ()</b> opens a new 'horizontal' pretty-printing box.</p>
<p>This box prints material on a single line.</p>
<p>Break hints in a horizontal box never split the line. (Line splitting may still occur inside boxes nested deeper).</p>

<p><i>val pp_open_vbox</i> : <b>formatter -&gt; int -&gt; unit</b></p>

<p><i>val open_vbox</i> : <b>int -&gt; unit</b></p>

<p><b>pp_open_vbox ppf d</b> opens a new 'vertical' pretty-printing box with offset <b>d</b> .</p>
<p>This box prints material on as many lines as break hints in the box.</p>
<p>Every break hint in a vertical box splits the line.</p>
<p>If the pretty-printer splits the line in the box, <b>d</b> is added to the current indentation.</p>

<p><i>val pp_open_hvbox</i> : <b>formatter -&gt; int -&gt; unit</b></p>

<p><i>val open_hvbox</i> : <b>int -&gt; unit</b></p>

<p><b>pp_open_hvbox ppf d</b> opens a new 'horizontal/vertical' pretty-printing box with offset <b>d</b> .</p>
<p>This box behaves as an horizontal box if it fits on a single line, otherwise it behaves as a vertical box.</p>
<p>If the pretty-printer splits the line in the box, <b>d</b> is added to the current indentation.</p>

<p><i>val pp_open_hovbox</i> : <b>formatter -&gt; int -&gt; unit</b></p>

<p><i>val open_hovbox</i> : <b>int -&gt; unit</b></p>

<p><b>pp_open_hovbox ppf d</b> opens a new 'horizontal-or-vertical' pretty-printing box with offset <b>d</b> .</p>
<p>This box prints material as much as possible on every line.</p>
<p>A break hint splits the line if there is no more room on the line to print the remainder of the box.</p>
<p>If the pretty-printer splits the line in the box, <b>d</b> is added to the current indentation.</p>

 <h3>Formatting functions</h3>
<p><i>val pp_print_string</i> : <b>formatter -&gt; string -&gt; unit</b></p>

<p><i>val print_string</i> : <b>string -&gt; unit</b></p>

<p><b>pp_print_string ppf s</b> prints <b>s</b> in the current pretty-printing box.</p>

<p><i>val pp_print_substring</i> : <b>pos:int -&gt; len:int -&gt; formatter -&gt; string -&gt; unit</b></p>

<p><i>val print_substring</i> : <b>pos:int -&gt; len:int -&gt; string -&gt; unit</b></p>

<p><b>pp_print_substring ~pos ~len ppf s</b> prints the substring of <b>s</b> that starts at position <b>pos</b> and stops at position <b>pos+len</b> in the current pretty-printing box.</p>

<p><b>Since</b> 5.3</p>

<p><i>val pp_print_bytes</i> : <b>formatter -&gt; bytes -&gt; unit</b></p>

<p><i>val print_bytes</i> : <b>bytes -&gt; unit</b></p>

<p><b>pp_print_bytes ppf b</b> prints <b>b</b> in the current pretty-printing box.</p>

<p><b>Since</b> 4.13</p>

<p><i>val pp_print_as</i> : <b>formatter -&gt; int -&gt; string -&gt; unit</b></p>

<p><i>val print_as</i> : <b>int -&gt; string -&gt; unit</b></p>

<p><b>pp_print_as ppf len s</b> prints <b>s</b> in the current pretty-printing box. The pretty-printer formats <b>s</b> as if it were of length <b>len</b> .</p>

<p><i>val pp_print_substring_as</i> : <b>pos:int -&gt; len:int -&gt; formatter -&gt; int -&gt; string -&gt; unit</b></p>

<p><i>val print_substring_as</i> : <b>pos:int -&gt; len:int -&gt; int -&gt; string -&gt; unit</b></p>

<p><b>pp_print_substring_as ~first ~len ppf len_as s</b> prints the substring of <b>s</b> that starts at position <b>pos</b> and stop at position <b>pos+len</b> in the current pretty-printing box as if it were of length <b>len_as</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val pp_print_int</i> : <b>formatter -&gt; int -&gt; unit</b></p>

<p><i>val print_int</i> : <b>int -&gt; unit</b></p>
<p>Print an integer in the current pretty-printing box.</p>

<p><i>val pp_print_float</i> : <b>formatter -&gt; float -&gt; unit</b></p>

<p><i>val print_float</i> : <b>float -&gt; unit</b></p>
<p>Print a floating point number in the current pretty-printing box.</p>

<p><i>val pp_print_char</i> : <b>formatter -&gt; char -&gt; unit</b></p>

<p><i>val print_char</i> : <b>char -&gt; unit</b></p>
<p>Print a character in the current pretty-printing box.</p>

<p><i>val pp_print_bool</i> : <b>formatter -&gt; bool -&gt; unit</b></p>

<p><i>val print_bool</i> : <b>bool -&gt; unit</b></p>
<p>Print a boolean in the current pretty-printing box.</p>

<p><i>val pp_print_nothing</i> : <b>formatter -&gt; unit -&gt; unit</b></p>
<p>Print nothing.</p>

<p><b>Since</b> 5.2</p>

 <h3>Break hints</h3>
<p>A 'break hint' tells the pretty-printer to output some space or split the line whichever way is more appropriate to the current pretty-printing box splitting rules.</p>
<p>Break hints are used to separate printing items and are mandatory to let the pretty-printer correctly split lines and indent items.</p>
<p>Simple break hints are:</p>
<p>-the 'space': output a space or split the line if appropriate,</p>
<p>-the 'cut': split the line if appropriate.</p>
<p>Note: the notions of space and line splitting are abstract for the pretty-printing engine, since those notions can be completely redefined by the programmer. However, in the pretty-printer default setting, ``output a space'' simply means printing a space character (ASCII code 32) and ``split the line'' means printing a newline character (ASCII code 10).</p>
<p><i>val pp_print_space</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val print_space</i> : <b>unit -&gt; unit</b></p>

<p><b>pp_print_space ppf ()</b> emits a 'space' break hint: the pretty-printer may split the line at this point, otherwise it prints one space.</p>

<p><b>pp_print_space ppf ()</b> is equivalent to <b>pp_print_break ppf 1 0</b> .</p>

<p><i>val pp_print_cut</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val print_cut</i> : <b>unit -&gt; unit</b></p>

<p><b>pp_print_cut ppf ()</b> emits a 'cut' break hint: the pretty-printer may split the line at this point, otherwise it prints nothing.</p>

<p><b>pp_print_cut ppf ()</b> is equivalent to <b>pp_print_break ppf 0 0</b> .</p>

<p><i>val pp_print_break</i> : <b>formatter -&gt; int -&gt; int -&gt; unit</b></p>

<p><i>val print_break</i> : <b>int -&gt; int -&gt; unit</b></p>

<p><b>pp_print_break ppf nspaces offset</b> emits a 'full' break hint: the pretty-printer may split the line at this point, otherwise it prints <b>nspaces</b> spaces.</p>
<p>If the pretty-printer splits the line, <b>offset</b> is added to the current indentation.</p>

<p><i>val pp_print_custom_break</i> : <b>formatter -&gt;</b> <b>fits:string * int * string -&gt; breaks:string * int * string -&gt; unit</b></p>

<p><b>pp_print_custom_break ppf ~fits:(s1, n, s2) ~breaks:(s3, m, s4)</b> emits a custom break hint: the pretty-printer may split the line at this point.</p>
<p>If it does not split the line, then the <b>s1</b> is emitted, then <b>n</b> spaces, then <b>s2</b> .</p>
<p>If it splits the line, then it emits the <b>s3</b> string, then an indent (according to the box rules), then an offset of <b>m</b> spaces, then the <b>s4</b> string.</p>
<p>While <b>n</b> and <b>m</b> are handled by <b>formatter_out_functions.out_indent</b> , the strings will be handled by <b>formatter_out_functions.out_string</b> . This allows for a custom formatter that handles indentation distinctly, for example, outputs <b>&lt;br/&gt;</b> tags or <b>&amp;nbsp;</b> entities.</p>
<p>The custom break is useful if you want to change which visible (non-whitespace) characters are printed in case of break or no break. For example, when printing a list <b>[a; b; c]</b> , you might want to add a trailing semicolon when it is printed vertically:</p>

<pre>[
  a;
  b;
  c;
]
   
</pre>
<p>You can do this as follows:</p>
<pre>printf &quot;@[&lt;v 0&gt;[@;&lt;0 2&gt;@[&lt;v 0&gt;a;@,b;@,c@]%t]@]@\n&quot;
  (pp_print_custom_break ~fits:(&quot;&quot;, 0, &quot;&quot;) ~breaks:(&quot;;&quot;, 0, &quot;&quot;))
   
</pre>

<p><b>Since</b> 4.08</p>

<p><i>val pp_force_newline</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val force_newline</i> : <b>unit -&gt; unit</b></p>
<p>Force a new line in the current pretty-printing box.</p>
<p>The pretty-printer must split the line at this point,</p>
<p>Not the normal way of pretty-printing, since imperative line splitting may interfere with current line counters and box size calculation. Using break hints within an enclosing vertical box is a better alternative.</p>

<p><i>val pp_print_if_newline</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val print_if_newline</i> : <b>unit -&gt; unit</b></p>
<p>Execute the next formatting command if the preceding line has just been split. Otherwise, ignore the next formatting command.</p>

 <h3>Pretty-printing termination</h3>
<p><i>val pp_print_flush</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val print_flush</i> : <b>unit -&gt; unit</b></p>
<p>End of pretty-printing: resets the pretty-printer to initial state.</p>
<p>All open pretty-printing boxes are closed, all pending text is printed. In addition, the pretty-printer low level output device is flushed to ensure that all pending text is really displayed.</p>
<p>Note: never use <b>print_flush</b> in the normal course of a pretty-printing routine, since the pretty-printer uses a complex buffering machinery to properly indent the output; manually flushing those buffers at random would conflict with the pretty-printer strategy and result to poor rendering.</p>
<p>Only consider using <b>print_flush</b> when displaying all pending material is mandatory (for instance in case of interactive use when you want the user to read some text) and when resetting the pretty-printer state will not disturb further pretty-printing.</p>
<p>Warning: If the output device of the pretty-printer is an output channel, repeated calls to <b>print_flush</b> means repeated calls to <b>flush</b> to flush the out channel; these explicit flush calls could foil the buffering strategy of output channels and could dramatically impact efficiency.</p>

<p><i>val pp_print_newline</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val print_newline</i> : <b>unit -&gt; unit</b></p>
<p>End of pretty-printing: resets the pretty-printer to initial state.</p>
<p>All open pretty-printing boxes are closed, all pending text is printed.</p>
<p>Equivalent to <b>Format.print_flush</b> with a new line emitted on the pretty-printer low-level output device immediately before the device is flushed. See corresponding words of caution for <b>Format.print_flush</b> .</p>
<p>Note: this is not the normal way to output a new line; the preferred method is using break hints within a vertical pretty-printing box.</p>

 <h3>Margin</h3>
<p><i>val pp_infinity</i> : <b>int</b></p>

<p><b>pp_infinity</b> is the maximal size of the margin. Its exact value is implementation dependent but is guaranteed to be greater than 10^9.</p>

<p><b>Since</b> 5.2</p>

<p><i>val pp_set_margin</i> : <b>formatter -&gt; int -&gt; unit</b></p>

<p><i>val set_margin</i> : <b>int -&gt; unit</b></p>

<p><b>pp_set_margin ppf d</b> sets the right margin to <b>d</b> (in characters): the pretty-printer splits lines that overflow the right margin according to the break hints given. Setting the margin to <b>d</b> means that the formatting engine aims at printing at most <b>d-1</b> characters per line. Nothing happens if <b>d</b> is smaller than 2. If <b>d &gt;=</b> <b>Format.pp_infinity</b> , the right margin is set to <b>Format.pp_infinity</b> <b>- 1</b> . If <b>d</b> is less than the current maximum indentation limit, the maximum indentation limit is decreased while trying to preserve a minimal ratio <b>max_indent/margin&gt;=50%</b> and if possible the current difference <b>margin - max_indent</b> .</p>
<p>See also <b>Format.pp_set_geometry</b> .</p>

<p><i>val pp_get_margin</i> : <b>formatter -&gt; unit -&gt; int</b></p>

<p><i>val get_margin</i> : <b>unit -&gt; int</b></p>
<p>Returns the position of the right margin.</p>

 <h3>Maximum indentation limit</h3>
<p><i>val pp_set_max_indent</i> : <b>formatter -&gt; int -&gt; unit</b></p>

<p><i>val set_max_indent</i> : <b>int -&gt; unit</b></p>

<p><b>pp_set_max_indent ppf d</b> sets the maximum indentation limit of lines to <b>d</b> (in characters): once this limit is reached, new pretty-printing boxes are rejected to the left, unless the enclosing box fully fits on the current line. As an illustration,</p>
<pre><b>set_margin 10; set_max_indent 5; printf &quot;@[123456@[7@]89A@]@.&quot; </b>
</pre><p>yields</p><pre>    123456
    789A
  
</pre><p>because the nested box <b>&quot;@[7@]&quot;</b> is opened after the maximum indentation limit ( <b>7&gt;5</b> ) and its parent box does not fit on the current line. Either decreasing the length of the parent box to make it fit on a line:</p><pre><b>printf &quot;@[123456@[7@]89@]@.&quot; </b>
</pre><p>or opening an intermediary box before the maximum indentation limit which fits on the current line</p><pre><b>printf &quot;@[123@[456@[7@]89@]A@]@.&quot; </b>
</pre><p>avoids the rejection to the left of the inner boxes and print respectively <b>&quot;123456789&quot;</b> and <b>&quot;123456789A&quot;</b> . Note also that vertical boxes never fit on a line whereas horizontal boxes always fully fit on the current line. Opening a box may split a line whereas the contents may have fit. If this behavior is problematic, it can be curtailed by setting the maximum indentation limit to <b>margin - 1</b> . Note that setting the maximum indentation limit to <b>margin</b> is invalid.</p><p>Nothing happens if <b>d</b> is smaller than 2.</p>
<p>If <b>d</b> is greater than the current margin, it is ignored, and the current maximum indentation limit is kept.</p>
<p>See also <b>Format.pp_set_geometry</b> .</p>

<p><i>val pp_get_max_indent</i> : <b>formatter -&gt; unit -&gt; int</b></p>

<p><i>val get_max_indent</i> : <b>unit -&gt; int</b></p>
<p>Return the maximum indentation limit (in characters).</p>

 <h3>Geometry</h3>
<p>Geometric functions can be used to manipulate simultaneously the coupled variables, margin and maximum indentation limit.</p>
<p><i>type geometry</i> = { <br/> max_indent : <b>int</b> ; <br/> margin : <b>int</b> ; <br/> }</p>

<p><b>Since</b> 4.08</p>

<p><i>val check_geometry</i> : <b>geometry -&gt; bool</b></p>
<p>Check if the formatter geometry is valid: <b>1 &lt; max_indent &lt; margin &lt;</b> <b>Format.pp_infinity</b></p>

<p><b>Since</b> 4.08</p>

<p><i>val pp_set_geometry</i> : <b>formatter -&gt; max_indent:int -&gt; margin:int -&gt; unit</b></p>

<p><i>val set_geometry</i> : <b>max_indent:int -&gt; margin:int -&gt; unit</b></p>

<p><i>val pp_safe_set_geometry</i> : <b>formatter -&gt; max_indent:int -&gt; margin:int -&gt; unit</b></p>

<p><i>val safe_set_geometry</i> : <b>max_indent:int -&gt; margin:int -&gt; unit</b></p>

<p><b>pp_set_geometry ppf ~max_indent ~margin</b> sets both the margin and maximum indentation limit for <b>ppf</b> .</p>
<p>When <b>1 &lt; max_indent &lt; margin &lt;</b> <b>Format.pp_infinity</b> , <b>pp_set_geometry ppf ~max_indent ~margin</b> is equivalent to <b>pp_set_margin ppf margin; pp_set_max_indent ppf max_indent</b> ; and avoids the subtly incorrect <b>pp_set_max_indent ppf max_indent; pp_set_margin ppf margin</b> ;</p>
<p>Outside of this domain, <b>pp_set_geometry</b> raises an invalid argument exception whereas <b>pp_safe_set_geometry</b> does nothing.</p>

<p><b>Since</b> 4.08</p>

<p><i>val pp_update_geometry</i> : <b>formatter -&gt; (geometry -&gt; geometry) -&gt; unit</b></p>

<p><b>pp_update_geometry ppf (fun geo -&gt; { geo with ... })</b> lets you update a formatter's geometry in a way that is robust to extension of the <b>geometry</b> record with new fields.</p>
<p>Raises an invalid argument exception if the returned geometry does not satisfy <b>Format.check_geometry</b> .</p>

<p><b>Since</b> 4.11</p>

<p><i>val update_geometry</i> : <b>(geometry -&gt; geometry) -&gt; unit</b></p>

<p><i>val pp_get_geometry</i> : <b>formatter -&gt; unit -&gt; geometry</b></p>

<p><i>val get_geometry</i> : <b>unit -&gt; geometry</b></p>
<p>Return the current geometry of the formatter</p>

<p><b>Since</b> 4.08</p>

 <h3>Maximum formatting depth</h3>
<p>The maximum formatting depth is the maximum number of pretty-printing boxes simultaneously open.</p>
<p>Material inside boxes nested deeper is printed as an ellipsis (more precisely as the text returned by <b>Format.get_ellipsis_text</b> <b>()</b> ).</p>
<p><i>val pp_set_max_boxes</i> : <b>formatter -&gt; int -&gt; unit</b></p>

<p><i>val set_max_boxes</i> : <b>int -&gt; unit</b></p>

<p><b>pp_set_max_boxes ppf max</b> sets the maximum number of pretty-printing boxes simultaneously open.</p>
<p>Material inside boxes nested deeper is printed as an ellipsis (more precisely as the text returned by <b>Format.get_ellipsis_text</b> <b>()</b> ).</p>
<p>Nothing happens if <b>max</b> is smaller than 2.</p>

<p><i>val pp_get_max_boxes</i> : <b>formatter -&gt; unit -&gt; int</b></p>

<p><i>val get_max_boxes</i> : <b>unit -&gt; int</b></p>
<p>Returns the maximum number of pretty-printing boxes allowed before ellipsis.</p>

<p><i>val pp_over_max_boxes</i> : <b>formatter -&gt; unit -&gt; bool</b></p>

<p><i>val over_max_boxes</i> : <b>unit -&gt; bool</b></p>
<p>Tests if the maximum number of pretty-printing boxes allowed have already been opened.</p>

 <h3>Tabulation boxes</h3>
<p>A tabulation box prints material on lines divided into cells of fixed length. A tabulation box provides a simple way to display vertical columns of left adjusted text.</p>
<p>This box features command <b>set_tab</b> to define cell boundaries, and command <b>print_tab</b> to move from cell to cell and split the line when there is no more cells to print on the line.</p>
<p>Note: printing within tabulation box is line directed, so arbitrary line splitting inside a tabulation box leads to poor rendering. Yet, controlled use of tabulation boxes allows simple printing of columns within module <b>Format</b> .</p>
<p><i>val pp_open_tbox</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val open_tbox</i> : <b>unit -&gt; unit</b></p>

<p><b>open_tbox ()</b> opens a new tabulation box.</p>
<p>This box prints lines separated into cells of fixed width.</p>
<p>Inside a tabulation box, special tabulation markers defines points of interest on the line (for instance to delimit cell boundaries). Function <b>Format.set_tab</b> sets a tabulation marker at insertion point.</p>
<p>A tabulation box features specific tabulation breaks to move to next tabulation marker or split the line. Function <b>Format.print_tbreak</b> prints a tabulation break.</p>

<p><i>val pp_close_tbox</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val close_tbox</i> : <b>unit -&gt; unit</b></p>
<p>Closes the most recently opened tabulation box.</p>

<p><i>val pp_set_tab</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val set_tab</i> : <b>unit -&gt; unit</b></p>
<p>Sets a tabulation marker at current insertion point.</p>

<p><i>val pp_print_tab</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val print_tab</i> : <b>unit -&gt; unit</b></p>

<p><b>print_tab ()</b> emits a 'next' tabulation break hint: if not already set on a tabulation marker, the insertion point moves to the first tabulation marker on the right, or the pretty-printer splits the line and insertion point moves to the leftmost tabulation marker.</p>
<p>It is equivalent to <b>print_tbreak 0 0</b> .</p>

<p><i>val pp_print_tbreak</i> : <b>formatter -&gt; int -&gt; int -&gt; unit</b></p>

<p><i>val print_tbreak</i> : <b>int -&gt; int -&gt; unit</b></p>

<p><b>print_tbreak nspaces offset</b> emits a 'full' tabulation break hint.</p>
<p>If not already set on a tabulation marker, the insertion point moves to the first tabulation marker on the right and the pretty-printer prints <b>nspaces</b> spaces.</p>
<p>If there is no next tabulation marker on the right, the pretty-printer splits the line at this point, then insertion point moves to the leftmost tabulation marker of the box.</p>
<p>If the pretty-printer splits the line, <b>offset</b> is added to the current indentation.</p>

 <h3>Ellipsis</h3>
<p><i>val pp_set_ellipsis_text</i> : <b>formatter -&gt; string -&gt; unit</b></p>

<p><i>val set_ellipsis_text</i> : <b>string -&gt; unit</b></p>
<p>Set the text of the ellipsis printed when too many pretty-printing boxes are open (a single dot, <b>.</b> , by default).</p>

<p><i>val pp_get_ellipsis_text</i> : <b>formatter -&gt; unit -&gt; string</b></p>

<p><i>val get_ellipsis_text</i> : <b>unit -&gt; string</b></p>
<p>Return the text of the ellipsis.</p>

 <h3>Semantic tags</h3>
<p><i>type stag</i> = ..</p>

<p>Semantic tags (or simply tags) are user's defined annotations to associate user's specific operations to printed entities.</p>
<p>Common usage of semantic tags is text decoration to get specific font or text size rendering for a display device, or marking delimitation of entities (e.g. HTML or TeX elements or terminal escape sequences). More sophisticated usage of semantic tags could handle dynamic modification of the pretty-printer behavior to properly print the material within some specific tags. For instance, we can define an RGB tag like so:</p>
<pre>type stag += RGB of {r:int;g:int;b:int}
</pre>
<p>In order to properly delimit printed entities, a semantic tag must be opened before and closed after the entity. Semantic tags must be properly nested like parentheses using <b>Format.pp_open_stag</b> and <b>Format.pp_close_stag</b> .</p>
<p>Tag specific operations occur any time a tag is opened or closed, At each occurrence, two kinds of operations are performed tag-marking and tag-printing:</p>
<p>-The tag-marking operation is the simpler tag specific operation: it simply writes a tag specific string into the output device of the formatter. Tag-marking does not interfere with line-splitting computation.</p>
<p>-The tag-printing operation is the more involved tag specific operation: it can print arbitrary material to the formatter. Tag-printing is tightly linked to the current pretty-printer operations.</p>
<p>Roughly speaking, tag-marking is commonly used to get a better rendering of texts in the rendering device, while tag-printing allows fine tuning of printing routines to print the same entity differently according to the semantic tags (i.e. print additional material or even omit parts of the output).</p>
<p>More precisely: when a semantic tag is opened or closed then both and successive 'tag-printing' and 'tag-marking' operations occur:</p>
<p>-Tag-printing a semantic tag means calling the formatter specific function <b>print_open_stag</b> (resp. <b>print_close_stag</b> ) with the name of the tag as argument: that tag-printing function can then print any regular material to the formatter (so that this material is enqueued as usual in the formatter queue for further line splitting computation).</p>
<p>-Tag-marking a semantic tag means calling the formatter specific function <b>mark_open_stag</b> (resp. <b>mark_close_stag</b> ) with the name of the tag as argument: that tag-marking function can then return the 'tag-opening marker' (resp. `tag-closing marker') for direct output into the output device of the formatter.</p>
<p>Being written directly into the output device of the formatter, semantic tag marker strings are not considered as part of the printing material that drives line splitting (in other words, the length of the strings corresponding to tag markers is considered as zero for line splitting).</p>
<p>Thus, semantic tag handling is in some sense transparent to pretty-printing and does not interfere with usual indentation. Hence, a single pretty-printing routine can output both simple 'verbatim' material or richer decorated output depending on the treatment of tags. By default, tags are not active, hence the output is not decorated with tag information. Once <b>set_tags</b> is set to <b>true</b> , the pretty-printer engine honors tags and decorates the output accordingly.</p>
<p>Default tag-marking functions behave the HTML way: <b>Format.tag</b> are enclosed in &quot;&lt;&quot; and &quot;&gt;&quot; while other tags are ignored; hence, opening marker for tag string <b>&quot;t&quot;</b> is <b>&quot;&lt;t&gt;&quot;</b> and closing marker is <b>&quot;&lt;/t&gt;&quot;</b> .</p>
<p>Default tag-printing functions just do nothing.</p>
<p>Tag-marking and tag-printing functions are user definable and can be set by calling <b>Format.set_formatter_stag_functions</b> .</p>
<p>Semantic tag operations may be set on or off with <b>Format.set_tags</b> . Tag-marking operations may be set on or off with <b>Format.set_mark_tags</b> . Tag-printing operations may be set on or off with <b>Format.set_print_tags</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>type tag</i> = <b>string</b></p>

<p><i>type Format.stag</i> += <br/> | String_tag <b>of</b> <b>tag</b> <i> </i> (* <b>String_tag s</b> is a string tag <b>s</b> . String tags can be inserted either by explicitly using the constructor <b>String_tag</b> or by using the dedicated format syntax <b>&quot;@{&lt;s&gt; ... @}&quot;</b> .</p>

<p><b>Since</b> 4.08 <br/> *)</p>

<p><i>val pp_open_stag</i> : <b>formatter -&gt; stag -&gt; unit</b></p>

<p><i>val open_stag</i> : <b>stag -&gt; unit</b></p>

<p><b>pp_open_stag ppf t</b> opens the semantic tag named <b>t</b> .</p>
<p>The <b>print_open_stag</b> tag-printing function of the formatter is called with <b>t</b> as argument; then the opening tag marker for <b>t</b> , as given by <b>mark_open_stag t</b> , is written into the output device of the formatter.</p>

<p><b>Since</b> 4.08</p>

<p><i>val pp_close_stag</i> : <b>formatter -&gt; unit -&gt; unit</b></p>

<p><i>val close_stag</i> : <b>unit -&gt; unit</b></p>

<p><b>pp_close_stag ppf ()</b> closes the most recently opened semantic tag <b>t</b> .</p>
<p>The closing tag marker, as given by <b>mark_close_stag t</b> , is written into the output device of the formatter; then the <b>print_close_stag</b> tag-printing function of the formatter is called with <b>t</b> as argument.</p>

<p><b>Since</b> 4.08</p>

<p><i>val pp_set_tags</i> : <b>formatter -&gt; bool -&gt; unit</b></p>

<p><i>val set_tags</i> : <b>bool -&gt; unit</b></p>

<p><b>pp_set_tags ppf b</b> turns on or off the treatment of semantic tags (default is off).</p>

<p><i>val pp_set_print_tags</i> : <b>formatter -&gt; bool -&gt; unit</b></p>

<p><i>val set_print_tags</i> : <b>bool -&gt; unit</b></p>

<p><b>pp_set_print_tags ppf b</b> turns on or off the tag-printing operations.</p>

<p><i>val pp_set_mark_tags</i> : <b>formatter -&gt; bool -&gt; unit</b></p>

<p><i>val set_mark_tags</i> : <b>bool -&gt; unit</b></p>

<p><b>pp_set_mark_tags ppf b</b> turns on or off the tag-marking operations.</p>

<p><i>val pp_get_print_tags</i> : <b>formatter -&gt; unit -&gt; bool</b></p>

<p><i>val get_print_tags</i> : <b>unit -&gt; bool</b></p>
<p>Return the current status of tag-printing operations.</p>

<p><i>val pp_get_mark_tags</i> : <b>formatter -&gt; unit -&gt; bool</b></p>

<p><i>val get_mark_tags</i> : <b>unit -&gt; bool</b></p>
<p>Return the current status of tag-marking operations.</p>

<p><i>val pp_set_formatter_out_channel</i> : <b>formatter -&gt; out_channel -&gt; unit</b></p>
 <h3>Redirecting the standard formatter output</h3>
<p><i>val set_formatter_out_channel</i> : <b>out_channel -&gt; unit</b></p>
<p>Redirect the standard pretty-printer output to the given channel. (All the output functions of the standard formatter are set to the default output functions printing to the given channel.)</p>

<p><b>set_formatter_out_channel</b> is equivalent to <b>Format.pp_set_formatter_out_channel</b> <b>std_formatter</b> .</p>

<p><i>val pp_set_formatter_output_functions</i> : <b>formatter -&gt; (string -&gt; int -&gt; int -&gt; unit) -&gt; (unit -&gt; unit) -&gt; unit</b></p>

<p><i>val set_formatter_output_functions</i> : <b>(string -&gt; int -&gt; int -&gt; unit) -&gt; (unit -&gt; unit) -&gt; unit</b></p>

<p><b>pp_set_formatter_output_functions ppf out flush</b> redirects the standard pretty-printer output functions to the functions <b>out</b> and <b>flush</b> .</p>
<p>The <b>out</b> function performs all the pretty-printer string output. It is called with a string <b>s</b> , a start position <b>p</b> , and a number of characters <b>n</b> ; it is supposed to output characters <b>p</b> to <b>p + n - 1</b> of <b>s</b> .</p>
<p>The <b>flush</b> function is called whenever the pretty-printer is flushed (via conversion <b>%!</b> , or pretty-printing indications <b>@?</b> or <b>@.</b> , or using low level functions <b>print_flush</b> or <b>print_newline</b> ).</p>

<p><i>val pp_get_formatter_output_functions</i> : <b>formatter -&gt; unit -&gt; (string -&gt; int -&gt; int -&gt; unit) * (unit -&gt; unit)</b></p>

<p><i>val get_formatter_output_functions</i> : <b>unit -&gt; (string -&gt; int -&gt; int -&gt; unit) * (unit -&gt; unit)</b></p>
<p>Return the current output functions of the standard pretty-printer.</p>

 <h3>Redefining formatter output</h3>
<p>The <b>Format</b> module is versatile enough to let you completely redefine the meaning of pretty-printing output: you may provide your own functions to define how to handle indentation, line splitting, and even printing of all the characters that have to be printed!</p> <h3>Redefining output functions</h3>
<p><i>type formatter_out_functions</i> = { <br/> out_string : <b>string -&gt; int -&gt; int -&gt; unit</b> ; <br/> out_width : <b>string -&gt; pos:int -&gt; len:int -&gt; int</b> ; (* .B &quot;Since&quot; 5.4 <br/> *) <br/> out_flush : <b>unit -&gt; unit</b> ; <br/> out_newline : <b>unit -&gt; unit</b> ; <br/> out_spaces : <b>int -&gt; unit</b> ; <br/> out_indent : <b>int -&gt; unit</b> ; (* .B &quot;Since&quot; 4.06 <br/> *) <br/> }</p>

<p>The set of output functions specific to a formatter:</p>
<p>-the <b>out_string</b> function performs all the pretty-printer string output. It is called with a string <b>s</b> , a start position <b>p</b> , and a number of characters <b>n</b> ; it is supposed to output characters <b>p</b> to <b>p + n - 1</b> of <b>s</b> .</p>
<p>-the <b>out_width</b> function informs the formatting engine of the width of the substring as rendered on the output device. Explicit width information as provided by <b>@&lt;n&gt;</b> , <b>Format.pp_print_as</b> or <b>Format.pp_print_substring_as</b> takes priority over this function. Moreover, the formatting engine evaluates the width of the string arguments of <b>Format.pp_print_string</b> and substring arguments of <b>Format.pp_print_substring</b> as a whole. Consequently, <b>out_width</b> can be used to compute an approximative width for unicode substrings.</p>
<p>-the <b>out_flush</b> function flushes the pretty-printer output device.</p>
<p>- <b>out_newline</b> is called to open a new line when the pretty-printer splits the line.</p>
<p>-the <b>out_spaces</b> function outputs spaces when a break hint leads to spaces instead of a line split. It is called with the number of spaces to output.</p>
<p>-the <b>out_indent</b> function performs new line indentation when the pretty-printer splits the line. It is called with the indentation value of the new line.</p>
<p>By default:</p>
<p>-fields <b>out_string</b> and <b>out_flush</b> are output device specific; (e.g. <b>output_string</b> and <b>flush</b> for a <b>out_channel</b> device, or <b>Buffer.add_substring</b> and <b>ignore</b> for a <b>Buffer.t</b> output device),</p>
<p>-field <b>out_width</b> is the number of unicode scalar values (see <b>Format.utf_8_scalar_width</b> ) in the substring.</p>
<p>-field <b>out_newline</b> is equivalent to <b>out_string &quot;\n&quot; 0 1</b> ;</p>
<p>-fields <b>out_spaces</b> and <b>out_indent</b> are equivalent to <b>out_string (String.make n ' ') 0 n</b> .</p>

<p><b>Since</b> 4.01</p>

<p><i>val pp_set_formatter_out_functions</i> : <b>formatter -&gt; formatter_out_functions -&gt; unit</b></p>

<p><i>val set_formatter_out_functions</i> : <b>formatter_out_functions -&gt; unit</b></p>

<p><b>pp_set_formatter_out_functions ppf out_funs</b> Set all the pretty-printer output functions of <b>ppf</b> to those of argument <b>out_funs</b> ,</p>
<p>This way, you can change the meaning of indentation (which can be something else than just printing space characters) and the meaning of new lines opening (which can be connected to any other action needed by the application at hand).</p>
<p>Reasonable defaults for functions <b>out_spaces</b> , <b>out_newline</b> , and <b>out_width</b> are respectively <b>out_funs.out_string (String.make n ' ') 0 n</b> , <b>out_funs.out_string &quot;\n&quot; 0 1</b> and <b>Format.utf_8_scalar_width</b> .</p>

<p><b>Since</b> 4.01</p>

<p><i>val pp_get_formatter_out_functions</i> : <b>formatter -&gt; unit -&gt; formatter_out_functions</b></p>

<p><i>val get_formatter_out_functions</i> : <b>unit -&gt; formatter_out_functions</b></p>
<p>Return the current output functions of the pretty-printer, including line splitting and indentation functions. Useful to record the current setting and restore it afterwards.</p>

<p><b>Since</b> 4.01</p>

<p><i>val utf_8_scalar_width</i> : <b>string -&gt; pos:int -&gt; len:int -&gt; int</b></p>

<p><b>utf_8_scalar_width s ~pos ~len</b> is the number of unicode scalar values in the substring <b>String.sub s pos len</b> . Invalid byte sequences are implictly replaced by <b>U+FFFD</b> since this yields a better width approximation for other ascii-based encoding scheme like ISO-8859-15. This is the default <b>out_width</b> function since OCaml 5.4.</p>

<p><b>Since</b> 5.4</p>

<p><i>val ascii_width</i> : <b>string -&gt; pos:int -&gt; len:int -&gt; int</b></p>

<p><b>ascii_width s ~pos ~len</b> is <b>len</b> .</p>

<p><b>Since</b> 5.4</p>

 <h3>Redefining semantic tag operations</h3>
<p><i>type formatter_stag_functions</i> = { <br/> mark_open_stag : <b>stag -&gt; string</b> ; <br/> mark_close_stag : <b>stag -&gt; string</b> ; <br/> print_open_stag : <b>stag -&gt; unit</b> ; <br/> print_close_stag : <b>stag -&gt; unit</b> ; <br/> }</p>

<p>The semantic tag handling functions specific to a formatter: <b>mark</b> versions are the 'tag-marking' functions that associate a string marker to a tag in order for the pretty-printing engine to write those markers as 0 length tokens in the output device of the formatter. <b>print</b> versions are the 'tag-printing' functions that can perform regular printing when a tag is closed or opened.</p>

<p><b>Since</b> 4.08</p>

<p><i>val pp_set_formatter_stag_functions</i> : <b>formatter -&gt; formatter_stag_functions -&gt; unit</b></p>

<p><i>val set_formatter_stag_functions</i> : <b>formatter_stag_functions -&gt; unit</b></p>

<p><b>pp_set_formatter_stag_functions ppf tag_funs</b> changes the meaning of opening and closing semantic tag operations to use the functions in <b>tag_funs</b> when printing on <b>ppf</b> .</p>
<p>When opening a semantic tag with name <b>t</b> , the string <b>t</b> is passed to the opening tag-marking function (the <b>mark_open_stag</b> field of the record <b>tag_funs</b> ), that must return the opening tag marker for that name. When the next call to <b>close_stag ()</b> happens, the semantic tag name <b>t</b> is sent back to the closing tag-marking function (the <b>mark_close_stag</b> field of record <b>tag_funs</b> ), that must return a closing tag marker for that name.</p>
<p>The <b>print_</b> field of the record contains the tag-printing functions that are called at tag opening and tag closing time, to output regular material in the pretty-printer queue.</p>

<p><b>Since</b> 4.08</p>

<p><i>val pp_get_formatter_stag_functions</i> : <b>formatter -&gt; unit -&gt; formatter_stag_functions</b></p>

<p><i>val get_formatter_stag_functions</i> : <b>unit -&gt; formatter_stag_functions</b></p>
<p>Return the current semantic tag operation functions of the standard pretty-printer.</p>

<p><b>Since</b> 4.08</p>

 <h3>Defining formatters</h3>
<p>Defining new formatters permits unrelated output of material in parallel on several output devices. All the parameters of a formatter are local to the formatter: right margin, maximum indentation limit, maximum number of pretty-printing boxes simultaneously open, ellipsis, and so on, are specific to each formatter and may be fixed independently.</p>
<p>For instance, given a <b>Buffer.t</b> buffer <b>b</b> , <b>Format.formatter_of_buffer</b> <b>b</b> returns a new formatter using buffer <b>b</b> as its output device. Similarly, given a <b>out_channel</b> output channel <b>oc</b> , <b>Format.formatter_of_out_channel</b> <b>oc</b> returns a new formatter using channel <b>oc</b> as its output device.</p>
<p>Alternatively, given <b>out_funs</b> , a complete set of output functions for a formatter, then <b>Format.formatter_of_out_functions</b> <b>out_funs</b> computes a new formatter using those functions for output.</p>
<p><i>val formatter_of_out_channel</i> : <b>out_channel -&gt; formatter</b></p>

<p><b>formatter_of_out_channel oc</b> returns a new formatter writing to the corresponding output channel <b>oc</b> .</p>

<p><i>val synchronized_formatter_of_out_channel</i> : <b>out_channel -&gt; formatter Domain.DLS.key</b></p>

<p><b>synchronized_formatter_of_out_channel oc</b> returns the key to the domain-local state that holds the domain-local formatter for writing to the corresponding output channel <b>oc</b> .</p>
<p>When the formatter is used with multiple domains, the output from the domains will be interleaved with each other at points where the formatter is flushed, such as with <b>Format.print_flush</b> .</p>

<p><b>Alert unstable.</b></p>

<p><i>val std_formatter</i> : <b>formatter</b></p>
<p>The initial domain's standard formatter to write to standard output.</p>
<p>It is defined as <b>Format.formatter_of_out_channel</b> <b>stdout</b> .</p>

<p><i>val get_std_formatter</i> : <b>unit -&gt; formatter</b></p>

<p><b>get_std_formatter ()</b> returns the current domain's standard formatter used to write to standard output.</p>

<p><b>Since</b> 5.0</p>

<p><i>val err_formatter</i> : <b>formatter</b></p>
<p>The initial domain's formatter to write to standard error.</p>
<p>It is defined as <b>Format.formatter_of_out_channel</b> <b>stderr</b> .</p>

<p><i>val get_err_formatter</i> : <b>unit -&gt; formatter</b></p>

<p><b>get_err_formatter ()</b> returns the current domain's formatter used to write to standard error.</p>

<p><b>Since</b> 5.0</p>

<p><i>val formatter_of_buffer</i> : <b>Buffer.t -&gt; formatter</b></p>

<p><b>formatter_of_buffer b</b> returns a new formatter writing to buffer <b>b</b> . At the end of pretty-printing, the formatter must be flushed using <b>Format.pp_print_flush</b> or <b>Format.pp_print_newline</b> , to print all the pending material into the buffer.</p>

<p><i>val stdbuf</i> : <b>Buffer.t</b></p>
<p>The initial domain's string buffer in which <b>str_formatter</b> writes.</p>

<p><i>val get_stdbuf</i> : <b>unit -&gt; Buffer.t</b></p>

<p><b>get_stdbuf ()</b> returns the current domain's string buffer in which the current domain's string formatter writes.</p>

<p><b>Since</b> 5.0</p>

<p><i>val str_formatter</i> : <b>formatter</b></p>
<p>The initial domain's formatter to output to the <b>Format.stdbuf</b> string buffer.</p>

<p><b>str_formatter</b> is defined as <b>Format.formatter_of_buffer</b> <b>Format.stdbuf</b> .</p>

<p><i>val get_str_formatter</i> : <b>unit -&gt; formatter</b></p>
<p>The current domain's formatter to output to the current domains string buffer.</p>

<p><b>Since</b> 5.0</p>

<p><i>val flush_str_formatter</i> : <b>unit -&gt; string</b></p>
<p>Returns the material printed with <b>str_formatter</b> of the current domain, flushes the formatter and resets the corresponding buffer.</p>

<p><i>val make_formatter</i> : <b>(string -&gt; int -&gt; int -&gt; unit) -&gt; (unit -&gt; unit) -&gt; formatter</b></p>

<p><b>make_formatter out flush</b> returns a new formatter that outputs with function <b>out</b> , and flushes with function <b>flush</b> .</p>
<p>For instance,</p>
<pre>    make_formatter
      (Stdlib.output_substring oc)
      (fun () -&gt; Stdlib.flush oc)
  
</pre><p>returns a formatter to the <b>out_channel</b> <b>oc</b> .</p>

<p><i>val make_synchronized_formatter</i> : <b>(string -&gt; int -&gt; int -&gt; unit) -&gt;</b> <b>(unit -&gt; unit) -&gt; formatter Domain.DLS.key</b></p>

<p><b>make_synchronized_formatter out flush</b> returns the key to the domain-local state that holds the domain-local formatter that outputs with function <b>out</b> , and flushes with function <b>flush</b> .</p>
<p>When the formatter is used with multiple domains, the output from the domains will be interleaved with each other at points where the formatter is flushed, such as with <b>Format.print_flush</b> .</p>

<p><b>Since</b> 5.0</p>

<p><b>Alert unstable.</b></p>

<p><i>val formatter_of_out_functions</i> : <b>formatter_out_functions -&gt; formatter</b></p>

<p><b>formatter_of_out_functions out_funs</b> returns a new formatter that writes with the set of output functions <b>out_funs</b> .</p>
<p>See definition of type <b>Format.formatter_out_functions</b> for the meaning of argument <b>out_funs</b> .</p>

<p><b>Since</b> 4.06</p>

 <h3>Symbolic pretty-printing</h3>
<p>Symbolic pretty-printing is pretty-printing using a symbolic formatter, i.e. a formatter that outputs symbolic pretty-printing items.</p>
<p>When using a symbolic formatter, all regular pretty-printing activities occur but output material is symbolic and stored in a buffer of output items. At the end of pretty-printing, flushing the output buffer allows post-processing of symbolic output before performing low level output operations.</p>
<p>In practice, first define a symbolic output buffer <b>b</b> using:</p>
<p>- <b>let sob = make_symbolic_output_buffer ()</b> . Then define a symbolic formatter with:</p>
<p>- <b>let ppf = formatter_of_symbolic_output_buffer sob</b></p>
<p>Use symbolic formatter <b>ppf</b> as usual, and retrieve symbolic items at end of pretty-printing by flushing symbolic output buffer <b>sob</b> with:</p>
<p>- <b>flush_symbolic_output_buffer sob</b> .</p>

<p><i>type symbolic_output_item</i> = <br/> | Output_flush (* symbolic flush command <br/> *) <br/> | Output_newline (* symbolic newline command <br/> *) <br/> | Output_string <b>of</b> <b>string</b> <i> </i> <br/> (* <b>Output_string s</b> : symbolic output for string <b>s</b></p>
<p> <br/> *) <br/> | Output_spaces <b>of</b> <b>int</b> <i> </i> <br/> (* <b>Output_spaces n</b> : symbolic command to output <b>n</b> spaces <br/> *) <br/> | Output_indent <b>of</b> <b>int</b> <i> </i> <br/> (* <b>Output_indent i</b> : symbolic indentation of size <b>i</b></p>
<p> <br/> *)</p>

<p>Items produced by symbolic pretty-printers</p>

<p><b>Since</b> 4.06</p>

<p><i>type symbolic_output_buffer</i></p>

<p>The output buffer of a symbolic pretty-printer.</p>

<p><b>Since</b> 4.06</p>

<p><i>val make_symbolic_output_buffer</i> : <b>unit -&gt; symbolic_output_buffer</b></p>

<p><b>make_symbolic_output_buffer ()</b> returns a fresh buffer for symbolic output.</p>

<p><b>Since</b> 4.06</p>

<p><i>val clear_symbolic_output_buffer</i> : <b>symbolic_output_buffer -&gt; unit</b></p>

<p><b>clear_symbolic_output_buffer sob</b> resets buffer <b>sob</b> .</p>

<p><b>Since</b> 4.06</p>

<p><i>val get_symbolic_output_buffer</i> : <b>symbolic_output_buffer -&gt; symbolic_output_item list</b></p>

<p><b>get_symbolic_output_buffer sob</b> returns the contents of buffer <b>sob</b> .</p>

<p><b>Since</b> 4.06</p>

<p><i>val flush_symbolic_output_buffer</i> : <b>symbolic_output_buffer -&gt; symbolic_output_item list</b></p>

<p><b>flush_symbolic_output_buffer sob</b> returns the contents of buffer <b>sob</b> and resets buffer <b>sob</b> . <b>flush_symbolic_output_buffer sob</b> is equivalent to <b>let items = get_symbolic_output_buffer sob in</b> <br/> clear_symbolic_output_buffer sob; items</p>

<p><b>Since</b> 4.06</p>

<p><i>val add_symbolic_output_item</i> : <b>symbolic_output_buffer -&gt; symbolic_output_item -&gt; unit</b></p>

<p><b>add_symbolic_output_item sob itm</b> adds item <b>itm</b> to buffer <b>sob</b> .</p>

<p><b>Since</b> 4.06</p>

<p><i>val formatter_of_symbolic_output_buffer</i> : <b>symbolic_output_buffer -&gt; formatter</b></p>

<p><b>formatter_of_symbolic_output_buffer sob</b> returns a symbolic formatter that outputs to <b>symbolic_output_buffer</b> <b>sob</b> .</p>

<p><b>Since</b> 4.06</p>

 <h3>Convenience formatting functions.</h3>
<p><i>val pp_print_iter</i> : <b>?pp_sep:(formatter -&gt; unit -&gt; unit) -&gt;</b> <b>(('a -&gt; unit) -&gt; 'b -&gt; unit) -&gt;</b> <b>(formatter -&gt; 'a -&gt; unit) -&gt; formatter -&gt; 'b -&gt; unit</b></p>

<p><b>pp_print_iter ~pp_sep iter pp_v ppf v</b> formats on <b>ppf</b> the iterations of <b>iter</b> over a collection <b>v</b> of values using <b>pp_v</b> . Iterations are separated by <b>pp_sep</b> (defaults to <b>Format.pp_print_cut</b> ).</p>

<p><b>Since</b> 5.1</p>

<p><i>val pp_print_list</i> : <b>?pp_sep:(formatter -&gt; unit -&gt; unit) -&gt;</b> <b>(formatter -&gt; 'a -&gt; unit) -&gt; formatter -&gt; 'a list -&gt; unit</b></p>

<p><b>pp_print_list ?pp_sep pp_v ppf l</b> prints items of list <b>l</b> , using <b>pp_v</b> to print each item, and calling <b>pp_sep</b> between items ( <b>pp_sep</b> defaults to <b>Format.pp_print_cut</b> ). Does nothing on empty lists.</p>

<p><b>Since</b> 4.02</p>

<p><i>val pp_print_array</i> : <b>?pp_sep:(formatter -&gt; unit -&gt; unit) -&gt;</b> <b>(formatter -&gt; 'a -&gt; unit) -&gt; formatter -&gt; 'a array -&gt; unit</b></p>

<p><b>pp_print_array ?pp_sep pp_v ppf a</b> prints items of array <b>a</b> , using <b>pp_v</b> to print each item, and calling <b>pp_sep</b> between items ( <b>pp_sep</b> defaults to <b>Format.pp_print_cut</b> ). Does nothing on empty arrays.</p>
<p>If <b>a</b> is mutated after <b>pp_print_array</b> is called, the printed values may not be what is expected because <b>Format</b> can delay the printing. This can be avoided by flushing <b>ppf</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val pp_print_seq</i> : <b>?pp_sep:(formatter -&gt; unit -&gt; unit) -&gt;</b> <b>(formatter -&gt; 'a -&gt; unit) -&gt;</b> <b>formatter -&gt; 'a Seq.t -&gt; unit</b></p>

<p><b>pp_print_seq ?pp_sep pp_v ppf s</b> prints items of sequence <b>s</b> , using <b>pp_v</b> to print each item, and calling <b>pp_sep</b> between items ( <b>pp_sep</b> defaults to <b>Format.pp_print_cut</b> . Does nothing on empty sequences.</p>
<p>This function does not terminate on infinite sequences.</p>

<p><b>Since</b> 4.12</p>

<p><i>val pp_print_text</i> : <b>formatter -&gt; string -&gt; unit</b></p>

<p><b>pp_print_text ppf s</b> prints <b>s</b> with spaces and newlines respectively printed using <b>Format.pp_print_space</b> and <b>Format.pp_force_newline</b> .</p>

<p><b>Since</b> 4.02</p>

<p><i>val format_text</i> : <b>('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) format6</b></p>

<p><b>format_text fmt</b> replaces spaces and newlines in the format string literal <b>fmt</b> with hint breaks or forced newlines:</p>
<p>-Blank lines (lines made only of spaces ( <b>U+0020</b> )) are replaced by <b>&quot;@n&quot;</b> .</p>
<p>-Sequences of spaces and a newline ( <b>U+000A</b> ) preceding a blank line are replaced by <b>&quot;@n&quot;</b> : blank lines remain blank lines in the output.</p>
<p>-Remaining sequences made of <b>k</b> spaces and newlines are replaced by <b>&quot;@;&lt;0 k'&gt;&quot;</b> where <b>k' = max 1 k</b> is at least <b>1</b> .</p>
<p>-Breaks can be avoided using non-breaking space characters ( <b>U+00A0</b> ).</p>
<p>-Lines can be forced by using <b>&quot;@\n&quot;</b></p>

<p><b>Since</b> 5.4</p>

<p><i>val pp_print_option</i> : <b>?none:(formatter -&gt; unit -&gt; unit) -&gt;</b> <b>(formatter -&gt; 'a -&gt; unit) -&gt; formatter -&gt; 'a option -&gt; unit</b></p>

<p><b>pp_print_option ?none pp_v ppf o</b> prints <b>o</b> on <b>ppf</b> using <b>pp_v</b> if <b>o</b> is <b>Some v</b> and <b>none</b> if it is <b>None</b> . <b>none</b> prints nothing by default.</p>

<p><b>Since</b> 4.08</p>

<p><i>val pp_print_result</i> : <b>ok:(formatter -&gt; 'a -&gt; unit) -&gt;</b> <b>error:(formatter -&gt; 'e -&gt; unit) -&gt;</b> <b>formatter -&gt; ('a, 'e) result -&gt; unit</b></p>

<p><b>pp_print_result ~ok ~error ppf r</b> prints <b>r</b> on <b>ppf</b> using <b>ok</b> if <b>r</b> is <b>Ok _</b> and <b>error</b> if <b>r</b> is <b>Error _</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val pp_print_either</i> : <b>left:(formatter -&gt; 'a -&gt; unit) -&gt;</b> <b>right:(formatter -&gt; 'b -&gt; unit) -&gt;</b> <b>formatter -&gt; ('a, 'b) Either.t -&gt; unit</b></p>

<p><b>pp_print_either ~left ~right ppf e</b> prints <b>e</b> on <b>ppf</b> using <b>left</b> if <b>e</b> is <b>Either.Left _</b> and <b>right</b> if <b>e</b> is <b>Either.Right _</b> .</p>

<p><b>Since</b> 4.13</p>

 <h3>Formatted pretty-printing</h3>
<p>Module <b>Format</b> provides a complete set of <b>printf</b> like functions for pretty-printing using format string specifications.</p>
<p>Specific annotations may be added in the format strings to give pretty-printing commands to the pretty-printing engine.</p>
<p>Those annotations are introduced in the format strings using the <b>@</b> character. For instance, <b>@</b> means a space break, <b>@,</b> means a cut, <b>@[</b> opens a new box, and <b>@]</b> closes the last open box.</p>
<p><i>val fprintf</i> : <b>formatter -&gt; ('a, formatter, unit) format -&gt; 'a</b></p>

<p><b>fprintf ff fmt arg1 ... argN</b> formats the arguments <b>arg1</b> to <b>argN</b> according to the format string <b>fmt</b> , and outputs the resulting string on the formatter <b>ff</b> .</p>
<p>The format string <b>fmt</b> is a character string which contains three types of objects: plain characters and conversion specifications as specified in the <b>Printf</b> module, and pretty-printing indications specific to the <b>Format</b> module.</p>
<p>The pretty-printing indication characters are introduced by a <b>@</b> character, and their meanings are:</p>
<p>- <b>@[</b> : open a pretty-printing box. The type and offset of the box may be optionally specified with the following syntax: the <b>&lt;</b> character, followed by an optional box type indication, then an optional integer offset, and the closing <b>&gt;</b> character. Pretty-printing box type is one of <b>h</b> , <b>v</b> , <b>hv</b> , <b>b</b> , or <b>hov</b> . ' <b>h</b> ' stands for an 'horizontal' pretty-printing box, ' <b>v</b> ' stands for a 'vertical' pretty-printing box, ' <b>hv</b> ' stands for an 'horizontal/vertical' pretty-printing box, ' <b>b</b> ' stands for an 'horizontal-or-vertical' pretty-printing box demonstrating indentation, ' <b>hov</b> ' stands a simple 'horizontal-or-vertical' pretty-printing box. For instance, <b>@[&lt;hov 2&gt;</b> opens an 'horizontal-or-vertical' pretty-printing box with indentation 2 as obtained with <b>open_hovbox 2</b> . For more details about pretty-printing boxes, see the various box opening functions <b>open_*box</b> .</p>
<p>- <b>@]</b> : close the most recently opened pretty-printing box.</p>
<p>- <b>@,</b> : output a 'cut' break hint, as with <b>print_cut ()</b> .</p>
<p>- <b>@</b> : output a 'space' break hint, as with <b>print_space ()</b> .</p>
<p>- <b>@;</b> : output a 'full' break hint as with <b>print_break</b> . The <b>nspaces</b> and <b>offset</b> parameters of the break hint may be optionally specified with the following syntax: the <b>&lt;</b> character, followed by an integer <b>nspaces</b> value, then an integer <b>offset</b> , and a closing <b>&gt;</b> character. If no parameters are provided, the full break defaults to a 'space' break hint.</p>
<p>- <b>@.</b> : flush the pretty-printer and split the line, as with <b>print_newline ()</b> .</p>
<p>- <b>@&lt;n&gt;</b> : print the following item as if it were of length <b>n</b> . Hence, <b>printf &quot;@&lt;0&gt;%s&quot; arg</b> prints <b>arg</b> as a zero length string. If <b>@&lt;n&gt;</b> is not followed by a conversion specification, then the following character of the format is printed as if it were of length <b>n</b> .</p>
<p>- <b>@{</b> : open a semantic tag. The name of the tag may be optionally specified with the following syntax: the <b>&lt;</b> character, followed by an optional string specification, and the closing <b>&gt;</b> character. The string specification is any character string that does not contain the closing character <b>'&gt;'</b> . If omitted, the tag name defaults to the empty string. For more details about semantic tags, see the functions <b>Format.open_stag</b> and <b>Format.close_stag</b> .</p>
<p>- <b>@}</b> : close the most recently opened semantic tag.</p>
<p>- <b>@?</b> : flush the pretty-printer as with <b>print_flush ()</b> . This is equivalent to the conversion <b>%!</b> .</p>
<p>- <b>@\n</b> : force a newline, as with <b>force_newline ()</b> , not the normal way of pretty-printing, you should prefer using break hints inside a vertical pretty-printing box.</p>
<p>Note: To prevent the interpretation of a <b>@</b> character as a pretty-printing indication, escape it with a <b>%</b> character. Old quotation mode <b>@@</b> is deprecated since it is not compatible with formatted input interpretation of character <b>'@'</b> .</p>
<p>Example: <b>printf &quot;@[%s@ %d@]@.&quot; &quot;x =&quot; 1</b> is equivalent to <b>open_box (); print_string &quot;x =&quot;; print_space ();</b> <br/> print_int 1; close_box (); print_newline () . It prints <b>x = 1</b> within a pretty-printing 'horizontal-or-vertical' box.</p>
<p><i>val printf</i> : <b>('a, formatter, unit) format -&gt; 'a</b></p>
<p>Same as <b>fprintf</b> above, but output on <b>get_std_formatter ()</b> .</p>
<p>It is defined similarly to <b>fun fmt -&gt; fprintf (get_std_formatter ()) fmt</b> but delays calling <b>get_std_formatter</b> until after the final argument required by the <b>format</b> is received. When used with multiple domains, the output from the domains will be interleaved with each other at points where the formatter is flushed, such as with <b>Format.print_flush</b> .</p>

<p><i>val eprintf</i> : <b>('a, formatter, unit) format -&gt; 'a</b></p>
<p>Same as <b>fprintf</b> above, but output on <b>get_err_formatter ()</b> .</p>
<p>It is defined similarly to <b>fun fmt -&gt; fprintf (get_err_formatter ()) fmt</b> but delays calling <b>get_err_formatter</b> until after the final argument required by the <b>format</b> is received. When used with multiple domains, the output from the domains will be interleaved with each other at points where the formatter is flushed, such as with <b>Format.print_flush</b> .</p>

<p><i>val sprintf</i> : <b>('a, unit, string) format -&gt; 'a</b></p>
<p>Same as <b>printf</b> above, but instead of printing on a formatter, returns a string containing the result of formatting the arguments. Note that the pretty-printer queue is flushed at the end of each call to <b>sprintf</b> . Note that if your format string contains a <b>%a</b> , you should use <b>asprintf</b> .</p>
<p>In case of multiple and related calls to <b>sprintf</b> to output material on a single string, you should consider using <b>fprintf</b> with the predefined formatter <b>str_formatter</b> and call <b>flush_str_formatter ()</b> to get the final result.</p>
<p>Alternatively, you can use <b>Format.fprintf</b> with a formatter writing to a buffer of your own: flushing the formatter and the buffer at the end of pretty-printing returns the desired string.</p>

<p><i>val asprintf</i> : <b>('a, formatter, unit, string) format4 -&gt; 'a</b></p>
<p>Same as <b>printf</b> above, but instead of printing on a formatter, returns a string containing the result of formatting the arguments. The type of <b>asprintf</b> is general enough to interact nicely with <b>%a</b> conversions.</p>

<p><b>Since</b> 4.01</p>

<p><i>val dprintf</i> : <b>('a, formatter, unit, formatter -&gt; unit) format4 -&gt; 'a</b></p>
<p>Same as <b>Format.fprintf</b> , except the formatter is the last argument. <b>dprintf &quot;...&quot; a b c</b> is a function of type <b>formatter -&gt; unit</b> which can be given to a format specifier <b>%t</b> .</p>
<p>This can be used as a replacement for <b>Format.asprintf</b> to delay formatting decisions. Using the string returned by <b>Format.asprintf</b> in a formatting context forces formatting decisions to be taken in isolation, and the final string may be created prematurely. <b>Format.dprintf</b> allows delay of formatting decisions until the final formatting context is known. For example:</p>
<pre>  let t = Format.dprintf &quot;%i@ %i@ %i&quot; 1 2 3 in
  ...
  Format.printf &quot;@[&lt;v&gt;%t@]&quot; t
</pre>

<p><b>Since</b> 4.08</p>

<p><i>val ifprintf</i> : <b>formatter -&gt; ('a, formatter, unit) format -&gt; 'a</b></p>
<p>Same as <b>fprintf</b> above, but does not print anything. Useful to ignore some material when conditionally printing.</p>

<p><b>Since</b> 3.10</p>

<p>Formatted Pretty-Printing with continuations.</p>
<p><i>val kfprintf</i> : <b>(formatter -&gt; 'a) -&gt;</b> <b>formatter -&gt; ('b, formatter, unit, 'a) format4 -&gt; 'b</b></p>
<p>Same as <b>fprintf</b> above, but instead of returning immediately, passes the formatter to its first argument at the end of printing.</p>

<p><i>val kdprintf</i> : <b>((formatter -&gt; unit) -&gt; 'a) -&gt;</b> <b>('b, formatter, unit, 'a) format4 -&gt; 'b</b></p>
<p>Same as <b>Format.dprintf</b> above, but instead of returning immediately, passes the suspended printer to its first argument at the end of printing.</p>

<p><b>Since</b> 4.08</p>

<p><i>val ikfprintf</i> : <b>(formatter -&gt; 'a) -&gt;</b> <b>formatter -&gt; ('b, formatter, unit, 'a) format4 -&gt; 'b</b></p>
<p>Same as <b>kfprintf</b> above, but does not print anything. Useful to ignore some material when conditionally printing.</p>

<p><b>Since</b> 3.12</p>

<p><i>val ksprintf</i> : <b>(string -&gt; 'a) -&gt; ('b, unit, string, 'a) format4 -&gt; 'b</b></p>
<p>Same as <b>sprintf</b> above, but instead of returning the string, passes it to the first argument.</p>

<p><i>val kasprintf</i> : <b>(string -&gt; 'a) -&gt; ('b, formatter, unit, 'a) format4 -&gt; 'b</b></p>
<p>Same as <b>asprintf</b> above, but instead of returning the string, passes it to the first argument.</p>

<p><b>Since</b> 4.03</p>

 <h3>Examples</h3>
<p>A few warmup examples to get an idea of how Format is used.</p>
<p>We have a list <b>l</b> of pairs <b>(int * bool)</b> , which the toplevel prints for us:</p>

<pre><b># let l = List.init 20 (fun n -&gt; n, n mod 2 = 0)</b>
  val l : (int * bool) list =
  [(0, true); (1, false); (2, true); (3, false); (4, true); (5, false);
   (6, true); (7, false); (8, true); (9, false); (10, true); (11, false);
   (12, true); (13, false); (14, true); (15, false); (16, true); (17, false);
   (18, true); (19, false)]
 
</pre>
<p>If we want to print it ourself without the toplevel magic, we can try this:</p>

<pre>  # let pp_pair out (x,y) = Format.fprintf out &quot;(%d, %b)&quot; x y
  val pp_pair : Format.formatter -&gt; int * bool -&gt; unit = &lt;fun&gt;
  # Format.printf &quot;l: [@[&lt;hov&gt;%a@]]@.&quot;
    Format.(pp_print_list ~pp_sep:(fun out () -&gt; fprintf out &quot;;@ &quot;) pp_pair) l
    l: [(0, true); (1, false); (2, true); (3, false); (4, true); (5, false);
        (6, true); (7, false); (8, true); (9, false); (10, true); (11, false);
        (12, true); (13, false); (14, true); (15, false); (16, true);
        (17, false); (18, true); (19, false)]

  
</pre>
<p>What this does, briefly, is:</p>

<p>- <b>pp_pair</b> prints a pair <b>bool*int</b> surrounded in &quot;(&quot; &quot;)&quot;. It takes a formatter (into which formatting happens), and the pair itself. When printing is done it returns <b>()</b> .</p>

<p>- <b>Format.printf &quot;l = [@[&lt;hov&gt;%a@]]@.&quot; ... l</b> is like <b>printf</b> , but with additional formatting instructions (denoted with &quot;@&quot;). The pair &quot; <b>@[&lt;hov&gt;</b> &quot; and &quot; <b>@]</b> &quot; is a &quot;horizontal-or-vertical box&quot;.</p>

<p>-&quot;@.&quot; ends formatting with a newline. It is similar to &quot;\n&quot; but is also aware of the <b>Format.formatter</b> 's state. Do not use &quot;\n&quot; with <b>Format</b> .</p>

<p>-&quot;%a&quot; is a formatting instruction, like &quot;%d&quot; or &quot;%s&quot; for <b>printf</b> . However, where &quot;%d&quot; prints an integer and &quot;%s&quot; prints a string, &quot;%a&quot; takes a printer (of type <b>Format.formatter -&gt; 'a -&gt; unit</b> ) and a value (of type <b>'a</b> ) and applies the printer to the value. This is key to compositionality of printers.</p>

<p>-We build a list printer using <b>Format.pp_print_list ~pp_sep:(...) pp_pair</b> . <b>pp_print_list</b> takes an element printer and returns a list printer. The <b>?pp_sep</b> optional argument, if provided, is called in between each element to print a separator.</p>

<p>-Here, for a separator, we use <b>(fun out () -&gt; Format.fprintf out &quot;;@ &quot;)</b> . It prints &quot;;&quot;, and then &quot;@ &quot; which is a breaking space (either it prints &quot; &quot;, or it prints a newline if the box is about to overflow). This &quot;@ &quot; is responsible for the list printing splitting into several lines.</p>
<p>If we omit &quot;@ &quot;, we get an ugly single-line print:</p>

<pre><b># Format.printf &quot;l: [@[&lt;hov&gt;%a@]]@.&quot;</b>
      Format.(pp_print_list ~pp_sep:(fun out () -&gt; fprintf out &quot;; &quot;) pp_pair) l
  l: [(0, true); (1, false); (2, true); (* ... *); (18, true); (19, false)]
- : unit = ()
    
</pre>
<p>Generally, it is good practice to define custom printers for important types in your program. If, for example, you were to define basic geometry types like so:</p>

<pre>  type point = {
    x: float;
    y: float;
  }

  type rectangle = {
    ll: point; (* lower left *)
    ur: point; (* upper right *)
  }
  
</pre>
<p>For debugging purpose, or to display information in logs, or on the console, it would be convenient to define printers for these types. Here is an example of to do it. Note that &quot;%.3f&quot; is a <b>float</b> printer up to 3 digits of precision after the dot; &quot;%f&quot; would print as many digits as required, which is somewhat verbose; &quot;%h&quot; is an hexadecimal float printer.</p>

<pre>  let pp_point out (p:point) =
    Format.fprintf out &quot;{ @[x=%.3f;@ y=%.3f@] }&quot; p.x p.y

  let pp_rectangle out (r:rectangle) =
    Format.fprintf out &quot;{ @[ll=%a;@ ur=%a@] }&quot;
      pp_point r.ll pp_point r.ur
  
</pre>
<p>In the <b>.mli</b> file, we could have:</p>

<pre>    val pp_point : Format.formatter -&gt; point -&gt; unit

    val pp_rectangle : Format.formatter -&gt; rectangle -&gt; unit
  
</pre>
<p>These printers can now be used with &quot;%a&quot; inside other printers.</p>

<pre><b># Format.printf &quot;some rectangle: %a@.&quot;</b>
        (Format.pp_print_option pp_rectangle)
        (Some {ll={x=1.; y=2.}; ur={x=42.; y=500.12345}})
  some rectangle: { l={ x=1.000; y=2.000 }; ur={ x=42.000; y=500.123 } }

  # Format.printf &quot;no rectangle: %a@.&quot;
        (Format.pp_option pp_rectangle)
        None
  no rectangle:
  
</pre>
<p>See how we combine <b>pp_print_option</b> (option printer) and our newly defined rectangle printer, like we did with <b>pp_print_list</b> earlier.</p>
<p>For a more extensive tutorial, see &quot;Using the Format module&quot;.</p>
<p>A final note: the <b>Format</b> module is a starting point. The OCaml ecosystem has libraries that makes formatting easier and more expressive, with more combinators, more concise names, etc. An example of such a library is Fmt.</p>
<p>Automatic deriving of pretty-printers from type definitions is also possible, using https://github.com/ocaml-ppx/ppx_deriving or similar ppx derivers.</p>
