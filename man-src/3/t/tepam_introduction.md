---
title: "tepam_introduction(3)"
name: "tepam_introduction"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tepam_introduction/"
description: "tepam – An introduction into TEPAM, Tcl's Enhanced Procedure and Argument Manager"
---

<p>tepam – An introduction into TEPAM, Tcl's Enhanced Procedure and Argument Manager</p> <h2>DESCRIPTION</h2>
<p>This document is an informal introduction into TEPAM, the Tcl's Enhanced Procedure and Argument Manager. Detailed information to the TEPAM package is provided in the <i>tepam::procedure</i> and <i>tepam::argument_dialogbox</i> reference manuals.</p> <h2>OVERVIEW</h2>
<p>This package provides a new Tcl procedure declaration syntax that simplifies the implementation of procedure subcommands and the handling of the different types of procedure arguments like flags or switches, options, unnamed arguments, optional and mandatory options and arguments, default values, etc. Procedure declarations can be enriched with detailed information about the procedure and its arguments. This information is used for the following purposes:</p>
<p>First of all, a preamble is added in front of the body of a procedure that is declared with TEPAM. This preamble calls an argument manager that that uses the provided information to check the validity of the argument types and values before the procedure body is executed. Then, the information is used to generate help and usage texts if requested, or to generate clear error message in case an argument validation fails. The information also allows generating automatically graphical forms that allows an interactive definition of all arguments, in case a procedure is called interactively. And finally, the additional information helps self-commenting in a clean way the declaration of a procedure and of all its arguments.</p>
<p>The graphical form generator that creates the necessary argument specification forms for the interactive procedure calls is also available for other purposes than for procedure argument specifications. It allows creating code efficiently complex parameter entry forms that are usable independently from TEPAM's new procedure definition method.</p>
<p>Here is a short overview about all major TEPAM features:</p>
<ul> <li>New self-documenting procedure declaration syntax: The additional information to declare properly a procedure has not to be provided with additional statements, but can be added in a natural syntax directly into the procedure header.</li> <li>Easy way to specify subcommands: A subcommand is declared like a procedure, simply with a procedure name composed by a base name followed by a subcommand name. Sub-subcommands are created identically using simply procedure names composed by 3 words.</li> <li>Flexible usage of flags (switches), options (named arguments) and unnamed arguments. Option names are optionally automatically completed.</li> <li>Support for default values, mandatory/optional options and arguments, choice lists, value ranges, multiple usable options/arguments.</li> <li>Choice of a <i>named arguments first, unnamed arguments later</i> procedure calling style (typical for Tcl commands) or of an <i>unnamed arguments first, named arguments later</i> procedure calling style (typical for Tk commands).</li> <li>In case the <i>named arguments first, unnamed arguments later</i> style (Tcl) is selected: Clear separation between options and arguments via the &quot;--&quot; flag. The unnamed arguments can optionally be accessed as options (named arguments).</li> <li>Automatic type and value check before the procedure body is executed, taking into account validation ranges, choice lists and custom validation commands. Generation of clear error message if necessary.</li> <li>Many predefined types exist (integer, boolean, double, color, file, font, ...). Other application specific types can easily be added.</li> <li>Automatic help and usage text generation if a procedure is called with the <i>-help</i> flag.</li> <li>Automatic generation of an interactive argument definition form, in case a procedure is called with the <i>-interactive</i> flag.</li> <li>Procedure calls can be logged which is useful to get for interactively called procedures the command call lines.</li> <li>Powerful and code efficient generation of complex parameter definition forms.</li>
</ul> <h2>PROCEDURE DECLARATION</h2>
<p>TEPAM's procedure declaration syntax is simple and self-explaining. Instead of declaring a procedure with the Tcl key word <b>proc</b>, a procedure is declared with the TEPAM command <b>procedure</b> which takes as <b>proc</b> also 3 arguments: The procedure name, the procedure header and the procedure body.</p>
<p>The following example declares the subcommand <b>message</b> of the procedure <b>display</b>. This command has several named and unnamed arguments:</p> <pre><b>tepam::procedure</b> {display message} {
   -return            -
   -short_description &quot;Displays a simple message box&quot;
   -description       &quot;This procedure allows displaying a configurable message box.&quot;
   -args {
      {-mtype -default Warning -choices {Info Warning Error} -description &quot;Message type&quot;}
      {-font -type font -default {Arial 10 italic} -description &quot;Message text font&quot;}
      {-level -type integer -optional -range {1 10} -description &quot;Message level&quot;}
      {-fg -type color -default black -description &quot;Message color&quot;}
      {-bg -type color -optional -description &quot;Background color&quot;}
      {-no_border -type none -description &quot;Use a splash window style (no border)&quot;}
      {-log_file -type file -optional -description &quot;Optional message log file&quot;}
      {text -type string -multiple -description &quot;Multiple text lines to display&quot;}
   }
} {
<i>   puts &quot;display message:&quot;</i>
<i>   foreach var {mtype font level fg bg no_border log_file text} {</i>
<i>      if {[info exists $var]} {</i>
<i>         puts  &quot;  $var=[set $var]&quot;</i>
<i>      }</i>
<i>   }</i>
<i></i>}</pre><p>A call of procedure that has been declared in this way will first invoke the TEPAM argument manager, before the procedure body is executed. The argument manager parses the provided arguments, validates them, completes them eventually with some default values, and makes them finally available to the procedure body as local variables. In case an argument is missing or has a wrong type, the argument manager generates an error message that explains the reason for the error.</p><p>As the example above shows, the TEPAM command <b>procedure</b> accepts subcommand definitions as procedure name and allows defining much more information than just the argument list inside the procedure header. The procedure body on the other hand is identical between a command declared with <b>proc</b> and a command declared with <b>procedure</b>.</p>
<p>The procedure header allows defining in addition to the arguments some procedure attributes, like a description, information concerning the return value, etc. This information is basically used for the automatic generation of comprehensive help and usage texts.</p>
<p>A list of argument definition statements assigned to the <i>-args</i> argument is defining the procedure arguments. Each argument definition statement starts with the argument name, optionally followed by some argument attributes.</p>
<p>Three types of arguments can be defined: Unnamed arguments, named arguments and flags. The distinction between the named and unnamed arguments is made by the first argument name character which is simply &quot;-&quot; for named arguments. A flag is defined as named argument that has the type <i>none</i>.</p>
<p>Named and unnamed arguments are mandatory, unless they are declared with the <i>-optional</i> flag and unless they have a default value specified with the <i>-default</i> option. Named arguments and the last unnamed argument can have the attribute <i>-multiple</i>, which means that they can be defined multiple times. The expected argument data type is specified with the <i>-type</i> option. TEPAM defines a large set of standard data types which can easily be completed with application specific data types.</p>
<p>The argument declaration order has only an importance for unnamed arguments that are by default parsed after the named arguments (Tcl style). A variable allows changing this behavior in a way that unnamed arguments are parsed first, before the named arguments (Tk style).</p> <h2>PROCEDURE HELP</h2>
<p>The declared procedure can simply be called with the <i>-help</i> option to get the information about the usage of the procedure and its arguments:</p> <pre><b>display message</b> -help
<i>  -&gt;</i>
<i>NAME</i>
<i>      display message - Displays a simple message box</i>
<i>SYNOPSYS</i>
<i>      display message</i>
<i>            [-mtype &lt;mtype&gt;] :</i>
<i>               Message type, default: &quot;Warning&quot;, choices: {Info Warning Error}</i>
<i>            [-font &lt;font&gt;] :</i>
<i>               Message text font, type: font, default: Arial 10 italic</i>
<i>            [-level &lt;level&gt;] :</i>
<i>               Message level, type: integer, range: 1..10</i>
<i>            [-fg &lt;fg&gt;] :</i>
<i>               Message color, type: color, default: black</i>
<i>            [-bg &lt;bg&gt;] :</i>
<i>               Background color, type: color</i>
<i>            [-no_border ] :</i>
<i>               Use a splash window style (no border)</i>
<i>            [-log_file &lt;log_file&gt;] :</i>
<i>               Optional message log file, type: file</i>
<i>            &lt;text&gt; :</i>
<i>               Multiple text lines to display, type: string</i>
<i>DESCRIPTION</i>
<i>      This procedure allows displaying a configurable message box.</i></pre> <h2>PROCEDURE CALL</h2>
<p>The specified procedure can be called in many ways. The following listing shows some valid procedure calls:</p> <pre><b>display message</b> &quot;The document hasn't yet been saved!&quot;
<i>-&gt; display message:</i>
<i>     mtype=Warning</i>
<i>     font=Arial 10 italic</i>
<i>     fg=black</i>
<i>     no_border=0</i>
<i>     text={The document hasn't yet been saved!}</i>
<b>display message</b> -fg red -bg black &quot;Please save first the document&quot;
<i>-&gt; display message:</i>
<i>     mtype=Warning</i>
<i>     font=Arial 10 italic</i>
<i>     fg=red</i>
<i>     bg=black</i>
<i>     no_border=0</i>
<i>     text={Please save first the document}</i>
<b>display message</b> -mtype Error -no_border &quot;Why is here no border?&quot;
<i>-&gt; display message:</i>
<i>     mtype=Error</i>
<i>     font=Arial 10 italic</i>
<i>     fg=black</i>
<i>     no_border=1</i>
<i>     text={Why is here no border?}</i>
<b>display message</b> -font {Courier 12} -level 10 \
   &quot;Is there enough space?&quot; &quot;Reduce otherwise the font size!&quot;
<i>-&gt; display message:</i>
<i>     mtype=Warning</i>
<i>     font=Courier 12</i>
<i>     level=10</i>
<i>     fg=black</i>
<i>     no_border=0</i>
<i>     text={Is there enough space?} {Reduce otherwise the font size!}</i></pre><p>The next lines show how wrong arguments are recognized. The <i>text</i> argument that is mandatory is missing in the first procedure call:</p><pre><b>display message</b> -font {Courier 12}
<i>  -&gt; display message: Required argument is missing: text</i></pre><p>Only known arguments are accepted:</p><pre><b>display message</b> -category warning Hello
<i>  -&gt; display message: Argument '-category' not known</i></pre><p>Argument types are automatically checked and an error message is generated in case the argument value has not the expected type:</p><pre><b>display message</b> -fg MyColor &quot;Hello&quot;
<i>  -&gt; display message: Argument 'fg' requires type 'color'.  Provided value: 'MyColor'</i></pre><p>Selection choices have to be respected ...</p><pre><b>display message</b> -mtype Fatal Hello
<i>  -&gt; display message: Argument (mtype) has to be one of the  following elements: Info, Warning, Error</i></pre><p>... as well as valid value ranges:</p><pre><b>display message</b> -level 12 Hello
<i>  -&gt; display message: Argument (level) has to be between 1 and 10</i></pre> <h2>INTERACTIVE PROCEDURE CALLS</h2>
<p>The most intuitive way to call the procedure is using an form that allows specifying all arguments interactively. This form will automatically be generated if the declared procedure is called with the <i>-interactive</i> flag. To use this feature the Tk library has to be loaded.</p> <pre><b>display message</b> -interactive</pre><p>The generated form contains for each argument a data entry widget that is adapted to the argument type. Check buttons are used to specify flags, radio boxes for tiny choice lists, disjoint list boxes for larger choice lists and files, directories, fonts and colors can be selected with dedicated browsers.</p><p>After acknowledging the specified argument data via an OK button, the entered data are first validated, before the provided arguments are transformed into local variables and the procedure body is executed. In case the entered data are invalid, a message appears and the user can correct them until they are valid.</p>
<p>The procedure calls can optionally be logged in a variable. This is for example useful to get the command call lines of interactively called procedures.</p> <h2>FLEXIBLE ARGUMENT DIALOG BOX</h2>
<p>The form generator that creates in the previous example the argument dialog box for the interactive procedure call is also available for other purposes than for the definition of procedure arguments. If Tk has been loaded TEPAM provides and argument dialog box that allows creating complex parameter definition forms in a very efficient way.</p>
<p>The following example tries to illustrate the simplicity to create complex data entry forms. It creates an input mask that allows specifying a file to copy, a destination folder as well as a checkbox that allows specifying if an eventual existing file can be overwritten. Comfortable browsers can be used to select files and directories. And finally, the form offers also the possibility to accept and decline the selection. Here is the code snippet that is doing all this:</p> <pre><b>tepam::argument_dialogbox</b> \
   <b>-existingfile</b> {-label &quot;Source file&quot; -variable SourceFile} \
   <b>-existingdirectory</b> {-label &quot;Destination folder&quot; -variable DestDir} \
   <b>-checkbutton</b> {-label &quot;Overwrite existing file&quot; -variable Overwrite}</pre><p>The <b>argument_dialogbox</b> returns <b>ok</b> if the entered data are validated. It will return <b>cancel</b> if the data entry has been canceled. After the validation of the entered data, the <b>argument_dialogbox</b> defines all the specified variables with the entered data inside the calling context.</p><p>An <b>argument_dialogbox</b> requires a pair of arguments for each variable that it has to handle. The first argument defines the entry widget type used to select the variable's value and the second one is a lists of attributes related to the variable and the entry widget.</p>
<p>Many entry widget types are available: Beside the simple generic entries, there are different kinds of list and combo boxes available, browsers for existing and new files and directories, check and radio boxes and buttons, as well as color and font pickers. If necessary, additional entry widgets can be defined.</p>
<p>The attribute list contains pairs of attribute names and attribute data. The primary attribute is <i>-variable</i> used to specify the variable in the calling context into which the entered data has to be stored. Another often used attribute is <i>-label</i> that allows adding a label to the data entry widget. Other attributes are available that allow specifying default values, the expected data types, valid data ranges, etc.</p>
<p>The next example of a more complex argument dialog box provides a good overview about the different available entry widget types and parameter attributes. The example contains also some formatting instructions like <i>-frame</i> and <i>-sep</i> which allows organizing the different entry widgets in frames and sections:</p> <pre>set ChoiceList {&quot;Choice 1&quot; &quot;Choice 2&quot; &quot;Choice 3&quot; &quot;Choice 4&quot; &quot;Choice 5&quot; &quot;Choice 6&quot;}
set Result [<b>tepam::argument_dialogbox</b> \
   <b>-title</b> &quot;System configuration&quot; \
   <b>-context</b> test_1 \
   <b>-frame</b> {-label &quot;Entries&quot;} \
      <b>-entry</b> {-label Entry1 -variable Entry1} \
      <b>-entry</b> {-label Entry2 -variable Entry2 -default &quot;my default&quot;} \
   <b>-frame</b> {-label &quot;Listbox &amp; combobox&quot;} \
      <b>-listbox</b> {-label &quot;Listbox, single selection&quot; -variable Listbox1 \
                -choices {1 2 3 4 5 6 7 8} -default 1 -height 3} \
      <b>-listbox</b> {-label &quot;Listbox, multiple selection&quot; -variable Listbox2
                -choicevariable ChoiceList -default {&quot;Choice 2&quot; &quot;Choice 3&quot;}
                -multiple_selection 1 -height 3} \
      <b>-disjointlistbox</b> {-label &quot;Disjoined listbox&quot; -variable DisJntListbox
                        -choicevariable ChoiceList \
                        -default {&quot;Choice 3&quot; &quot;Choice 5&quot;} -height 3} \
      <b>-combobox</b> {-label &quot;Combobox&quot; -variable Combobox \
                 -choices {1 2 3 4 5 6 7 8} -default 3} \
   <b>-frame</b> {-label &quot;Checkbox, radiobox and checkbutton&quot;} \
      <b>-checkbox</b> {-label Checkbox -variable Checkbox
                 -choices {bold italic underline} -choicelabels {Bold Italic Underline} \
                 -default italic} \
      <b>-radiobox</b> {-label Radiobox -variable Radiobox
                 -choices {bold italic underline} -choicelabels {Bold Italic Underline} \
                 -default underline} \
      <b>-checkbutton</b> {-label CheckButton -variable Checkbutton -default 1} \
   <b>-frame</b> {-label &quot;Files &amp; directories&quot;} \
      <b>-existingfile</b> {-label &quot;Input file&quot; -variable InputFile} \
      <b>-file</b> {-label &quot;Output file&quot; -variable OutputFile} \
      <b>-sep</b> {} \
      <b>-existingdirectory</b> {-label &quot;Input directory&quot; -variable InputDirectory} \
      <b>-directory</b> {-label &quot;Output irectory&quot; -variable OutputDirectory} \
   <b>-frame</b> {-label &quot;Colors and fonts&quot;} \
      <b>-color</b> {-label &quot;Background color&quot; -variable Color -default red} \
      <b>-sep</b> {} \
      <b>-font</b> {-label &quot;Font&quot; -variable Font -default {Courier 12 italic}}]</pre><p>The <b>argument_dialogbox</b> defines all the specified variables with the entered data and returns <b>ok</b> if the data have been validated via the Ok button. If the data entry is cancelled by activating the Cancel button, the <b>argument_dialogbox</b> returns <b>cancel</b>.</p><pre>if {$Result==&quot;cancel&quot;} {
   puts &quot;Canceled&quot;
} else { # $Result==&quot;ok&quot;
   puts &quot;Arguments: &quot;
   foreach Var {
      Entry1 Entry2
      Listbox1 Listbox2 DisJntListbox
      Combobox Checkbox Radiobox Checkbutton
      InputFile OutputFile InputDirectory OutputDirectory
      Color Font
   } {
      puts &quot;  $Var: '[set $Var]'&quot;
   }
}
<i>-&gt; Arguments:</i>
<i>   Entry1: 'Hello, this is a trial'</i>
<i>   Entry2: 'my default'</i>
<i>   Listbox1: '1'</i>
<i>   Listbox2: '{Choice 2} {Choice 3}'</i>
<i>   DisJntListbox: '{Choice 3} {Choice 5}'</i>
<i>   Combobox: '3'</i>
<i>   Checkbox: 'italic'</i>
<i>   Radiobox: 'underline'</i>
<i>   Checkbutton: '1'</i>
<i>   InputFile: 'c:\tepam\in.txt'</i>
<i>   OutputFile: 'c:\tepam\out.txt'</i>
<i>   InputDirectory: 'c:\tepam\input'</i>
<i>   OutputDirectory: 'c:\tepam\output'</i>
<i>   Color: 'red'</i>
<i>   Font: 'Courier 12 italic'</i></pre> <h2>SEE ALSO</h2>
<p>tepam::argument_dialogbox(3tcl), tepam::procedure(3tcl)</p> <h2>KEYWORDS</h2>
<p>argument integrity, argument validation, arguments, entry mask, parameter entry form, procedure, subcommand</p> <h2>CATEGORY</h2>
<p>Procedures, arguments, parameters, options</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2013, Andreas Drollinger
</pre>
