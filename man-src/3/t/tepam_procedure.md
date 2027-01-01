---
title: "tepam_procedure(3)"
name: "tepam_procedure"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tepam_procedure/"
description: "tepam::procedure – TEPAM procedure, reference manual"
---

<p>tepam::procedure – TEPAM procedure, reference manual</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require tepam ?0.5?</p><p>tepam::procedure name attributes body</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides an alternative way to declare Tcl procedures and to manage its arguments. There is a lot of benefit to declare a procedure with TEPAM rather than with the Tcl standard command <b>proc</b>: TEPAM allows specifying inside the procedure declaration all information that is required to generate comprehensive documentations and help support. The information is also used by an automatically invoked argument checker that validates the provided procedure arguments before the procedure body is executed. Finally, a procedure can be called interactively which will open a graphical form that allows specifying the procedure arguments.</p>
<p>TEPAM simplifies also the handling of the different types of argument, like the <i>named arguments</i> (often also called <i>options</i>) and the <i>unnamed arguments</i>. TEPAM supports the <i>named first, unnamed later</i> style (typical Tcl command style) as well as also the <i>unnamed first, named later</i> style (typical Tk command style). TEPAM takes care about default values for arguments, optional arguments, multiple applicable arguments, etc. and eliminates the need to check the validity of the argument inside the procedure bodies.</p>
<p>An informal overview of all the TEPAM procedure declaration and calling features as well as a short introduction into TEPAM is provided by <i>tepam(3tcl)</i>.</p> <h2>TERMINOLOGY</h2>
<p>The exact meaning of several terms that are used in this document will be shortly explained to avoid any ambiguities and misunderstandings.</p>
<dl> 
<dt><i>Subcommand</i></dt> 
<dd>The usage of subcommands is heavily used in the Tcl language. Several commands are incorporated into a single main command and are selectable via the first argument. <p>The <b>string</b> command is an example of such a command that implements for example subcommands to check a character string length, to compare strings, to extract substrings, etc:</p> </dd>
</dl> <pre><b>string length</b> <i>string</i>
<b>string compare</b> <i>string</i> <i>string</i>
<b>string range</b> <i>string</i> <i>first</i> <i>last</i>
...</pre> <p>TEPAM provides a framework that allows implementing easily such subcommands in form of Tcl procedures. It allows not only defining a first level of subcommands, but also a higher level of subcommands. The <b>string</b> command class check could be implemented as independent sub-sub-commands of the <b>string</b> command:</p> <pre><b>string is alnum</b> <i>string</i>
<b>string is integer</b> <i>string</i>
<b>string is double</b> <i>string</i>
...</pre> <dl> 
<dt><i>Procedure attribute</i></dt> 
<dd>TEPAM allows attaching to a declared procedure different kind of attributes. Some of these attributes are <i>just</i> used for documentation purposes, but other attributes specify the way how the procedure has to be called. Also the procedure arguments are defined in form of a procedure attribute.</dd> 
<dt><i>Argument</i></dt> 
<dd>TEPAM uses the term <i>argument</i> for the parameters of a procedure. <p>The following example calls the subcommand <b>string compare</b> with several arguments:</p> </dd>
</dl> <pre><b>string compare</b> <i>-nocase -length 3 &quot;emphasized&quot; &quot;emphasised&quot;</i></pre> <dl> 
 
<dd>The following paragraphs discuss these different argument types.</dd>
</dl>
<dl> 
<dt><i>Named argument</i></dt> 
<dd>Some parameters, as <i>-length 3</i> of the subcommand <b>string compare</b> have to be provided as pairs of argument names and argument values. This parameter type is often also called <i>option</i>. <p>TEPAM uses the term <i>named argument</i> for such options as well as for the flags (see next item).</p> </dd> 
<dt><i>Flag, switch</i></dt> 
<dd>Another parameter type is the <i>flag</i> or the <i>switch</i>. Flags are provided simply by naming the flag leading with the '-' character. The <i>-nocase</i> of the previous <b>string compare</b> example is such a flag. <p><i>Flags</i> are considered by TEPAM like a special form of <i>named arguments</i>.</p> </dd> 
<dt><i>Unnamed argument</i></dt> 
<dd>For the other parameters, e.g. the ones for which the argument name has not to be mentioned, TEPAM uses the term <i>unnamed argument</i>. The previous <b>string compare</b> example uses for the two provided character strings two <i>unnamed arguments</i>.</dd> 
<dt><i>Argument attribute</i></dt> 
<dd>TEPAM allows describing the purpose of each procedure argument with <i>argument attributes</i>. While some of them are just documenting the attributes, most attributes are used by an argument manager to control and validate the arguments that are provided during a procedure call. Argument attributes are used to specify default values, parameter classes (integer, xdigit, font, ...), choice validation lists, value ranges, etc.</dd> 
<dt><i>Named arguments first, unnamed arguments later</i></dt> 
<dd>The <b>string compare</b> command of the previous example requires that the <i>named arguments</i> (options, flags) are provided first. The two mandatory (unnamed) arguments have to be provided as last argument.</dd>
</dl> <pre><b>string compare</b> <i>-nocase -length 3 Water $Text</i></pre> <dl> 
 
<dd>This is the usual Tcl style (exceptions exist) which is referred in the TEPAM documentation as <i>named arguments first, unnamed arguments later style</i>.</dd>
</dl>
<dl> 
<dt><i>Unnamed arguments first, named arguments later</i></dt> 
<dd>In contrast to most Tcl commands, Tk uses generally (exceptions exist also here) a different calling style where the <i>unnamed arguments</i> have to be provided first, before the <i>named arguments</i> have to be provided:</dd>
</dl> <pre><b>pack</b> <i>.ent1 .ent2 -fill x -expand yes -side left</i></pre> <dl> 
 
<dd>This style is referred in the TEPAM documentation as <i>unnamed arguments first, named arguments later style</i>.</dd>
</dl> <h2>PROCEDURE DECLARATION</h2>
<p>TEPAM allows declaring new Tcl procedures with the command <b>tepam::procedure</b> that has similar to the standard Tcl command <b>proc</b> also 3 arguments:</p>
<dl> 
<dt><b>tepam::procedure</b> <i>name</i> <i>attributes</i> <i>body</i></dt> 

</dl>
<p>The TEPAM procedure declaration syntax is demonstrated by the following example:</p> <pre><b>tepam::procedure</b> {display message} {
   -short_description
      &quot;Displays a simple message box&quot;
   -description
      &quot;This procedure allows displaying a configurable\
       message box. The default message type that is\
       created is a warning, but also errors and info can\
       be generated.
       The procedure accepts multiple text lines.&quot;
   -example
      {display message -mtype Warning &quot;Save first your job&quot;}
   -args {
      {-mtype -choices {Info Warning Error} \
              -default Warning -description &quot;Message type&quot;}
      {text   -type string -multiple \
              -description &quot;Multiple text lines to display&quot;}
   }
} {
   puts &quot;Message type: $mtype&quot;
   puts &quot;Message: $text&quot;
}</pre><p>The 3 arguments of <b>procedure</b> are:</p><dl> 
<dt><i>name</i></dt> 
<dd>The procedure name can be used in very flexible ways. Procedure names can have namespace qualifiers. By providing a two element name list as procedure name, a subcommand of a procedure will be declared. It is even possible to declare sub-sub-commands of a procedure by providing name lists with three elements. <p>Here are some valid procedure declarations using different procedure names (the attribute and body arguments are empty for simplicity):</p> </dd>
</dl> <pre><i># Simple procedure name:</i>
tepam::procedure <b>display_message</b> {} {}
<i></i>
<i># Procedure declared in the main namespace:</i>
tepam::procedure <b>::display_message</b> {} {}
<i></i>
<i># Procedure in the namespace</i> <b>::ns</b><i>:</i>
tepam::procedure <b>::ns::display_message</b> {} {}
<i></i>
<i># Declaration of the subcommand</i> <b>message</b> <i>of the procedure</i> <b>display</b><i>:</i>
tepam::procedure <b>{display message}</b> {} {}</pre> <dl> 
<dt><i>attributes</i></dt> 
<dd>All procedure attributes are provided in form of an option list that contains pairs of option names and option values. The example above has as procedure attribute a short and a normal description, but also the procedure arguments are defined in form of a procedure attribute. <p>Most procedure attributes are providing information for documentation purposes. But some of them affect also the way how the procedure can be called. The section <b>Procedure Attributes</b> discusses in detail the available procedure attributes.</p> <p>The procedure arguments are defined in form of a special procedure attribute. Most of the information provided in the argument definition is not just used for documentation purposes. This information is in fact used by the TEPAM argument manager to handle and validate the various forms of arguments that are provided during the procedure calls. The section <b>Argument Declaration</b> discusses in detail all the argument definition attributes.</p> </dd> 
<dt><i>body</i></dt> 
<dd>This is the normal procedure body. The declared arguments will be available to the procedure body in form of variables. <p>The procedure body will only be executed if the provided set of arguments could be validated by the TEPAM argument manager.</p> </dd>
</dl> <pre>tepam::procedure {display_message} {
   -args {
      {-<b>mtype</b> -default Warning -choices {Warning Error}}
      {<b>text</b> -type string}
   }
} {
   puts &quot;Message type: <b>$mtype</b>&quot;
   puts &quot;Message: <b>$text</b>&quot;
}</pre> <p>The commands <b>procedure</b> as well as <b>argument_dialogbox</b> are exported from the namespace <b>tepam</b>. To use these commands without the <b>tepam::</b> namespace prefix, it is sufficient to import them into the main namespace:</p> <pre><b>namespace import tepam::*</b>
<b>procedure</b> {display_message} {
   -args {
      ...</pre> <h3>PROCEDURE ATTRIBUTES</h3>
<p>The first group of attributes affect the behavior of the declared procedure:</p>
<dl> 
<dt>-named_arguments_first <b>0</b>|<b>1</b></dt> 
<dd>This attribute defines the calling style of a procedure. TEPAM uses by default the <i>named arguments first, unnamed arguments later</i> style (Tcl). This default behavior can globally be changed by setting the variable <b>tepam::named_arguments_first</b> to <b>0</b>. This global calling style can be changed individually for a procedure with the <i>-named_arguments_first</i> attribute.</dd> 
<dt>-auto_argument_name_completion <b>0</b>|<b>1</b></dt> 
<dd>The declared procedures will by default automatically try to match eventually abbreviated argument names to the defined arguments names. This default behavior can globally be changed by setting the variable <b>tepam::auto_argument_name_completion</b> to <b>0</b>. This global setting of the automatic argument name completion can be changed individually for a procedure with the <i>-auto_argument_name_completion</i> procedure attribute.</dd> 
<dt>-interactive_display_format <b>extended</b>|<b>short</b></dt> 
<dd>A procedure declared with the TEPAM <b>procedure</b> command can always be called with the <b>-interactive</b> option. By doing so, a graphical form will be generated that allows specifying all procedure argument values. There are two display modes for these interactive forms. While the <i>extended</i> mode is more adapted for small procedure argument sets, the <b>short</b> form is more adequate for huge procedure argument sets. <p>The choice to use short or extended forms can be globally configured via the variable <b>tepam::interactive_display_format</b>. This global setting can then be changed individually for a procedure with the <i>-interactive_display_format</i> procedure attribute.</p> </dd> 
<dt>-args <i>list</i></dt> 
<dd>The procedure arguments are declared via the <i>-args</i> attribute. An argument is defined via a list having as first element the argument name, followed by eventual argument attributes. All these argument definition lists are packaged themselves into a global list that is assigned to the <i>-args</i> attribute. <p>The argument definition syntax will be described more in detail in the following sub section.</p> </dd>
</dl>
<p>The next attributes allow specifying custom argument checks as well as custom error messages in case these checks are failing:</p>
<dl> 
<dt>-validatecommand <i>script</i></dt> 
<dd>Custom argument validations can be performed via specific validation commands that are defined with the <i>-validatecommand</i> attribute. <p>Validation command declaration example:</p> </dd>
</dl> <pre>tepam::procedure {display_message} {
   -args {
      {text -type string -description &quot;Message text&quot;} }
   <b>-validatecommand {IllegalWordDetector $text}</b>
} {
}</pre> <dl> 
 
<dd>The validation command is executed in the context of the declared procedure body. The different argument values are accessed via the argument names. Note there is also an argument attribute <i>-validatecommand</i> that allows declaring custom checks for specific arguments. <p>The attribute <i>-validatecommand</i> can be repeated to declare multiple custom checks.</p> </dd>
</dl>
<dl> 
<dt>-validatecommand_error_text <i>string</i></dt> 
<dd>This attribute allows overriding the default error message for a custom argument validation (defined by <i>-validatecommand</i>). Also this attribute can be repeated in case multiple argument checks are declared.</dd>
</dl>
<p>The following attribute allows controlling the logging settings for an individual procedure:</p>
<dl> 
<dt>-command_log <b>0</b>|<b>1</b>|<b>&quot;interactive&quot;</b></dt> 
<dd>This argument configures the logging of the procedure calls into the list variable <b>tepam::ProcedureCallLogList</b>. The default configuration defined by the variable <b>tepam::command_log</b> will be used if this argument is not defined in a procedure declaration. <p>Setting this argument to <b>0</b> will disable any procedure call loggings, setting it to <b>1</b> will log any procedure calls and setting it to <b>interactive</b> will log just the procedures that are called interactively (procedures called with the <b>-interactive</b> flag).</p> </dd>
</dl>
<p>The next group of procedure attributes is just used for the purpose of documentation and help text generation:</p>
<dl> 
<dt>-category <i>string</i></dt> 
<dd>A category can be assigned to a procedure for documentation purposes. Any string is accepted as category.</dd> 
<dt>-short_description <i>string</i></dt> 
<dd>The short description of a procedure is used in the documentation summary of a generated procedure list as well as in the NAME section of a generated procedure manual page.</dd> 
<dt>-description <i>string</i></dt> 
<dd>The (full) description assigned to a procedure is used to create user manual and help pages.</dd> 
<dt>-return <i>string</i></dt> 
<dd>The <i>-return</i> attribute allows defining the expected return value of a procedure (used for documentation purposes).</dd> 
<dt>-example <i>string</i></dt> 
<dd>A help text or manual page of a procedure can be enriched with eventual examples, using the <i>-example</i> attribute.</dd>
</dl> <h3>ARGUMENT DECLARATION</h3>
<p>The following example shows the structure that is used for the argument definitions in the context of a procedure declaration:</p> <pre>tepam::procedure {display_message} {
   -args <b>{</b>
<b>      {-mtype -default Warning -choices {Info Warning Error} -description &quot;Message type&quot;}</b>
<b>      {-font -type font -default {Arial 10 italic} -description &quot;Message text font&quot;}</b>
<b>      {-level -type integer -optional -range {1 10} -description &quot;Message level&quot;}</b>
<b>      {-fg -type color -optional -description &quot;Message color&quot;}</b>
<b>      {-log_file -type file -optional -description &quot;Optional message log file&quot;}</b>
<b>      {text -type string -multiple -description &quot;Multiple text lines to display&quot;}</b>
<b>   }</b>
} {
}</pre><p>Each of the procedure arguments is declared with a list that has as first element the argument name, followed by eventual attributes. The argument definition syntax can be formalized in the following way:</p><pre>tepam::procedure &lt;name&gt; {
   -args <b>{</b>
<b>      {&lt;argument_name_1&gt; &lt;arg_attr_name_1a&gt; &lt;arg_attr_value_1a&gt;  &lt;arg_attr_name_1b&gt; &lt;arg_attr_value_1b&gt; ...}</b>
<b>      {&lt;argument_name_2&gt; &lt;arg_attr_name_2a&gt; &lt;arg_attr_value_2a&gt;  &lt;arg_attr_name_2b&gt; &lt;arg_attr_value_2b&gt; ...}</b>
<b>      ...</b>
<b>   }</b>
} &lt;body&gt;</pre><p>The argument names and attributes have to be used in the following way:</p><dl> 
<dt>Argument name (<i>&lt;argument_name_&lt;n&gt;&gt;</i>)</dt> 
<dd>The provided argument name specifies whether the argument is an <i>unnamed argument</i> or a <i>named argument</i>. In addition to this, an argument name can also be blank to indicate an argument comment, or it can start with # to indicate a section comment.</dd>
</dl> <dl> 
<dt><i>&quot;&lt;Name&gt;&quot;</i></dt> 
<dd>This is the simplest form of an argument name: An argument whose name is not starting with '-' is an <i>unnamed argument</i>. The parameter provided during a procedure call will be assigned to a variable with the name <i>&lt;Name&gt;</i>.</dd>
</dl> <pre>tepam::procedure {print_string} {
   -args {
      {<b>text</b> -type string -description &quot;This is an unnamed argument&quot;}
   }
} {
   puts <b>$text</b>
}
print_string <b>&quot;Hello&quot;</b>
<i> -&gt; Hello</i></pre> <dl> 
<dt><i>&quot;-&lt;Name&gt;&quot;</i></dt> 
<dd>An argument whose name starts with '-' is a <i>named argument</i> (also called <i>option</i>). The parameter provided during a procedure call will be assigned to a variable with the name <i>&lt;Name&gt;</i> (not <i>-&lt;Name&gt;</i>).</dd>
</dl> <pre>tepam::procedure {print_string} {
   -args {
      {<b>-text</b> -type string -description &quot;This is a named argument&quot;}
   }
} {
   puts <b>$text</b>
}
print_string <b>-text &quot;Hello&quot;</b>
<i> -&gt; Hello</i></pre> <dl> 
<dt><i>&quot;--&quot;</i></dt> 
<dd>This flag allows clearly specifying the end of the named arguments and the beginning of the unnamed arguments, in case the <i>named arguments first, unnamed arguments later style (Tcl)</i> has been selected. <p>If the <i>unnamed arguments first, named arguments later style (Tk)</i> style is selected, this flag is ignored if the unnamed arguments have already been parsed. Otherwise it will be assigned to the corresponding unnamed argument.</p> </dd> 
<dt><i>&quot;-&quot;</i> or <i>&quot;&quot;</i></dt> 
<dd>A blank argument name (either '-' or <i>''</i>) starts a comment for the following arguments.</dd>
</dl> <pre>tepam::procedure {print_time} {
   -interactive_display_format short
   -args {
      {hours -type integer -description &quot;Hour&quot;}
      {minutes -type integer -description &quot;Minute&quot;}
      <b>{- The following arguments are optional:}</b>
      {seconds -type integer -default 0 -description &quot;Seconds&quot;}
      {milliseconds -type integer -default 0 -description &quot;Milliseconds&quot;}
   }
} {
   puts &quot;${hour}h${minutes}:[expr $seconds+0.001*$milliseconds]&quot;
}</pre> <dl> 
 
<dd>Argument comments are basically used in the graphical argument definition forms that are created if a procedure is called interactively.</dd>
</dl>
<dl> 
<dt><i>&quot;#*&quot;</i></dt> 
<dd>An argument definition list that starts with '#' is considered as a section comment. The argument definition list will be trimmed from the '#' characters and the remaining string will be used as section comment. <p>Section comments can be used to structure visually the argument definition code. Section comments are also used to structure the generated help texts and the interactive argument definition forms.</p> </dd>
</dl> <pre>tepam::procedure {complex_multiply} {
   -description &quot;This function perform a complex multiplication&quot;
   -args {
      <b>{#### First complex number ####}</b>
      {-r0 -type double -description &quot;First number real part&quot;}
      {-i0 -type double -description &quot;First number imaginary part&quot;}
      <b>{#### Second complex number ####}</b>
      {-r1 -type double -description &quot;Second number real part&quot;}
      {-i1 -type double -description &quot;Second number imaginary part&quot;}
   }
} {
   return [expr $r0*$r1 - $i0*$i1]
}</pre> <dl> 
<dt>Argument attributes (<i>&lt;arg_attr_name_&lt;mn&gt;&gt; &lt;arg_attr_value_&lt;mn&gt;&gt;</i>)</dt> 
<dd>The following argument attributes are supported:</dd>
</dl> <dl> 
<dt>-description <i>string</i></dt> 
<dd>The description argument attribute is used for documentation purpose. Interactive argument definition forms use this attribute to provide explanations for an argument.</dd> 
<dt>-type <i>type</i></dt> 
<dd>The type argument attribute allows assigning the argument either to a predefined data type, or to an application specific data type. The argument values that are provided during a procedure call are automatically checked with respect to the defined argument type. <p>The section <b>ARGUMENT TYPES</b> provides a list of predefined data types and explains how application specific types can be specified.</p> <p>The argument type <i>none</i> has a special meaning. An argument that has the type <i>none</i> is handled as a <i>flag</i>. A flag is always optional and its related variable contains the logical value <b>1</b> if the flag has been defined during the procedure call, or otherwise <b>0</b>.</p> </dd> 
<dt>-default <i>value</i></dt> 
<dd>Eventual default values can be defined with the -default argument attribute. Arguments with default values are automatically optional arguments.</dd> 
<dt>-optional|-mandatory</dt> 
<dd>Arguments are by default mandatory, unless a default value is defined. The flag <i>-optional</i> transforms an argument into an optional argument. <p>In case an optional argument is not defined during a procedure call, the corresponding variable will not be defined. The flag <i>-mandatory</i> is the opposite to <i>-optional</i>. This flag exists only for completion reason, since an argument is anyway mandatory by default.</p> </dd> 
<dt>-multiple</dt> 
<dd>Arguments that have the <i>-multiple</i> attribute can be defined multiple times during a procedure call. The values that are provided during a procedure call for such an argument are stored in a list variable. This is even the case if such an argument is only defined once during a procedure call. <p>The <i>-multiple</i> attribute can be attributed to unnamed arguments and to named arguments. The pair of argument name/argument value has to be repeated for each provided value in case of a named argument. In case the argument with the <i>-multiple</i> attribute is an unnamed argument, this one has to be the absolute last one of all unnamed arguments.</p> </dd> 
<dt>-choices <i>list</i></dt> 
<dd>A possible set of valid argument values can be attributed to an argument via the <i>-choices</i> attribute. The argument value provided during a procedure call will be checked against the provided choice values.</dd> 
<dt>-choicelabels <i>list</i></dt> 
<dd>An eventual short description can be attributed to each choice option with the <i>-choicelabels</i> attribute. These descriptions will be used in the generated help texts and as radio and check box labels for the interactive calls. <p>The <i>-choicelabels</i> attribute is optional, but if it is defined, its list needs to have the identical size as the <i>-choices</i> argument list.</p> </dd> 
<dt>-range <i>{double double}</i></dt> 
<dd>Another argument constraint can be defined with the <i>-range</i> attribute. The valid range is defined with a list containing the minimum valid value and a maximum valid value. The <i>-range</i> attribute has to be used only for numerical arguments, like integers and doubles.</dd> 
<dt>-validatecommand <i>script</i></dt> 
<dd>Custom argument value validations can be performed via specific validation commands that are defined with the <i>-validatecommand</i> attribute. The provided validation command can be a complete script in which the pattern <i>%P</i> is replaced by the argument value that has to be validated. <p>Validation command declaration example:</p> </dd>
</dl> <pre>tepam::procedure {display_message} {
   -args {
      {text -type string -description &quot;Message text&quot; \
            <b>-validatecommand {IllegalWordDetector %P}</b>}
} {
}</pre> <dl> 
 
<dd>While the purpose of this custom argument validation attribute is the validation of a specific argument, there is also a global attribute <i>-validatecommand</i> that allows performing validation that involves multiple arguments.</dd>
</dl>
<dl> 
<dt>-validatecommand_error_text <i>string</i></dt> 
<dd>This attribute allows overriding the default error message for a custom argument validation (defined by <i>-validatecommand</i>).</dd> 
<dt>-widget <i>string</i></dt> 
<dd>The widgets that allow defining the different arguments in case of an interactive procedure call are normally selected automatically in function of the argument type. The <i>-widget</i> attribute allows specifying explicitly a certain widget type for an argument.  </dd> 
<dt>-auxargs <i>list</i></dt> 
<dd>In case a procedure is called interactively, additional argument attributes can be provided to the interactive argument definition form via the <i>-auxargs</i> attribute that is itself a list of attribute name/attribute value pairs:</dd>
</dl> <pre>-auxargs {-&lt;arg_attr_name_1a&gt; &lt;arg_attr_value_1a&gt; \
          -&lt;arg_attr_name_1b&gt; &lt;arg_attr_value_1b&gt;
          ...
}</pre> <dl> 
 
<dd>For example, if a procedure takes as argument a file name it may be beneficial to specify the required file type for the interactive argument definition form. This information can be provided via the <i>-auxargs</i> attribute to the argument definition form:</dd>
</dl> <pre>tepam::procedure LoadPicture {
   -args {
      {FileName -type existingfile -description &quot;Picture file&quot; \
                 <b>-auxargs {-filetypes {{&quot;GIF&quot; {*.gif}} {&quot;JPG&quot; {*.jpg}} }}</b>}
   }
} {
}</pre> <dl> 
<dt>-auxargs_commands <i>script</i></dt> 
<dd>If the auxiliary argument attributes are not static but have to be dynamically adaptable, the <i>-auxargs_commands</i> allows defining them via commands that are executed during a procedure call. A list of pairs of auxiliary attribute names and commands has to be provided to the <i>-auxargs_commands</i> attribute. The provided commands are executed in the context of the calling procedure.</dd>
</dl> <pre>-auxargs_commands {-&lt;arg_attr_name_1a&gt; &lt;arg_attr_command_1a&gt; \
                   -&lt;arg_attr_name_1b&gt; &lt;arg_attr_command_1b&gt;
                   ...
}</pre> <h2>VARIABLES</h2>
<p>Several variables defined inside the <b>::tepam</b> namespace impact the mode of operation of the procedures that have been declared with the TEPAM <b>procedure</b> command.</p>
<dl> 
<dt><b>named_arguments_first</b></dt> 
<dd>This variable defines the general calling style of the procedures. It is by default set to <b>1</b> which selects the <i>named arguments first, unnamed arguments later</i> style (Tcl style). <p>By setting this variable to <b>0</b>, the <i>named arguments first, unnamed arguments later</i> style is globally selected (Tk style):</p> </dd>
</dl> <pre>set tepam::named_arguments_first 0</pre> <p>While this variable defines the general calling style, the procedure attribute <i>-named_arguments_first</i> can adapt this style individually for each declared procedure.</p>
<dl> 
<dt><b>auto_argument_name_completion</b></dt> 
<dd>This variable controls the general automatic argument name matching mode. By default it is set to <b>1</b>, meaning that the called procedures are trying to match eventually abbreviated argument names with the declared argument names. <p>By setting this variable to <b>0</b> the automatic argument name matching mode is disabled:</p> </dd>
</dl> <pre>set tepam::auto_argument_name_completion 0</pre> <p>While this variable defines the general matching mode, the procedure attribute <i>-auto_argument_name_completion</i> can adapt this mode individually for each declared procedure.</p>
<dl> 
<dt><b>interactive_display_format</b></dt> 
<dd>A procedure declared via the TEPAM <b>procedure</b> command can always be called with the <b>-interactive</b> switch. By doing so, a graphical form will be generated that allows entering interactively all procedure arguments. <p>There are two display modes for these interactive forms. The <i>extended</i> mode which is the default mode is more adapted for small procedure argument sets. The <b>short</b> form is more adequate for huge procedure argument sets:</p> </dd>
</dl> <pre>set tepam::interactive_display_format &quot;short&quot;</pre> <p>The choice to use short or extended forms can be globally configured via the variable <b>interactive_display_format</b>. This global setting can be changed individually for a procedure with the procedure attribute <i>-interactive_display_format</i>.</p>
<dl> 
<dt><b>help_line_length</b></dt> 
<dd>The maximum line length used by the procedure help text generator can be specified with this variable. The default length which is set to 80 (characters) can easily be adapted to the need of an application:</dd>
</dl> <pre>set tepam::help_line_length 120</pre> <dl> 
 
<dd>Since this variable is applied directly during the help text generation, its value can continuously be adapted to the current need.</dd>
</dl>
<dl> 
<dt><b>command_log</b></dt> 
<dd>Procedure calls can be logged inside the list variable <b>tepam::ProcedureCallLogList</b>. The variable <b>tepam::command_log</b> controls the default logging settings for any procedures. The following configurations are supported:</dd>
</dl> <ul> <li><i>0</i>: Disables any procedure call loggings</li> <li><i>1</i>: Enables any procedure call loggings  </li> <li><i>&quot;interactive&quot;</i>: Will log any procedures called interactively (e.g. procedures called with the -interactive flag). This is the default configuration.</li>
</ul> <dl> 
 
<dd>This default logging configuration can be changed individually for each procedure with the <i>-command_log</i> attribute.</dd>
</dl> <h2>ARGUMENT TYPES</h2>
<p>TEPAM provides a comprehensive set of procedure argument types. They can easily be completed with application specific types if necessary.</p> <h3>PREDEFINED ARGUMENT TYPES</h3>
<p>To remember, a type can be assigned to each specified procedure argument:</p> <pre>tepam::procedure {warning} {
   -args {
      {-font <b>-type font</b> -default {Arial 10 italic}}
      {-severity_level <b>-type integer</b> -optional -range {1 10}}
      {-fg <b>-type color</b> -optional -description &quot;Message color&quot;}
      {text <b>-type string</b> -multiple -description &quot;Multiple text lines to display&quot;}
   }
} {
   ...
}</pre><p>There are some <i>special purpose types</i> that are building the first category of predefined argument types:</p><dl> 
<dt>•</dt> 
<dd><b>none</b> <p>A <i>flag</i>, also called <i>switch</i>, is defined as a named argument that has the type <b>none</b>. Flags are always optional and the default value of the assigned variable is set to <b>0</b>. In contrast to the (normal) named arguments, no argument value has to be provided to a flag.</p> </dd>
</dl> <pre>tepam::procedure flag_test {
   -args {
      <b>{-flag -type none -description &quot;This is a flag&quot;}</b>
   }
} {
   puts <b>$flag</b>
}
flag_test
<i>-&gt; 0</i>
flag_test -flag
<i>-&gt; 1</i></pre> <p>Since no argument value has to be provided to a flag, also no data check is performed for this argument type.</p>
<ul> <li><b>string</b> <p><b>String</b> is a generic argument data type. Any data string can be provided to a string type argument and no data type checks are therefore performed. The string type allows defining single line strings during the interactive procedure calls.</p> </li> <li><b>text</b> <p><b>Text</b> is identical to <b>string</b> with the only difference that it allows entering multi line strings during interactive procedure calls.</p> </li> <li><b>{}</b> <p>A <b>blank</b> argument type signifies an undefined argument type. This is the default argument type that will be used if no type has been explicitly specified. An argument that has a <b>blank</b> type behaves identically than an argument that has a <b>string</b> type, e.g. no argument data checks are performed. The only difference is that the data type <b>string</b> is mentioned in the generated help documentation, while this is not the case for the <b>blank</b> type.</p> </li>
</ul>
<p>Several <i>numerical types</i> are defined by TEPAM. The type validation procedures are using the <b>string is &lt;type&gt; -strict</b> commands to check the validity of the provided arguments, which assures that no empty strings are accepted as argument value. The type validation expression for the numerical types and the argument types to which this expression is applied are:</p> <pre>string is <b>&lt;type_to_check&gt;</b> -strict <i>&lt;argument_value&gt;</i></pre> <ul> <li><i>boolean</i>  </li> <li><i>integer</i>  </li> <li><i>double</i>  </li>
</ul>
<p>Empty strings are accepted as argument value for all the alpha numeric argument types. The argument types that are falling into this category and validation expression used for them are:</p> <pre>string is <i>&lt;type_to_check&gt;</i> <i>&lt;argument_value&gt;</i></pre> <ul> <li><i>alnum</i>  </li> <li><i>alpha</i>  </li> <li><i>ascii</i>  </li> <li><i>control</i>  </li> <li><i>digit</i>  </li> <li><i>graph</i>  </li> <li><i>lower</i>  </li> <li><i>print</i>  </li> <li><i>punct</i>  </li> <li><i>space</i>  </li> <li><i>upper</i>  </li> <li><i>wordchar</i>  </li> <li><i>xdigit</i>  </li>
</ul>
<p>In addition to the data types checked with the <b>string is &lt;type&gt;</b> commands, TEPAM specifies some other useful data types:</p>
<dl> 
<dt>•</dt> 
<dd><i>char</i> <p>Each string that has a length of 1 character meets the <i>character</i> type. The type check is made with the following expression:</p> </dd>
</dl> <pre>expr [string length <i>&lt;argument_value&gt;</i>]==1</pre> <dl> 
<dt>•</dt> 
<dd><i>color</i> <p>Any character strings that are accepted by Tk as a color are considered as valid color argument. Please note that the Tk package has to be loaded to use the type <i>color</i>. TEPAM is using the following command to validate the color type:</p> </dd>
</dl> <pre>expr ![catch {winfo rgb . <i>&lt;argument_value&gt;</i>}]</pre> <dl> 
<dt>•</dt> 
<dd><i>font</i> <p>Any character strings that are accepted by Tk as a font are considered as valid font argument. Please note that the Tk package has to be loaded to use the <i>font</i> type. TEPAM is using the following command to validate the color type:</p> </dd>
</dl> <pre>expr ![catch {font measure &lt;argument_value&gt; &quot;&quot;}]</pre> <dl> 
<dt>•</dt> 
<dd><i>file</i> <p>Any strings that are not containing one of the following characters are considered as valid file names: * ? &quot; &lt; &gt;. It is not necessary that the file and its containing directory exist. Zero-length strings are not considered as valid file names.</p> <p>The following expression is used to validate the file names:</p> </dd>
</dl> <pre>expr [string length &lt;argument_value&gt;]&gt;0 &amp;&amp; ![regexp {[\&quot;*?&lt;&gt;:]} &lt;argument_value&gt;]</pre> <dl> 
<dt>•</dt> 
<dd><i>existingfile</i> <p>The argument is valid if it matches with an existing file. The following check is performed to validate the arguments of this type:</p> </dd>
</dl> <pre>file exists &lt;argument_value&gt;</pre> <ul> <li><i>directory</i> <p>The directory argument is validated exactly in the same way as the file arguments.</p> </li> <li><i>existingdirectory</i> <p>The argument is valid if it matches with an existing directory. The following check is performed to validate the arguments of this type:</p> </li>
</ul> <pre>file isdirectory &lt;argument_value&gt;</pre> <h3>DEFINING APPLICATION SPECIFIC ARGUMENT TYPES</h3>
<p>To add support for a new application specific argument type it is just necessary to add into the namespace <b>tepam</b> a validation function <b>Validation(&lt;type&gt;)</b>. This function requires one argument. It has to returns <b>1</b> if the provided argument matches with the relevant data type. The function has to return otherwise <b>0</b>.</p>
<p>The validation command section of the &quot;<i>tepam.tcl</i>&quot; package provides sufficient examples of validation functions, since it implements the ones for the standard TEPAM types.</p>
<p>The following additional code snippet shows the validation function for a custom argument type that requires values that have a character string length of exactly 2:</p> <pre>proc tepam::Validate(two_char) {v} {expr {[string length $v]==2}}</pre> <h2>PROCEDURE CALLS</h2> <h3>HELP</h3>
<p>Each procedure can be called with the <i>-help</i> flag. The procedure will then print a generated help text to <i>stdout</i> and will then return without performing any additional actions.</p>
<p>Taking the first procedure declared in <b>PROCEDURE CALLS</b>, the help request and the printed help text would be:</p> <pre><b>display message -help</b>
<i>-&gt;</i>
<i>NAME</i>
<i>      display message - Displays a simple message box</i>
<i>SYNOPSIS</i>
<i>      display message</i>
<i>            [-mtype &lt;mtype&gt;]</i>
<i>               Message type, default: &quot;Warning&quot;, choices: {Info, Warning, Error}</i>
<i>            &lt;text&gt;</i>
<i>               Multiple text lines to display, type: string</i>
<i>DESCRIPTION</i>
<i>      This procedure allows displaying a configurable message box. The default</i>
<i>      message type that is created is a warning, but also errors and info can</i>
<i>      be generated.</i>
<i>      The procedure accepts multiple text lines.</i>
<i>EXAMPLE</i>
<i>      display message -mtype Warning &quot;Save first your job&quot;</i></pre><p>The argument manager is checking if the last provided argument is <i>-help</i> and generates the requested help message if this is the case. So, also the following example will print the help message:</p><pre><b>display message -mtype Info &quot;It is 7:00&quot; -help</b></pre><p>On the other hand, the following call will result in an error:</p><pre><b>display message -help -mtype Info &quot;It is 7:00&quot;</b>
<i>-&gt;</i>
<i>display message: Argument '-help' not known</i></pre> <h3>INTERACTIVE PROCEDURE CALL</h3>
<p>If Tk has been loaded a procedure can be called with the <i>-interactive</i> flag to open a graphical form that allows specifying interactively all procedure arguments. The following example assures that the Tk library is loaded and shows the command line to call interactively the procedure declared in <b>PROCEDURE CALLS</b>:</p> <pre>package require Tk
<b>display message -interactive</b></pre><p>Also the <i>-interactive</i> flag has to be placed at the last argument position as this is also required for the <i>-help</i> flag. Arguments defined before the <i>-interactive</i> flag will be ignored. The following example is therefore also a valid interactive procedure call:</p><pre><b>display message</b> -mtype Info &quot;It is 7:00&quot; <b>-interactive</b></pre> <h3>UNNAMED ARGUMENTS</h3>
<p>Unnamed arguments are typically provided to the called procedure as simple parameters. This procedure calling form requires that the provided arguments are strictly following the order of the specified arguments. Several parameters can be assigned to the last argument if this one has the <i>-multiple</i> attribute. So, the following declared procedure ...</p> <pre>tepam::procedure {display_message} {
   -args {
      {mtype -choices {Info Warning Error}}
      {text -type string -multiple}
   }
} {
   puts &quot;$mtype: [join $text]&quot;
}</pre><p>... can for example be called in the following ways:</p><pre><b>display_message Info &quot;It is PM 7:00.&quot;</b>
<i>-&gt; Info: It is PM 7:00.</i>
<b>display_message Info &quot;It is PM 7:00.&quot; &quot;You should go home.&quot;</b>
<i>-&gt; Info: It is PM 7:00. You should go home.</i></pre><p>The nice thing is that unnamed arguments can also be called as named arguments, which can be handy, for example if the exact specified argument order is not known to a user:</p><pre><b>display_message -mtype Info -text &quot;It is PM 7:00.&quot;</b>
<i>-&gt; Info: It is PM 7:00.</i>
<b>display_message -text &quot;It is PM 7:00.&quot; -mtype Info</b>
<i>-&gt; Info: It is PM 7:00.</i>
<b>display_message -mtype Info -text &quot;It is PM 7:00.&quot; -text &quot;You should go home.&quot;</b>
<i>-&gt; Info: It is PM 7:00. You should go home.</i>
<b>display_message -text &quot;It is PM 7:00.&quot; -text &quot;You should go home.&quot; -mtype Info</b>
<i>-&gt; Info: It is PM 7:00. You should go home.</i></pre> <h3>NAMED ARGUMENTS</h3>
<p>Named arguments have to be provided to a procedure in form of a parameter pairs composed by the argument names and the argument values. The order how they are provided during a procedure call is irrelevant and has not to match with the argument specification order.</p>
<p>The following declared procedure ...</p> <pre>tepam::procedure {display_message} {
   -args {
      {-mtype -choices {Info Warning Error}}
      {-text -type string -multiple}
   }
} {
   puts &quot;$mtype: [join $text]&quot;
}</pre><p>... can be called in the following ways:</p><pre><b>display_message -mtype Info -text &quot;It is PM 7:00.&quot;</b>
<i>-&gt; Info: It is PM 7:00.</i>
<b>display_message -text &quot;It is PM 7:00.&quot; -mtype Info</b>
<i>-&gt; Info: It is PM 7:00.</i>
<b>display_message -mtype Info -text &quot;It is PM 7:00.&quot; -text &quot;You should go home.&quot;</b>
<i>-&gt; Info: It is PM 7:00. You should go home.</i>
<b>display_message -text &quot;It is PM 7:00.&quot; -text &quot;You should go home.&quot; -mtype Info</b>
<i>-&gt; Info: It is PM 7:00. You should go home.</i></pre><p>Also named arguments that have not the <i>-multiple</i> attribute can be provided multiple times. Only the last provided argument will be retained in such a case:</p><pre><b>display_message -mtype Info -text &quot;It is PM 7:00.&quot; -mtype Warning</b>
<i>-&gt; Warning: It is PM 7:00.</i></pre> <h3>UNNAMED ARGUMENTS FIRST, NAMED ARGUMENTS LATER (TK STYLE)</h3>
<p>A procedure that has been defined while the variable <b>tepam::named_arguments_first</b> was set to 1, or with the procedure attribute <i>-named_arguments_first</i> set to 1 has to be called in the Tcl style. The following procedure declaration will be used in this section to illustrate the meaning of this calling style:</p> <pre><b>set tepam::named_arguments_first 1</b>
tepam::procedure my_proc {
   -args {
      {-n1 -default &quot;&quot;}
      {-n2 -default &quot;&quot;}
      {u1 -default &quot;&quot;}
      {u2 -default &quot;&quot;}
   }
} {
   puts &quot;n1:'$n1', n2:'$n2', u1:'$u1', u2:'$u2'&quot;
}</pre><p>The unnamed arguments are placed at the end of procedure call, after the named arguments:</p><pre>my_proc <b>-n1 N1 -n2 N2 U1 U2</b>
<i>-&gt; n1:'N1', n2:'N2', u1:'U1', u2:'U2'</i></pre><p>The argument parser considers the first argument that doesn't start with the '-' character as well as all following arguments as unnamed argument:</p><pre>my_proc <b>U1 U2</b>
<i>-&gt; n1:'', n2:'', u1:'U1', u2:'U2'</i></pre><p>Named arguments can be defined multiple times. If the named argument has the <i>-multiply</i> attribute, all argument values will be collected in a list. Otherwise, only the last provided attribute value will be retained:</p><pre>my_proc <b>-n1 N1 -n2 N2 -n1 M1 U1 U2</b>
<i>-&gt; n1:'M1', n2:'N2', u1:'U1', u2:'U2'</i></pre><p>The name of the first unnamed argument has therefore not to start with the '-' character. The unnamed argument is otherwise considered as name of another named argument. This is especially important if the first unnamed argument is given by a variable that can contain any character strings:</p><pre>my_proc <b>-n1 N1 -n2 N2 &quot;-&gt;&quot; &quot;&lt;-&quot;</b>
<i>-&gt; my_proc: Argument '-&gt;' not known</i>
set U1 &quot;-&gt;&quot;
my_proc <b>-n1 N1 -n2 N2 $U1 U2</b>
my_proc: Argument '-&gt;' not known</pre><p>The '--' flag allows separating unambiguously the unnamed arguments from the named arguments. All data after the '--' flag will be considered as unnamed argument:</p><pre>my_proc <b>-n1 N1 -n2 N2 -- &quot;-&gt;&quot; &quot;&lt;-&quot;</b>
<i>-&gt; n1:'N1', n2:'N2', u1:'-&gt;', u2:'&lt;-'</i>
set U1 &quot;-&gt;&quot;
my_proc <b>-n1 N1 -n2 N2 -- $U1 U2</b>
<i>-&gt; n1:'N1', n2:'N2', u1:'-&gt;', u2:'&lt;-'</i></pre> <h3>NAMED ARGUMENTS FIRST, UNNAMED ARGUMENTS LATER (TCL STYLE)</h3>
<p>The Tk calling style will be chosen if a procedure is defined while the variable <b>tepam::named_arguments_first</b> is set to 0, or if the procedure attribute <i>-named_arguments_first</i> has been set to 0. The following procedure will be used in this section to illustrate this calling style:</p> <pre><b>set tepam::named_arguments_first 0</b>
tepam::procedure my_proc {
   -args {
      {-n1 -default &quot;&quot;}
      {-n2 -default &quot;&quot;}
      {u1}
      {u2 -default &quot;&quot; -multiple}
   }
} {
   puts &quot;n1:'$n1', n2:'$n2', u1:'$u1', u2:'$u2'&quot;
}</pre><p>The unnamed arguments have to be provided first in this case. The named arguments are provided afterwards:</p><pre>my_proc <b>U1 U2 -n1 N1 -n2 N2</b>
<i>-&gt; n1:'N1', n1:'N1', u1:'U1', u2:'U2'</i></pre><p>The argument parser will assign to each defined unnamed argument a value before it switches to read the named arguments. This default behavior changes a bit if there are unnamed arguments that are optional or that can take multiple values.</p><p>An argument value will only be assigned to an unnamed argument that is optional (that has either the <i>-optional</i> attribute or that has a default value), if the value is not beginning with the '-' character or if no named arguments are defined. The value that starts with '-' is otherwise considered as the name of a named argument.</p>
<p>Argument values are assigned to an argument that has the <i>-multiple</i> attribute as long as the parameter value doesn't starts with the '-' character.</p>
<p>Values that start with the '-' character can therefore not be assigned to optional unnamed arguments, which restricts the usage of the Tcl procedure calling style. The Tk style may be preferable in some cases, since it allows separating unambiguously the named arguments from the unnamed ones with the '--' flag.</p>
<p>Let's explore in a bit less theoretically the ways how the previously defined procedure can be called: The first example calls the procedure without any parameters, which leads to an error since <i>u1</i> is a mandatory argument:</p> <pre>my_proc
<i>-&gt; my_proc: Required argument is missing: u1</i></pre><p>The procedure call is valid if one parameter is provided for <i>u1</i>:</p><pre>my_proc <b>U1</b>
<i>-&gt; n1:'', n2:'', u1:'U1', u2:''</i></pre><p>If more parameters are provided that are not starting with the '-' character, they will be attributed to the unnamed arguments. <i>U2</i> will receive 3 of these parameters, since it accepts multiple values:</p><pre>my_proc <b>U1 U2 U3 U4</b>
<i>-&gt; n1:'', n2:'', u1:'U1', u2:'U2 U3 U4'</i></pre><p>As soon as one parameter starts with '-' and all unnamed arguments have been assigned, the argument manager tries to interpret the parameter as name of a named argument. The procedure call will fail if a value beginning with '-' is assigned to an unnamed argument:</p><pre>my_proc <b>U1 U2 U3 U4 -U5</b>
<i>-&gt; my_proc: Argument '-U5' not known</i></pre><p>The attribution of a parameter to a named argument will fail if there are undefined unnamed (non optional) arguments. The name specification will in this case simply be considered as a parameter value that is attributed to the <i>next</i> unnamed argument. This was certainly not the intention in the following example:</p><pre>my_proc <b>-n1 N1</b>
<i>-&gt; n1:'', n2:'', u1:'-n1', u2:'N1'</i></pre><p>The situation is completely different if values have already been assigned to all mandatory unnamed arguments. A parameter beginning with the '-' character will in this case be considered as a name identifier for a named argument:</p><pre>my_proc <b>U1 -n1 N1</b>
<i>-&gt; n1:'N1', n2:'', u1:'U1', u2:''</i></pre><p>No unnamed arguments are allowed behind the named arguments:</p><pre>my_proc <b>U1 -n1 N1 U2</b>
<i>-&gt; my_proc: Argument 'U2' is not an option</i></pre><p>The '--' flag has no special meaning if not all mandatory arguments have got assigned a value. This flag will simply be attributed to one of the unnamed arguments:</p><pre>my_proc <b>-- -n1 N1</b>
<i>-&gt; n1:'N1', n2:'', u1:'--', u2:''</i></pre><p>But the '--' flag is simply ignored if the argument parser has started to handle the named arguments:</p><pre>my_proc <b>U1 -- -n1 N1</b>
<i>-&gt; n1:'N1', n2:'', u1:'U1', u2:''</i>
my_proc <b>U1 -n1 N1 -- -n2 N2</b>
<i>-&gt; n1:'N1', n2:'N2', u1:'U1', u2:''</i></pre> <h3>RAW ARGUMENT LIST</h3>
<p>It may be necessary sometimes that the procedure body is able to access the entire list of arguments provided during a procedure call. This can happen via the <b>args</b> variable that contains always the unprocessed argument list:</p> <pre>tepam::procedure {display_message} {
   -args {
      {-mtype -choices {Warning Error} -default Warning}
      {text -type string -multiple}
   }
} {
   puts &quot;args: <b>$args</b>&quot;
}
display_message -mtype Warning &quot;It is 7:00&quot;
<i>-&gt; args: -mtype Warning {It is 7:00}</i></pre> <h2>SEE ALSO</h2>
<p>tepam(3tcl), tepam::argument_dialogbox(3tcl)</p> <h2>KEYWORDS</h2>
<p>argument integrity, argument validation, arguments, procedure, subcommand</p> <h2>CATEGORY</h2>
<p>Procedures, arguments, parameters, options</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2013, Andreas Drollinger
</pre>
