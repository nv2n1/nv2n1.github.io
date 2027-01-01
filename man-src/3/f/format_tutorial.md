---
title: "Format_tutorial(3)"
name: "format_tutorial"
section: "3"
letter: "f"
url: "/docs/linux/man/3-format_tutorial/"
description: "Format_tutorial – Using the Format module"
---

<p>Format_tutorial – Using the Format module</p> <h2>Module</h2>
<p>Module Format_tutorial</p> <h2>Documentation</h2>
<p>Module <b>Format_tutorial</b> <br/> : <b>sig end</b></p>

 <h3>Using the Format module</h3> <h3>Principles</h3>
<p>Line breaking is based on three concepts:</p>

<p>-boxes : a box is a logical pretty-printing unit, which defines a behaviour of the pretty-printing engine to display the material inside the box.</p>
<p>-break hints: a break hint is a directive to the pretty-printing engine that proposes to break the line here, if it is necessary to properly print the rest of the material. Otherwise, the pretty-printing engine never break lines (except &quot;in case of emergency&quot; to avoid very bad output). In short, a break hint tells the pretty printer that a line break here may be appropriate.</p>
<p>-indentation rules: When a line break occurs, the pretty-printing engines fixes the indentation (or amount of leading spaces) of the new line using indentation rules, as follows:</p>
<p>-A box can state the extra indentation of every new line opened in its scope. This extra indentation is named box breaking indentation.</p>
<p>-A break hint can also set the additional indentation of the new line it may fire. This extra indentation is named hint breaking indentation.</p>
<p>- If break hint <b>bh</b> fires a new line within box <b>b</b> , then the indentation of the new line is simply the sum of: the current indentation of box <b>b</b> + the additional box breaking indentation, as defined by box <b>b</b> + the additional hint breaking indentation, as defined by break hint <b>bh</b> .</p>

 <h3>Boxes</h3>
<p>There are 4 types of boxes. (The most often used is the &quot;hov&quot; box type, so skip the rest at first reading).</p>

<p>-horizontal box (h box, as obtained by the <b>Format.open_hbox</b> procedure): within this box, break hints do not lead to line breaks.</p>
<p>-vertical box (v box, as obtained by the <b>Format.open_vbox</b> procedure): within this box, every break hint lead to a new line.</p>
<p>-vertical/horizontal box (hv box, as obtained by the <b>Format.open_hvbox</b> procedure): if it is possible, the entire box is written on a single line; otherwise, every break hint within the box leads to a new line.</p>
<p>-vertical or horizontal box (hov box, as obtained by the <b>Format.open_box</b> or <b>Format.open_hovbox</b> procedures): within this box, break hints are used to cut the line when there is no more room on the line. There are two kinds of &quot;hov&quot; boxes, you can find the details below. In first approximation, let me consider these two kinds of &quot;hov&quot; boxes as equivalent and obtained by calling the <b>Format.open_box</b> procedure.</p>
<p>Let me give an example. Suppose we can write 10 chars before the right margin (that indicates no more room). We represent any char as a <b>-</b> sign; characters <b>[</b> and <b>]</b> indicates the opening and closing of a box and <b>b</b> stands for a break hint given to the pretty-printing engine.</p>
<p>The output &quot;--b--b--&quot; is displayed like this (the <b>b</b> symbol stands for the value of the break that is explained below):</p>
<p>Within a &quot;h&quot; box:</p>

<pre>--b--b--
</pre>
<p>Within a &quot;v&quot; box:</p>

<pre>--b
--b
--
</pre>
<p>Within a &quot;hv&quot; box:</p>
<p>If there is enough room to print the box on the line:</p>

<pre>--b--b--
</pre>
<p>But &quot;---b---b---&quot; that cannot fit on the line is written</p>

<pre>---b
---b
---
</pre>
<p>Within a &quot;hov&quot; box:</p>
<p>If there is enough room to print the box on the line:</p>

<pre>--b--b--
</pre>
<p>But if &quot;---b---b---&quot; cannot fit on the line, it is written as</p>

<pre>---b---b
---
</pre>
<p>The first break hint does not lead to a new line, since there is enough room on the line. The second one leads to a new line since there is no more room to print the material following it. If the room left on the line were even shorter, the first break hint may lead to a new line and &quot;---b---b---&quot; is written as:</p>

<pre>---b
---b
---
</pre>
 <h3>Printing spaces</h3>
<p>Break hints are also used to output spaces (if the line is not split when the break is encountered, otherwise the new line indicates properly the separation between printing items). You output a break hint using <b>print_break sp indent</b> , and this sp integer is used to print &quot;sp&quot; spaces. Thus <b>print_break sp ...</b> may be thought as: print <b>sp</b> spaces or output a new line.</p>
<p>For instance, if b is <b>break 1 0</b> in the output &quot;--b--b--&quot;, we get</p>
<p>within a &quot;h&quot; box:</p>

<pre>-- -- --
</pre>
<p>within a &quot;v&quot; box:</p>

<pre>--
--
--
</pre>
<p>within a &quot;hv&quot; box:</p>
<pre>-- -- --
</pre>
<p>or, according to the remaining room on the line:</p>

<pre>--
--
--
</pre>
<p>and similarly for &quot;hov&quot; boxes.</p>
<p>Generally speaking, a printing routine using &quot;format&quot;, should not directly output white spaces: the routine should use break hints instead. (For instance <b>print_space ()</b> that is a convenient abbreviation for <b>print_break 1 0</b> and outputs a single space or break the line.)</p>
 <h3>Indentation of new lines</h3>
<p>The user gets 2 ways to fix the indentation of new lines:</p>
<p>When defining the box: when you open a box, you can fix the indentation added to each new line opened within that box.</p>
<p>For instance: <b>open_hovbox 1</b> opens a &quot;hov&quot; box with new lines indented 1 more than the initial indentation of the box. With output &quot;---[--b--b--b--&quot;, we get:</p>

<pre>---[--b--b
     --b--
</pre>
<p>with open_hovbox 2, we get</p>

<pre>---[--b--b
      --b--
</pre>
<p>Note: the [ sign in the display is not visible on the screen, it is just there to materialise the aperture of the pretty-printing box. Last &quot;screen&quot; stands for:</p>

<pre>-----b--b
     --b--
</pre>
<p>When defining the break that makes the new line. As said above, you output a break hint using <b>print_break sp indent</b> . The <b>indent</b> integer is used to fix the additional indentation of the new line. Namely, it is added to the default indentation offset of the box where the break occurs.</p>
<p>For instance, if [ stands for the opening of a &quot;hov&quot; box with 1 as extra indentation (as obtained by <b>open_hovbox 1</b> ), and b is <b>print_break 1 2</b> , then from output &quot;---[--b--b--b--&quot;, we get:</p>

<pre>   ---[-- --
         --
         --
</pre>
 <h3>Refinement on hov boxes</h3>
<p>The &quot;hov&quot; box type is refined into two categories.</p>

<p>-the vertical or horizontal packing box (as obtained by the <b>Format.open_hovbox</b> procedure): break hints are used to cut the line when there is no more room on the line; no new line occurs if there is enough room on the line.</p>
<p>-vertical or horizontal structural box (as obtained by the <b>Format.open_box</b> procedure): similar to the &quot;hov&quot; packing box, the break hints are used to cut the line when there is no more room on the line; in addition, break hints that can show the box structure lead to new lines even if there is enough room on the current line.</p>
<p>The difference between a packing and a structural &quot;hov&quot; box is shown by a routine that closes boxes and parentheses at the end of printing: with packing boxes, the closure of boxes and parentheses do not lead to new lines if there is enough room on the line, whereas with structural boxes each break hint will lead to a new line. For instance, when printing &quot;[(---[(----[(---b)]b)]b)]&quot;, where &quot;b&quot; is a break hint without extra indentation ( <b>print_cut ()</b> ). If &quot;[&quot; means opening of a packing &quot;hov&quot; box ( <b>Format.open_hovbox</b> 1), &quot;[(---[(----[(---b)]b)]b)]&quot; is printed as follows:</p>

<pre>(---
 (----
  (---)))
</pre>
<p>If we replace the packing boxes by structural boxes ( <b>Format.open_box</b> 1), each break hint that precedes a closing parenthesis can show the boxes structure, if it leads to a new line; hence &quot;[(---[(----[(---b)]b)]b)]&quot; is printed like this:</p>

<pre>(---
 (----
  (---
   )
  )
 )
</pre>
<p>Each break hint increases indentation by one, both for opening and closing parenthesis, because the parenthesis are just characters and don't have special meaning for the formatter. Notice that the closing parenthesis is not vertically aligned with the opening parenthesis.</p>
<p>We can line up the opening and closing parenthesis vertically in two ways:</p>

<p>-by using a break hint &quot;b&quot; with negative indentation that matches the opening indentation of the box `@;&lt;0 -1&gt;`, canceling it.</p>
<p>-by using an additional box, and making all boxes and break hints use no indentation: &quot;[([---[([----[([---]b)]]b)]]b)]&quot;</p>
<p>In both cases the output would be this:</p>

<pre>(---
 (----
  (---
  )
 )
)
</pre>
 <h3>Practical advice</h3>
<p>When writing a pretty-printing routine, follow these simple rules:</p>

<p>-Boxes must be opened and closed consistently ( <b>open_*</b> and <b>Format.close_box</b> must be nested like parentheses).</p>
<p>-Never hesitate to open a box.</p>
<p>-Output many break hints, otherwise the pretty-printer is in a bad situation where it tries to do its best, which is always &quot;worse than your bad&quot;.</p>
<p>-Break hints with negative indentation should only be used when you are sure that you don't exceed the indentation of the opening box (e.g. both part of the same function and an exact match). Exceeding the indentation of the opening box is not compositional.</p>
<p>-Do not try to force spacing using explicit spaces in the character strings. For each space you want in the output emit a break hint ( <b>print_space ()</b> ), unless you explicitly don't want the line to be broken here. For instance, imagine you want to pretty print an OCaml definition, more precisely a <b>let rec</b> <br/> ident = expression value definition. You will probably treat the first three spaces as &quot;unbreakable spaces&quot; and write them directly in the string constants for keywords, and print <b>&quot;let rec&quot;</b> before the identifier, and similarly write <b>=</b> to get an unbreakable space after the identifier; in contrast, the space after the <b>=</b> sign is certainly a break hint, since breaking the line after <b>=</b> is a usual (and elegant) way to indent the expression part of a definition. In short, it is often necessary to print unbreakable spaces; however, most of the time a space should be considered a break hint.</p>
<p>-Do not try to force new lines, let the pretty-printer do it for you: that's its only job. In particular, do not use <b>Format.force_newline</b> : this procedure effectively leads to a newline, but it also as the unfortunate side effect to partially reinitialise the pretty-printing engine, so that the rest of the printing material is noticeably messed up.</p>
<p>-Never put newline characters directly in the strings to be printed: pretty printing engine will consider this newline character as any other character written on the current line and this will completely mess up the output. Instead of new line characters use line break hints: if those break hints must always result in new lines, it just means that the surrounding box must be a vertical box!</p>
<p>-End your main program by a <b>print_newline ()</b> call, that flushes the pretty-printer tables (hence the output). (Note that the top-level loop of the interactive system does it as well, just before a new input.)</p>
 <h3>Printing to stdout: using printf</h3>
<p>The format module provides a general printing facility &quot;a la&quot; printf. In addition to the usual conversion facility provided by printf, you can write pretty-printing indications directly inside the format string (opening and closing boxes, indicating breaking hints, etc).</p>
<p>Pretty-printing annotations are introduced by the <b>@</b> symbol, directly into the string format. Almost any function of the <b>Format</b> module can be called from within a <b>printf</b> format string. For instance</p>

<p>-&quot; <b>@[</b> &quot; open a box (open_box 0). You may precise the type as an extra argument. For instance <b>@[&lt;hov n&gt;</b> is equivalent to <b>open_hovbox n</b> .</p>
<p>-&quot; <b>@]</b> &quot; close a box ( <b>close_box ()</b> ).</p>
<p>-&quot; <b>@</b> &quot; output a breakable space ( <b>print_space ()</b> ).</p>
<p>-&quot; <b>@,</b> &quot; output a break hint ( <b>print_cut ()</b> ).</p>
<p>-&quot; <b>@;&lt;n m&gt;</b> &quot; emit a &quot;full&quot; break hint ( <b>print_break n m</b> ).</p>
<p>-&quot; <b>@.</b> &quot; end the pretty-printing, closing all the boxes still opened ( <b>print_newline ()</b> ).</p>
<p>For instance</p>
<p>printf &quot;@[&lt;1&gt;%s@ =@ %d@ %s@]@.&quot; &quot;Prix TTC&quot; 100 &quot;Euros&quot;;; Prix TTC = 100 Euros - : unit = ()</p>
 <h3>A concrete example</h3>
<p>Let me give a full example: the shortest non trivial example you could imagine, that is the lambda calculus :)</p>
<p>Thus the problem is to pretty-print the values of a concrete data type that models a language of expressions that defines functions and their applications to arguments.</p>
<p>First, I give the abstract syntax of lambda-terms:</p>
<p>type lambda = | Lambda of string * lambda | Var of string | Apply of lambda * lambda ;;</p>
<p>I use the format library to print the lambda-terms:</p>
<p>open Format;; let ident = print_string;; let kwd = print_string;; val ident : string -&gt; unit = &lt;fun&gt; val kwd : string -&gt; unit = &lt;fun&gt; let rec print_exp0 = function | Var s -&gt; ident s | lam -&gt; open_hovbox 1; kwd &quot;(&quot;; print_lambda lam; kwd &quot;)&quot;; close_box () and print_app = function | e -&gt; open_hovbox 2; print_other_applications e; close_box () and print_other_applications f = match f with | Apply (f, arg) -&gt; print_app f; print_space (); print_exp0 arg | f -&gt; print_exp0 f and print_lambda = function | Lambda (s, lam) -&gt; open_hovbox 1; kwd &quot;\\&quot;; ident s; kwd &quot;.&quot;; print_space(); print_lambda lam; close_box() | e -&gt; print_app e;; val print_app : lambda -&gt; unit = &lt;fun&gt; val print_other_applications : lambda -&gt; unit = &lt;fun&gt; val print_lambda : lambda -&gt; unit = &lt;fun&gt;</p>
 <h3>Most general pretty-printing: using fprintf</h3>
<p>We use the <b>fprintf</b> function to write the most versatile version of the pretty-printing functions for lambda-terms. Now, the functions get an extra argument, namely a pretty-printing formatter (the ppf argument) where printing will occur. This way the printing routines are more general, since they can print on any formatter defined in the program (either printing to a file, or to <b>stdout</b> , to <b>stderr</b> , or even to a string). Furthermore, the pretty-printing functions are now compositional, since they may be used in conjunction with the special <b>%a</b> conversion, that prints a <b>fprintf</b> argument with a user's supplied function (these user's supplied functions also have a formatter as first argument).</p>
<p>Using <b>fprintf</b> , the lambda-terms printing routines can be written as follows:</p>
<p>open Format;; let ident ppf s = fprintf ppf &quot;%s&quot; s;; let kwd ppf s = fprintf ppf &quot;%s&quot; s;; val ident : Format.formatter -&gt; string -&gt; unit val kwd : Format.formatter -&gt; string -&gt; unit let rec pr_exp0 ppf = function | Var s -&gt; fprintf ppf &quot;%a&quot; ident s | lam -&gt; fprintf ppf &quot;@[&lt;1&gt;(%a)@]&quot; pr_lambda lam and pr_app ppf = function | e -&gt; fprintf ppf &quot;@[&lt;2&gt;%a@]&quot; pr_other_applications e and pr_other_applications ppf f = match f with | Apply (f, arg) -&gt; fprintf ppf &quot;%a@ %a&quot; pr_app f pr_exp0 arg | f -&gt; pr_exp0 ppf f and pr_lambda ppf = function | Lambda (s, lam) -&gt; fprintf ppf &quot;@[&lt;1&gt;%a%a%a@ %a@]&quot; kwd &quot;\\&quot; ident s kwd &quot;.&quot; pr_lambda lam | e -&gt; pr_app ppf e ;; val pr_app : Format.formatter -&gt; lambda -&gt; unit val pr_other_applications : Format.formatter -&gt; lambda -&gt; unit val pr_lambda : Format.formatter -&gt; lambda -&gt; unit</p>
<p>Given those general printing routines, procedures to print to <b>stdout</b> or <b>stderr</b> is just a matter of partial application:</p>
<p>let print_lambda = pr_lambda std_formatter;; let eprint_lambda = pr_lambda err_formatter;; val print_lambda : lambda -&gt; unit val eprint_lambda : lambda -&gt; unit</p>
