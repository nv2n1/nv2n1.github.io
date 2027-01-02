---
title: "LaTeXML::Package(3)"
name: "latexml-package"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-package/"
description: "\"LaTeXML::Package\" – Support for package implementations and document customization."
---

<p>&quot;LaTeXML::Package&quot; – Support for package implementations and document customization.</p> <h2>SYNOPSIS</h2>
<p>This package defines and exports most of the procedures users will need to customize or extend LaTeXML. The LaTeXML implementation of some package might look something like the following, but see the installed "LaTeXML/Package" directory for realistic examples.</p><pre><code>  package LaTeXML::Package::pool;  # to put new subs &amp; variables in common pool
  use LaTeXML::Package;            # to load these definitions
  use strict;                      # good style
  use warnings;
  #
  # Load "anotherpackage"
  RequirePackage('anotherpackage');
  #
  # A simple macro, just like in TeX
  DefMacro('\thesection', '\thechapter.\roman{section}');
  #
  # A constructor defines how a control sequence generates XML:
  DefConstructor('\thanks{}', "&lt;ltx:thanks&gt;#1&lt;/ltx:thanks&gt;");
  #
  # And a simple environment ...
  DefEnvironment('{abstract}','&lt;abstract&gt;#body&lt;/abstract&gt;');
  #
  # A math  symbol \Real to stand for the Reals:
  DefMath('\Real', "\x{211D}", role=&gt;'ID');
  #
  # Or a semantic floor:
  DefMath('\floor{}','\left\lfloor#1\right\rfloor');
  #
  # More esoteric ...
  # Use a RelaxNG schema
  RelaxNGSchema("MySchema");
  # Or use a special DocType if you have to:
  # DocType("rootelement",
  #         "-//Your Site//Your DocType",'your.dtd',
  #          prefix=&gt;"http://whatever/");
  #
  # Allow sometag elements to be automatically closed if needed
  Tag('prefix:sometag', autoClose=&gt;1);
  #
  # Don't forget this, so perl knows the package loaded.
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a large set of utilities and declarations that are useful for writing `bindings': LaTeXML-specific implementations of a set of control sequences such as would be defined in a LaTeX style or class file. They are also useful for controlling and customization of LaTeXML's processing. See the &quot;See also&quot; section, below, for additional lower-level modules imported &amp; re-exported.</p>
<p>To a limited extent (and currently only when explicitly enabled), LaTeXML can process the raw TeX code found in style files. However, to preserve document structure and semantics, as well as for efficiency, it is usually necessary to supply a LaTeXML-specific `binding' for style and class files. For example, a binding &quot;mypackage.sty.ltxml&quot; would encode LaTeXML-specific implementations of all the control sequences in &quot;mypackage.sty&quot; so that &quot;\usepackage{mypackage}&quot; would work. Similarly for &quot;myclass.cls.ltxml&quot;. Additionally, document-specific bindings can be supplied: before processing a TeX source file, eg &quot;mydoc.tex&quot;, LaTeXML will automatically include the definitions and settings in &quot;mydoc.latexml&quot;. These &quot;.ltxml&quot; and &quot;.latexml&quot; files should be placed LaTeXML's searchpaths, where will find them: either in the current directory or in a directory given to the --path option, or possibly added to the variable SEARCHPATHS).</p>
<p>Since LaTeXML mimics TeX, a familiarity with TeX's processing model is critical. LaTeXML models: catcodes and tokens (See LaTeXML::Core::Token, LaTeXML::Core::Tokens) which are extracted from the plain source text characters by the LaTeXML::Core::Mouth; &quot;Macros&quot;, which are expanded within the LaTeXML::Core::Gullet; and &quot;Primitives&quot;, which are digested within the LaTeXML::Core::Stomach to produce LaTeXML::Core::Box, LaTeXML::Core::List. A key additional feature is the &quot;Constructors&quot;: when digested they generate a LaTeXML::Core::Whatsit which, upon absorption by LaTeXML::Core::Document, inserts text or XML fragments in the final document tree.</p>
<p><i>Notation:</i> Many of the following forms take code references as arguments or options. That is, either a reference to a defined sub, eg. &quot;\&amp;somesub&quot;, or an anonymous function &quot;sub { ... }&quot;. To document these cases, and the arguments that are passed in each case, we'll use a notation like &quot;<i>code</i>($stomach,...)&quot;.</p> <h3>Control Sequences</h3>
<p>Many of the following forms define the behaviour of control sequences. While in TeX you'll typically only define macros, LaTeXML is effectively redefining TeX itself, so we define &quot;Macros&quot; as well as &quot;Primitives&quot;, &quot;Registers&quot;, &quot;Constructors&quot; and &quot;Environments&quot;. These define the behaviour of these control sequences when processed during the various phases of LaTeX's imitation of TeX's digestive tract.</p>
<p><i>Prototypes</i></p>
<p>LaTeXML uses a more convenient method of specifying parameter patterns for control sequences. The first argument to each of these defining forms (&quot;DefMacro&quot;, &quot;DefPrimive&quot;, etc) is a <i>prototype</i> consisting of the control sequence being defined along with the specification of parameters required by the control sequence. Each parameter describes how to parse tokens following the control sequence into arguments or how to delimit them. To simplify coding and capture common idioms in TeX/LaTeX programming, latexml's parameter specifications are more expressive than TeX's &quot;\def&quot; or LaTeX's &quot;\newcommand&quot;. Examples of the prototypes for familiar TeX or LaTeX control sequences are:</p>

<pre>   DefConstructor('\usepackage[]{}',...
   DefPrimitive('\multiply Variable SkipKeyword:by Number',..
   DefPrimitive('\newcommand OptionalMatch:* DefToken[]{}', ...
</pre>
<p>The general syntax for parameter specification is</p>
<dl> 
<dt>&quot;{<i>spec</i>}&quot;</dt> 
<dd>reads a regular TeX argument. <i>spec</i> can be omitted (ie. &quot;{}&quot;). Otherwise <i>spec</i> is itself a parameter specification and the argument is reparsed to accordingly. (&quot;{}&quot; is a shorthand for &quot;Plain&quot;.)</dd> 
<dt>&quot;[<i>spec</i>]&quot;</dt> 
<dd>reads an LaTeX-style optional argument. <i>spec</i> can be omitted (ie. &quot;{}&quot;). Otherwise, if <i>spec</i> is of the form Default:stuff, then stuff would be the default value. Otherwise <i>spec</i> is itself a parameter specification and the argument, if supplied, is reparsed according to that specification. (&quot;[]&quot; is a shorthand for &quot;Optional&quot;.)</dd> 
<dt><i>Type</i></dt> 
<dd>Reads an argument of the given type, where either Type has been declared, or there exists a ReadType function accessible from LaTeXML::Package::Pool. See the available types, below.</dd> 
<dt>&quot;<i>Type</i>:<i>value</i> | <i>Type</i>:<i>value1</i>:<i>value2</i>...&quot;</dt> 
<dd>These forms invoke the parser for <i>Type</i> but pass additional Tokens to the reader function. Typically this would supply defaults or parameters to a match.</dd> 
<dt>&quot;Optional<i>Type</i>&quot;</dt> 
<dd>Similar to <i>Type</i>, but it is not considered an error if the reader returns undef.</dd> 
<dt>&quot;Skip<i>Type</i>&quot;</dt> 
<dd>Similar to &quot;Optional&quot;<i>Type</i>, but the value returned from the reader is ignored, and does not occupy a position in the arguments list.</dd>
</dl>
<p>The predefined argument <i>Type</i>s are as follows.</p>
<dl> 
<dt>&quot;Plain, Semiverbatim&quot;</dt> 
<dd> <p>Reads a standard TeX argument being either the next token, or if the next token is an {, the balanced token list. In the case of &quot;Semiverbatim&quot;, many catcodes are disabled, which is handy for URL's, labels and similar.</p> </dd> 
<dt>&quot;Token, XToken&quot;</dt> 
<dd> <p>Read a single TeX Token. For &quot;XToken&quot;, if the next token is expandable, it is repeatedly expanded until an unexpandable token remains, which is returned.</p> </dd> 
<dt>&quot;Number, Dimension, Glue | MuGlue&quot;</dt> 
<dd> <p>Read an Object corresponding to Number, Dimension, Glue or MuGlue, using TeX's rules for parsing these objects.</p> </dd> 
<dt>&quot;Until:<i>match</i> | XUntil:&quot;<i>match</i>&gt;</dt> 
<dd> <p>Reads tokens until a match to the tokens <i>match</i> is found, returning the tokens preceding the match. This corresponds to TeX delimited arguments. For &quot;XUntil&quot;, tokens are expanded as they are matched and accumulated (but a brace reads and accumulates till a matching close brace, without expanding).</p> </dd> 
<dt>&quot;UntilBrace&quot;</dt> 
<dd> <p>Reads tokens until the next open brace &quot;{&quot;. This corresponds to the peculiar TeX construct &quot;\def\foo#{...&quot;.</p> </dd> 
<dt>&quot;Match:<i>match(|match)*</i> | Keyword:&quot;<i>match(|match)*</i>&gt;</dt> 
<dd> <p>Reads tokens expecting a match to one of the token lists <i>match</i>, returning the one that matches, or undef. For &quot;Keyword&quot;, case and catcode of the <i>matches</i> are ignored. Additionally, any leading spaces are skipped.</p> </dd> 
<dt>&quot;Balanced&quot;</dt> 
<dd> <p>Read tokens until a closing }, but respecting nested {} pairs.</p> </dd> 
<dt>&quot;BalancedParen&quot;</dt> 
<dd> <p>Read a parenthesis delimited tokens, but does <i>not</i> balance any nested parentheses.</p> </dd> 
<dt>&quot;Undigested, Digested, DigestUntil:<i>match</i>&quot;</dt> 
<dd> <p>These types alter the usual sequence of tokenization and digestion in separate stages (like TeX). A &quot;Undigested&quot; parameter inhibits digestion completely and remains in token form. A &quot;Digested&quot; parameter gets digested until the (required) opening { is balanced; this is useful when the content would usually need to have been protected in order to correctly deal with catcodes. &quot;DigestUntil&quot; digests tokens until a token matching <i>match</i> is found.</p> </dd> 
<dt>&quot;Variable&quot;</dt> 
<dd> <p>Reads a token, expanding if necessary, and expects a control sequence naming a writable register. If such is found, it returns an array of the corresponding definition object, and any arguments required by that definition.</p> </dd> 
<dt>&quot;SkipSpaces, Skip1Space&quot;</dt> 
<dd> <p>Skips one, or any number of, space tokens, if present, but contributes nothing to the argument list.</p> </dd>
</dl>
<p><i>Common Options</i></p>
<dl> 
<dt>&quot;scope=&gt;'local' | 'global' | <i>scope</i>&quot;</dt> 
<dd>Most defining commands accept an option to control how the definition is stored, for global or local definitions, or using a named <i>scope</i> A named scope saves a set of definitions and values that can be activated at a later time. <p>Particularly interesting forms of scope are those that get automatically activated upon changes of counter and label. For example, definitions that have &quot;scope=&gt;'section:1.1'&quot; will be activated when the section number is &quot;1.1&quot;, and will be deactivated when that section ends.</p> </dd> 
<dt>&quot;locked=&gt;<i>boolean</i>&quot;</dt> 
<dd>This option controls whether this definition is locked from further changes in the TeX sources; this keeps local 'customizations' by an author from overriding important LaTeXML definitions and breaking the conversion.</dd> 
<dt>&quot;protected=&gt;<i>boolean</i>&quot;</dt> 
<dd>Makes a definition &quot;protected&quot;, in the sense of eTeX's &quot;\protected&quot; directive. This inhibits expansion under certain circumstances.</dd> 
<dt>&quot;robust=&gt;<i>boolean</i>&quot;</dt> 
<dd>Makes a definition &quot;robust&quot;, in the sense of LaTeX's &quot;\DeclareRobustCommand&quot;. This essentially creates an indirect macro definition which is preceded by &quot;\protect&quot;. This inhibits expansion (and argument processing!) under certain circumstances. It usually only makes sense for macros, but may be useful for Primitives, Constructors and DefMath in cases where LaTeX would normally have created a macro that needs protection.</dd>
</dl>
<p><i>Macros</i></p>
<dl> 
<dt>&quot;DefMacro(<i>prototype</i>, <i>expansion</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Defines the macro expansion for <i>prototype</i>; a macro control sequence that is expanded during macro expansion time in the LaTeXML::Core::Gullet. The <i>expansion</i> should be one of <i>tokens</i> | <i>string</i> | <i>code</i>($gullet,@args)&gt;: a <i>string</i> will be tokenized upon first usage. Any macro arguments will be substituted for parameter indicators (eg #1) in the <i>tokens</i> or tokenized <i>string</i> and the result is used as the expansion of the control sequence. If <i>code</i> is used, it is called at expansion time and should return a list of tokens as its result.</p> <p>DefMacro options are</p> </dd>
</dl> <dl> 
<dt>&quot;scope=&gt;<i>scope</i>&quot;,</dt> 
 
<dt>&quot;locked=&gt;<i>boolean</i>&quot;</dt> 
<dd>See &quot;Common Options&quot;.</dd> 
<dt>&quot;mathactive=&gt;<i>boolean</i>&quot;</dt> 
<dd>specifies a definition that will only be expanded in math mode; the control sequence must be a single character.</dd>
</dl> <p>Examples:</p>

<pre>  DefMacro('\thefootnote','\arabic{footnote}');
  DefMacro('\today',sub { ExplodeText(today()); });
</pre> <dl> 
<dt>&quot;DefMacroI(<i>cs</i>, <i>paramlist</i>, <i>expansion</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Internal form of &quot;DefMacro&quot; where the control sequence and parameter list have already been separated; useful for definitions from within code. Also, slightly more efficient for macros with no arguments (use &quot;undef&quot; for <i>paramlist</i>), and useful for obscure cases like defining &quot;\begin{something*}&quot; as a Macro.</p> </dd>
</dl>
<p><i>Conditionals</i></p>
<dl> 
<dt>&quot;DefConditional(<i>prototype</i>, <i>test</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Defines a conditional for <i>prototype</i>; a control sequence that is processed during macro expansion time (in the LaTeXML::Core::Gullet). A conditional corresponds to a TeX &quot;\if&quot;. If the <i>test</i> is &quot;undef&quot;, a &quot;\newif&quot; type of conditional is defined, which is controlled with control sequences like &quot;\footrue&quot; and &quot;\foofalse&quot;. Otherwise the <i>test</i> should be &quot;<i>code</i>($gullet,@args)&quot; (with the control sequence's arguments) that is called at expand time to determine the condition. Depending on whether the result of that evaluation returns a true or false value (in the usual Perl sense), the result of the expansion is either the first or else code following, in the usual TeX sense.</p> <p>DefConditional options are</p> </dd>
</dl> <dl> 
<dt>&quot;scope=&gt;<i>scope</i>&quot;,</dt> 
 
<dt>&quot;locked=&gt;<i>boolean</i>&quot;</dt> 
<dd>See &quot;Common Options&quot;.</dd> 
<dt>&quot;skipper=&gt;<i>code</i>($gullet)&quot;</dt> 
<dd>This option is <i>only</i> used to define &quot;\ifcase&quot;.</dd>
</dl> <p>Example:</p>

<pre>  DefConditional('\ifmmode',sub {
     LookupValue('IN_MATH'); });
</pre> <dl> 
<dt>&quot;DefConditionalI(<i>cs</i>, <i>paramlist</i>, <i>test</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Internal form of &quot;DefConditional&quot; where the control sequence and parameter list have already been parsed; useful for definitions from within code. Also, slightly more efficient for conditinal with no arguments (use &quot;undef&quot; for &quot;paramlist&quot;).</p> </dd> 
<dt>&quot;IfCondition(<i>$ifcs</i>,<i>@args</i>)&quot;</dt> 
<dd> <p>&quot;IfCondition&quot; allows you to test a conditional from within perl. Thus something like &quot;if(IfCondition('\ifmmode')){ domath } else { dotext }&quot; might be equivalent to TeX's &quot;\ifmmode domath \else dotext \fi&quot;.</p> </dd>
</dl>
<p><i>Primitives</i></p>
<dl> 
<dt>&quot;DefPrimitive(<i>prototype</i>, <i>replacement</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Defines a primitive control sequence; a primitive is processed during digestion (in the LaTeXML::Core::Stomach), after macro expansion but before Construction time. Primitive control sequences generate Boxes or Lists, generally containing basic Unicode content, rather than structured XML. Primitive control sequences are also executed for side effect during digestion, effecting changes to the LaTeXML::Core::State.</p> <p>The <i>replacement</i> can be a string used as the text content of a Box to be created (using the current font). Alternatively <i>replacement</i> can be &quot;<i>code</i>($stomach,@args)&quot; (with the control sequence's arguments) which is invoked at digestion time, probably for side-effect, but returning Boxes or Lists or nothing. <i>replacement</i> may also be undef, which contributes nothing to the document, but does record the TeX code that created it.</p> <p>DefPrimitive options are</p> </dd>
</dl> <dl> 
<dt>&quot;scope=&gt;<i>scope</i>&quot;,</dt> 
 
<dt>&quot;locked=&gt;<i>boolean</i>&quot;</dt> 
<dd>See &quot;Common Options&quot;.</dd> 
<dt>&quot;mode=&gt; ('text' | 'display_math' | 'inline_math')&quot;</dt> 
<dd>Changes to this mode during digestion.</dd> 
<dt>&quot;font=&gt;{<i>%fontspec</i>}&quot;</dt> 
<dd>Specifies the font to use (see &quot;Fonts&quot;). If the font change is to only apply to material generated within this command, you would also use &quot;&lt;bounded=&quot;1&gt;&gt;; otherwise, the font will remain in effect afterwards as for a font switching command.</dd> 
<dt>&quot;bounded=&gt;<i>boolean</i>&quot;</dt> 
<dd>If true, TeX grouping (ie. &quot;{}&quot;) is enforced around this invocation.</dd> 
<dt>&quot;requireMath=&gt;<i>boolean</i>&quot;,</dt> 
 
<dt>&quot;forbidMath=&gt;<i>boolean</i>&quot;</dt> 
<dd>specifies whether the given constructor can <i>only</i> appear, or <i>cannot</i> appear, in math mode.</dd> 
<dt>&quot;beforeDigest=&gt;<i>code</i>($stomach)&quot;</dt> 
<dd>supplies a hook to execute during digestion just before the main part of the primitive is executed (and before any arguments have been read). The <i>code</i> should either return nothing (return;) or a list of digested items (Box's,List,Whatsit). It can thus change the State and/or add to the digested output.</dd> 
<dt>&quot;afterDigest=&gt;<i>code</i>($stomach)&quot;</dt> 
<dd>supplies a hook to execute during digestion just after the main part of the primitive ie executed. it should either return nothing (return;) or digested items. It can thus change the State and/or add to the digested output.</dd> 
<dt>&quot;isPrefix=&gt;<i>boolean</i>&quot;</dt> 
<dd>indicates whether this is a prefix type of command; This is only used for the special TeX assignment prefixes, like &quot;\global&quot;.</dd>
</dl> <p>Example:</p>

<pre>   DefPrimitive('\begingroup',sub { $_[0]-&gt;begingroup; });
</pre> <dl> 
<dt>&quot;DefPrimitiveI(<i>cs</i>, <i>paramlist</i>, <i>code</i>($stomach,@args), <i>%options</i>);&quot;</dt> 
<dd> <p>Internal form of &quot;DefPrimitive&quot; where the control sequence and parameter list have already been separated; useful for definitions from within code.</p> </dd>
</dl>
<p><i>Registers</i></p>
<dl> 
<dt>&quot;DefRegister(<i>prototype</i>, <i>value</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Defines a register with <i>value</i> as the initial value (a Number, Dimension, Glue, MuGlue or Tokens --- I haven't handled Box's yet). Usually, the <i>prototype</i> is just the control sequence, but registers are also handled by prototypes like &quot;\count{Number}&quot;. &quot;DefRegister&quot; arranges that the register value can be accessed when a numeric, dimension, ... value is being read, and also defines the control sequence for assignment.</p> <p>Options are</p> </dd>
</dl> <dl> 
<dt>&quot;readonly=&gt;<i>boolean</i>&quot;</dt> 
<dd>specifies if it is not allowed to change this value.</dd> 
<dt>&quot;getter=&gt;<i>code</i>(@args)&quot;,</dt> 
 
<dt>&quot;setter=&gt;<i>code</i>($value,$scope,@args)&quot;</dt> 
<dd>By default <i>value</i> is stored in the State's Value table under a name concatenating the control sequence and argument values. These options allow other means of fetching and storing the value.</dd>
</dl> <p>Example:</p>

<pre>  DefRegister('\pretolerance',Number(100));
</pre> <dl> 
<dt>&quot;DefRegisterI(<i>cs</i>, <i>paramlist</i>, <i>value</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Internal form of &quot;DefRegister&quot; where the control sequence and parameter list have already been parsed; useful for definitions from within code.</p> </dd>
</dl>
<p><i>Constructors</i></p>
<dl> 
<dt>&quot;DefConstructor(<i>prototype</i>, <i>$replacement</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>The Constructor is where LaTeXML really starts getting interesting; invoking the control sequence will generate an arbitrary XML fragment in the document tree. More specifically: during digestion, the arguments will be read and digested, creating a LaTeXML::Core::Whatsit to represent the object. During absorption by the LaTeXML::Core::Document, the &quot;Whatsit&quot; will generate the XML fragment according to <i>replacement</i>. The <i>replacement</i> can be &quot;<i>code</i>($document,@args,%properties)&quot; which is called during document absorption to create the appropriate XML (See the methods of LaTeXML::Core::Document).</p> <p>More conveniently, <i>replacement</i> can be an pattern: simply a bit of XML as a string with certain substitutions to be made. The substitutions are of the following forms:</p> </dd>
</dl> <dl> 
<dt>&quot;#1, #2 ... #name&quot;</dt> 
<dd>These are replaced by the corresponding argument (for #1) or property (for #name) stored with the Whatsit. Each are turned into a string when it appears as in an attribute position, or recursively processed when it appears as content.</dd> 
<dt>&quot;&amp;<i>function</i>(@args)&quot;</dt> 
<dd>Another form of substituted value is prefixed with &quot;&amp;&quot; which invokes a function. For example,  &amp;func(#1)  would invoke the function &quot;func&quot; on the first argument to the control sequence; what it returns will be inserted into the document.</dd> 
<dt>&quot;?<i>test</i>(<i>pattern</i>)&quot; or &quot;?<i>test</i>(<i>ifpattern</i>)(<i>elsepattern</i>)&quot;</dt> 
<dd>Patterns can be conditionallized using this form. The <i>test</i> is any of the above expressions (eg. &quot;#1&quot;), considered true if the result is non-empty. Thus &quot;?#1(&lt;foo/&gt;)&quot; would add the empty element &quot;foo&quot; if the first argument were given.</dd> 
<dt>&quot;^&quot;</dt> 
<dd>If the constructor <i>begins</i> with &quot;^&quot;, the XML fragment is allowed to <i>float up</i> to a parent node that is allowed to contain it, according to the Document Type.</dd>
</dl> <p>The Whatsit property &quot;font&quot; is defined by default. Additional properties &quot;body&quot; and &quot;trailer&quot; are defined when &quot;captureBody&quot; is true, or for environments. By using &quot;$whatsit-&gt;setProperty(key=&gt;$value);&quot; within &quot;afterDigest&quot;, or by using the &quot;properties&quot; option, other properties can be added.</p>
<p>DefConstructor options are</p>
<dl> 
<dt>&quot;scope=&gt;<i>scope</i>&quot;,</dt> 
 
<dt>&quot;locked=&gt;<i>boolean</i>&quot;</dt> 
<dd>See &quot;Common Options&quot;.</dd> 
<dt>&quot;mode=&gt;<i>mode</i>&quot;,</dt> 
 
<dt>&quot;font=&gt;{<i>%fontspec</i>}&quot;,</dt> 
 
<dt>&quot;bounded=&gt;<i>boolean</i>&quot;,</dt> 
 
<dt>&quot;requireMath=&gt;<i>boolean</i>&quot;,</dt> 
 
<dt>&quot;forbidMath=&gt;<i>boolean</i>&quot;</dt> 
<dd>These options are the same as for &quot;Primitives&quot;</dd> 
<dt>&quot;reversion=&gt;<i>texstring</i> | <i>code</i>($whatsit,#1,#2,...)&quot;</dt> 
<dd>specifies the reversion of the invocation back into TeX tokens (if the default reversion is not appropriate). The <i>textstring</i> string can include &quot;#1&quot;, &quot;#2&quot;... The <i>code</i> is called with the $whatsit and digested arguments and must return a list of Token's.</dd> 
<dt>&quot;alias=&gt;<i>control_sequence</i>&quot;</dt> 
<dd>provides a control sequence to be used in the &quot;reversion&quot; instead of the one defined in the &quot;prototype&quot;. This is a convenient alternative for reversion when a 'public' command conditionally expands into an internal one, but the reversion should be for the public command.</dd> 
<dt>&quot;sizer=&gt;<i>string</i> | <i>code</i>($whatsit)&quot;</dt> 
<dd>specifies how to compute (approximate) the displayed size of the object, if that size is ever needed (typically needed for graphics generation). If a string is given, it should contain only a sequence of &quot;#1&quot; or &quot;#name&quot; to access arguments and properties of the Whatsit: the size is computed from these items layed out side-by-side. If <i>code</i> is given, it should return the three Dimensions (width, height and depth). If neither is given, and the &quot;reversion&quot; specification is of suitible format, it will be used for the sizer.</dd> 
<dt>&quot;properties=&gt;{<i>%properties</i>} | <i>code</i>($stomach,#1,#2...)&quot;</dt> 
<dd>supplies additional properties to be set on the generated Whatsit. In the first form, the values can be of any type, but if a value is a code references, it takes the same args ($stomach,#1,#2,...) and should return the value; it is executed before creating the Whatsit. In the second form, the code should return a hash of properties.</dd> 
<dt>&quot;beforeDigest=&gt;<i>code</i>($stomach)&quot;</dt> 
<dd>supplies a hook to execute during digestion just before the Whatsit is created. The <i>code</i> should either return nothing (return;) or a list of digested items (Box's,List,Whatsit). It can thus change the State and/or add to the digested output.</dd> 
<dt>&quot;afterDigest=&gt;<i>code</i>($stomach,$whatsit)&quot;</dt> 
<dd>supplies a hook to execute during digestion just after the Whatsit is created (and so the Whatsit already has its arguments and properties). It should either return nothing (return;) or digested items. It can thus change the State, modify the Whatsit, and/or add to the digested output.</dd> 
<dt>&quot;beforeConstruct=&gt;<i>code</i>($document,$whatsit)&quot;</dt> 
<dd>supplies a hook to execute before constructing the XML (generated by <i>replacement</i>).</dd> 
<dt>&quot;afterConstruct=&gt;<i>code</i>($document,$whatsit)&quot;</dt> 
<dd>Supplies <i>code</i> to execute after constructing the XML.</dd> 
<dt>&quot;captureBody=&gt;<i>boolean</i> | <i>Token</i>&quot;</dt> 
<dd>if true, arbitrary following material will be accumulated into a `body' until the current grouping level is reverted, or till the &quot;Token&quot; is encountered if the option is a &quot;Token&quot;. This body is available as the &quot;body&quot; property of the Whatsit. This is used by environments and math.</dd> 
<dt>&quot;nargs=&gt;<i>nargs</i>&quot;</dt> 
<dd>This gives a number of args for cases where it can't be inferred directly from the <i>prototype</i> (eg. when more args are explicitly read by hooks).</dd>
</dl> 
<dl> 
<dt>&quot;DefConstructorI(<i>cs</i>, <i>paramlist</i>, <i>replacement</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Internal form of &quot;DefConstructor&quot; where the control sequence and parameter list have already been separated; useful for definitions from within code.</p> </dd> 
<dt>&quot;DefMath(<i>prototype</i>, <i>tex</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>A common shorthand constructor; it defines a control sequence that creates a mathematical object, such as a symbol, function or operator application. The options given can effectively create semantic macros that contribute to the eventual parsing of mathematical content. In particular, it generates an XMDual using the replacement <i>tex</i> for the presentation. The content information is drawn from the name and options</p> <p>&quot;DefMath&quot; accepts the options:</p> </dd>
</dl> <dl> 
<dt>&quot;scope=&gt;<i>scope</i>&quot;,</dt> 
 
<dt>&quot;locked=&gt;<i>boolean</i>&quot;</dt> 
<dd>See &quot;Common Options&quot;.</dd> 
<dt>&quot;font=&gt;{<i>%fontspec</i>}&quot;,</dt> 
 
<dt>&quot;reversion=&gt;<i>reversion</i>&quot;,</dt> 
 
<dt>&quot;alias=&gt;<i>cs</i>&quot;,</dt> 
 
<dt>&quot;sizer=&gt;<i>sizer</i>&quot;,</dt> 
 
<dt>&quot;properties=&gt;<i>properties</i>&quot;,</dt> 
 
<dt>&quot;beforeDigest=&gt;<i>code</i>($stomach)&quot;,</dt> 
 
<dt>&quot;afterDigest=&gt;<i>code</i>($stomach,$whatsit)&quot;,</dt> 
<dd>These options are the same as for &quot;Constructors&quot;</dd> 
<dt>&quot;name=&gt;<i>name</i>&quot;</dt> 
<dd>gives a name attribute for the object</dd> 
<dt>&quot;omcd=&gt;<i>cdname</i>&quot;</dt> 
<dd>gives the OpenMath content dictionary that name is from.</dd> 
<dt>&quot;role=&gt;<i>grammatical_role</i>&quot;</dt> 
<dd>adds a grammatical role attribute to the object; this specifies the grammatical role that the object plays in surrounding expressions. This direly needs documentation!</dd> 
<dt>&quot;mathstyle=&gt;('display' | 'text' | 'script' | 'scriptscript')&quot;</dt> 
<dd>Controls whether the this object will be presented in a specific mathstyle, or according to the current setting of &quot;mathstyle&quot;.</dd> 
<dt>&quot;scriptpos=&gt;('mid' | 'post')&quot;</dt> 
<dd>Controls the positioning of any sub and super-scripts relative to this object; whether they be stacked over or under it, or whether they will appear in the usual position. TeX.pool defines a function doScriptpos() which is useful for operators like &quot;\sum&quot; in that it sets to &quot;mid&quot; position when in displaystyle, otherwise &quot;post&quot;.</dd> 
<dt>&quot;stretchy=&gt;<i>boolean</i>&quot;</dt> 
<dd>Whether or not the object is stretchy when displayed.</dd> 
<dt>&quot;operator_role=&gt;<i>grammatical_role</i>&quot;,</dt> 
 
<dt>&quot;operator_scriptpos=&gt;<i>boolean</i>&quot;,</dt> 
 
<dt>&quot;operator_stretchy=&gt;<i>boolean</i>&quot;</dt> 
<dd>These three are similar to &quot;role&quot;, &quot;scriptpos&quot; and &quot;stretchy&quot;, but are used in unusual cases. These apply to the given attributes to the operator token in the content branch.</dd> 
<dt>&quot;nogroup=&gt;<i>boolean</i>&quot;</dt> 
<dd>Normally, these commands are digested with an implicit grouping around them, localizing changes to fonts, etc; &quot;noggroup=&gt;1&quot; inhibits this.</dd>
</dl> <p>Example:</p>

<pre>  DefMath('\infty',&quot;\x{221E}&quot;,
     role=&gt;'ID', meaning=&gt;'infinity');
</pre> <dl> 
<dt>&quot;DefMathI(<i>cs</i>, <i>paramlist</i>, <i>tex</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Internal form of &quot;DefMath&quot; where the control sequence and parameter list have already been separated; useful for definitions from within code.</p> </dd>
</dl>
<p><i>Environments</i></p>
<dl> 
<dt>&quot;DefEnvironment(<i>prototype</i>, <i>replacement</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Defines an Environment that generates a specific XML fragment. &quot;replacement&quot; is of the same form as for DefConstructor, but will generally include reference to the &quot;#body&quot; property. Upon encountering a &quot;\begin{env}&quot;: the mode is switched, if needed, else a new group is opened; then the environment name is noted; the beforeDigest hook is run. Then the Whatsit representing the begin command (but ultimately the whole environment) is created and the afterDigestBegin hook is run. Next, the body will be digested and collected until the balancing &quot;\end{env}&quot;. Then, any afterDigest hook is run, the environment is ended, finally the mode is ended or the group is closed. The body and &quot;\end{env}&quot; whatsit are added to the &quot;\begin{env}&quot;'s whatsit as body and trailer, respectively.</p> <p>&quot;DefEnvironment&quot; takes the following options:</p> </dd>
</dl> <dl> 
<dt>&quot;scope=&gt;<i>scope</i>&quot;,</dt> 
 
<dt>&quot;locked=&gt;<i>boolean</i>&quot;</dt> 
<dd>See &quot;Common Options&quot;.</dd> 
<dt>&quot;mode=&gt;<i>mode</i>&quot;,</dt> 
 
<dt>&quot;font=&gt;{<i>%fontspec</i>}&quot;</dt> 
 
<dt>&quot;requireMath=&gt;<i>boolean</i>&quot;,</dt> 
 
<dt>&quot;forbidMath=&gt;<i>boolean</i>&quot;,</dt> 
<dd>These options are the same as for &quot;Primitives&quot;</dd> 
<dt>&quot;reversion=&gt;<i>reversion</i>&quot;,</dt> 
 
<dt>&quot;alias=&gt;<i>cs</i>&quot;,</dt> 
 
<dt>&quot;sizer=&gt;<i>sizer</i>&quot;,</dt> 
 
<dt>&quot;properties=&gt;<i>properties</i>&quot;,</dt> 
 
<dt>&quot;nargs=&gt;<i>nargs</i>&quot;</dt> 
<dd>These options are the same as for &quot;Constructors&quot;</dd> 
<dt>&quot;beforeDigest=&gt;<i>code</i>($stomach)&quot;</dt> 
<dd>This hook is similar to that for &quot;DefConstructor&quot;, but it applies to the &quot;\begin{environment}&quot; control sequence.</dd> 
<dt>&quot;afterDigestBegin=&gt;<i>code</i>($stomach,$whatsit)&quot;</dt> 
<dd>This hook is similar to &quot;DefConstructor&quot;'s &quot;afterDigest&quot; but it applies to the &quot;\begin{environment}&quot; control sequence. The Whatsit is the one for the beginning control sequence, but represents the environment as a whole. Note that although the arguments and properties are present in the Whatsit, the body of the environment is <i>not</i> yet available!</dd> 
<dt>&quot;beforeDigestEnd=&gt;<i>code</i>($stomach)&quot;</dt> 
<dd>This hook is similar to &quot;DefConstructor&quot;'s &quot;beforeDigest&quot; but it applies to the &quot;\end{environment}&quot; control sequence.</dd> 
<dt>&quot;afterDigest=&gt;<i>code</i>($stomach,$whatsit)&quot;</dt> 
<dd>This hook is similar to &quot;DefConstructor&quot;'s &quot;afterDigest&quot; but it applies to the &quot;\end{environment}&quot; control sequence. Note, however that the Whatsit is only for the ending control sequence, <i>not</i> the Whatsit for the environment as a whole.</dd> 
<dt>&quot;afterDigestBody=&gt;<i>code</i>($stomach,$whatsit)&quot;</dt> 
<dd>This option supplies a hook to be executed during digestion after the ending control sequence has been digested (and all the 4 other digestion hook have executed) and after the body of the environment has been obtained. The Whatsit is the (useful) one representing the whole environment, and it now does have the body and trailer available, stored as a properties.</dd>
</dl> <p>Example:</p>

<pre>  DefConstructor('\emph{}',
     &quot;&lt;ltx:emph&gt;#1&lt;/ltx:emph&quot;, mode=&gt;'text');
</pre> <dl> 
<dt>&quot;DefEnvironmentI(<i>name</i>, <i>paramlist</i>, <i>replacement</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Internal form of &quot;DefEnvironment&quot; where the control sequence and parameter list have already been separated; useful for definitions from within code.</p> </dd>
</dl> <h3>Inputing Content and Definitions</h3>
<dl> 
<dt>&quot;FindFile(<i>name</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Find an appropriate file with the given <i>name</i> in the current directories in &quot;SEARCHPATHS&quot;. If a file ending with &quot;.ltxml&quot; is found, it will be preferred.</p> <p>Note that if the &quot;name&quot; starts with a recognized <i>protocol</i> (currently one of &quot;(literal|http|https|ftp)&quot;) followed by a colon, the name is returned, as is, and no search for files is carried out.</p> <p>The options are:</p> </dd>
</dl> <dl> 
<dt>&quot;type=&gt;<i>type</i>&quot;</dt> 
<dd>specifies the file type. If not set, it will search for both &quot;<i>name</i>.tex&quot; and <i>name</i>.</dd> 
<dt>&quot;noltxml=&gt;1&quot;</dt> 
<dd>inhibits searching for a LaTeXML binding (&quot;<i>name</i>.<i>type</i>.ltxml&quot;) to use instead of the file itself.</dd> 
<dt>&quot;notex=&gt;1&quot;</dt> 
<dd>inhibits searching for raw tex version of the file. That is, it will <i>only</i> search for the LaTeXML binding.</dd>
</dl> 
<dl> 
<dt>&quot;InputContent(<i>request</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>&quot;InputContent&quot; is used for cases when the file (or data) is plain TeX material that is expected to contribute content to the document (as opposed to pure definitions). A Mouth is opened onto the file, and subsequent reading and/or digestion will pull Tokens from that Mouth until it is exhausted, or closed.</p> <p>In some circumstances it may be useful to provide a string containing the TeX material explicitly, rather than referencing a file. In this case, the &quot;literal&quot; pseudo-protocal may be used:</p>  <pre>  InputContent('literal:\textit{Hey}');
    </pre> <p>If a file named &quot;$request.latexml&quot; exists, it will be read in as if it were a latexml binding file, before processing. This can be used for adhoc customization of the conversion of specific files, without modifying the source, or creating more elaborate bindings.</p> <p>The only option to &quot;InputContent&quot; is:</p> </dd>
</dl> <dl> 
<dt>&quot;noerror=&gt;<i>boolean</i>&quot;</dt> 
<dd>Inhibits signalling an error if no appropriate file is found.</dd>
</dl> 
<dl> 
<dt>&quot;Input(<i>request</i>);&quot;</dt> 
<dd> <p>&quot;Input&quot; is analogous to LaTeX's &quot;\input&quot;, and is used in cases where it isn't completely clear whether content or definitions is expected. Once a file is found, the approach specified by &quot;InputContent&quot; or &quot;InputDefinitions&quot; is used, depending on which type of file is found.</p> </dd> 
<dt>&quot;InputDefinitions(<i>request</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>&quot;InputDefinitions&quot; is used for loading <i>definitions</i>, ie. various macros, settings, etc, rather than document content; it can be used to load LaTeXML's binding files, or for reading in raw TeX definitions or style files. It reads and processes the material completely before returning, even in the case of TeX definitions. This procedure optionally supports the conventions used for standard LaTeX packages and classes (see &quot;RequirePackage&quot; and &quot;LoadClass&quot;).</p> <p>Options for &quot;InputDefinitions&quot; are:</p> </dd>
</dl> <dl> 
<dt>&quot;type=&gt;<i>type</i>&quot;</dt> 
<dd>the file type to search for.</dd> 
<dt>&quot;noltxml=&gt;<i>boolean</i>&quot;</dt> 
<dd>inhibits searching for a LaTeXML binding; only raw TeX files will be sought and loaded.</dd> 
<dt>&quot;notex=&gt;<i>boolean</i>&quot;</dt> 
<dd>inhibits searching for raw TeX files, only a LaTeXML binding will be sought and loaded.</dd> 
<dt>&quot;noerror=&gt;<i>boolean</i>&quot;</dt> 
<dd>inhibits reporting an error if no appropriate file is found.</dd>
</dl> <p>The following options are primarily useful when &quot;InputDefinitions&quot; is supporting standard LaTeX package and class loading.</p>
<dl> 
<dt>&quot;withoptions=&gt;<i>boolean</i>&quot;</dt> 
<dd>indicates whether to pass in any options from the calling class or package.</dd> 
<dt>&quot;handleoptions=&gt;<i>boolean</i>&quot;</dt> 
<dd>indicates whether options processing should be handled.</dd> 
<dt>&quot;options=&gt;[...]&quot;</dt> 
<dd>specifies a list of options (in the 'package options' sense) to be passed (possibly in addition to any provided by the calling class or package).</dd> 
<dt>&quot;after=&gt;<i>tokens</i> | <i>code</i>($gullet)&quot;</dt> 
<dd>provides <i>tokens</i> or <i>code</i> to be processed by a &quot;<i>name</i>.<i>type</i>-h@@k&quot; macro.</dd> 
<dt>&quot;as_class=&gt;<i>boolean</i>&quot;</dt> 
<dd>fishy option that indicates that this definitions file should be treated as if it were defining a class; typically shows up in latex compatibility mode, or AMSTeX.</dd>
</dl> <p>A handy method to use most of the TeX distribution's raw TeX definitions for a package, but override only a few with LaTeXML bindings is by defining a binding file, say &quot;tikz.sty.ltxml&quot;, to contain</p>

<pre>  InputDefinitions('tikz', type =&gt; 'sty', noltxml =&gt; 1);
</pre>
<p>which would find and read in &quot;tizk.sty&quot;, and then follow it by a couple of strategic LaTeXML definitions, &quot;DefMacro&quot;, etc.</p> <h3>Class and Packages</h3>
<dl> 
<dt>&quot;RequirePackage(<i>package</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Finds and loads a package implementation (usually &quot;<i>package</i>.sty.ltxml&quot;, unless &quot;noltxml&quot; is specified)for the requested <i>package</i>. It returns the pathname of the loaded package. The options are:</p> </dd>
</dl> <dl> 
<dt>&quot;type=&gt;<i>type</i>&quot;</dt> 
<dd>specifies the file type (default &quot;sty&quot;.</dd> 
<dt>&quot;options=&gt;[...]&quot;</dt> 
<dd>specifies a list of package options.</dd> 
<dt>&quot;noltxml=&gt;<i>boolean</i>&quot;</dt> 
<dd>inhibits searching for the LaTeXML binding for the file (ie. &quot;<i>name</i>.<i>type</i>.ltxml&quot;</dd> 
<dt>&quot;notex=&gt;1&quot;</dt> 
<dd>inhibits searching for raw tex version of the file. That is, it will <i>only</i> search for the LaTeXML binding.</dd>
</dl> 
<dl> 
<dt>&quot;LoadClass(<i>class</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Finds and loads a class definition (usually &quot;<i>class</i>.cls.ltxml&quot;). It returns the pathname of the loaded class. The only option is</p> </dd>
</dl> <dl> 
<dt>&quot;options=&gt;[...]&quot;</dt> 
<dd>specifies a list of class options.</dd>
</dl> 
<dl> 
<dt>&quot;LoadPool(<i>pool</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Loads a <i>pool</i> file (usually &quot;<i>pool</i>.pool.ltxml&quot;), one of the top-level definition files, such as TeX, LaTeX or AMSTeX. It returns the pathname of the loaded file.</p> </dd> 
<dt>&quot;DeclareOption(<i>option</i>, <i>tokens</i> | <i>string</i> | <i>code</i>($stomach));&quot;</dt> 
<dd> <p>Declares an option for the current package or class. The 2nd argument can be a <i>string</i> (which will be tokenized and expanded) or <i>tokens</i> (which will be macro expanded), to provide the value for the option, or it can be a code reference which is treated as a primitive for side-effect.</p> <p>If a package or class wants to accommodate options, it should start with one or more &quot;DeclareOptions&quot;, followed by ProcessOptions().</p> </dd> 
<dt>&quot;PassOptions(<i>name</i>, <i>ext</i>, <i>@options</i>); &quot;</dt> 
<dd> <p>Causes the given <i>@options</i><i></i> (strings) to be passed to the package (if <i>ext</i> is &quot;sty&quot;) or class (if <i>ext</i> is &quot;cls&quot;) named by <i>name</i>.</p> </dd> 
<dt>&quot;ProcessOptions(<i>%options</i>);&quot;</dt> 
<dd> <p>Processes the options that have been passed to the current package or class in a fashion similar to LaTeX. The only option (to &quot;ProcessOptions&quot; is &quot;inorder=&gt;<i>boolean</i>&quot; indicating whehter the (package) options are processed in the order they were used, like &quot;ProcessOptions*&quot;.</p> <p>This will also process a limited form of keyval class and package options, if option &quot;keysets&quot; provides a list of keyval set names, and option &quot;inorder&quot; is true.</p> </dd> 
<dt>&quot;ExecuteOptions(<i>@options</i>);&quot;</dt> 
<dd> <p>Process the options given explicitly in <i>@options</i><i></i>.</p> </dd> 
<dt>&quot;AtBeginDocument(<i>@stuff</i>); &quot;</dt> 
<dd> <p>Arranges for <i>@stuff</i><i></i> to be carried out after the preamble, at the beginning of the document. <i></i><i>@stuff</i><i></i> should typically be macro-level stuff, but carried out for side effect; it should be tokens, tokens lists, strings (which will be tokenized), or &quot;<i>code</i>($gullet)&quot; which would yield tokens to be expanded.</p> <p>This operation is useful for style files loaded with &quot;--preload&quot; or document specific customization files (ie. ending with &quot;.latexml&quot;); normally the contents would be executed before LaTeX and other style files are loaded and thus can be overridden by them. By deferring the evaluation to begin-document time, these contents can override those style files. This is likely to only be meaningful for LaTeX documents.</p> </dd> 
<dt>AtEndDocument(<i>@stuff</i>)</dt> 
<dd>Arranges for <i>@stuff</i><i></i> to be carried out just before &quot;\\end{document}&quot;. These tokens can be used for side effect, or any content they generate will appear as the last children of the document.</dd>
</dl> <h3>Counters and IDs</h3>
<dl> 
<dt>&quot;NewCounter(<i>ctr</i>, <i>within</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Defines a new counter, like LaTeX's \newcounter, but extended. It defines a counter that can be used to generate reference numbers, and defines &quot;\the<i>ctr</i>&quot;, etc. It also defines an &quot;uncounter&quot; which can be used to generate ID's (xml:id) for unnumbered objects. <i>ctr</i> is the name of the counter. If defined, <i>within</i> is the name of another counter which, when incremented, will cause this counter to be reset. The options are</p> </dd>
</dl> <dl> 
<dt>&quot;idprefix=&gt;<i>string</i>&quot;</dt> 
<dd>Specifies a prefix to be used to generate ID's when using this counter</dd> 
<dt>&quot;nested&quot;</dt> 
<dd>Not sure that this is even sane.</dd>
</dl> 
<dl> 
<dt>&quot;$num = CounterValue($ctr);&quot;</dt> 
<dd> <p>Fetches the value associated with the counter $ctr.</p> </dd> 
<dt>&quot;$tokens = StepCounter($ctr);&quot;</dt> 
<dd> <p>Analog of &quot;\stepcounter&quot;, steps the counter and returns the expansion of &quot;\the$ctr&quot;. Usually you should use RefStepCounter($ctr) instead.</p> </dd> 
<dt>&quot;$keys = RefStepCounter($ctr);&quot;</dt> 
<dd> <p>Analog of &quot;\refstepcounter&quot;, steps the counter and returns a hash containing the keys &quot;refnum=&quot;$refnum, id=&gt;$id&gt;. This makes it suitable for use in a &quot;properties&quot; option to constructors. The &quot;id&quot; is generated in parallel with the reference number to assist debugging.</p> </dd> 
<dt>&quot;$keys = RefStepID($ctr);&quot;</dt> 
<dd> <p>Like to &quot;RefStepCounter&quot;, but only steps the &quot;uncounter&quot;, and returns only the id; This is useful for unnumbered cases of objects that normally get both a refnum and id.</p> </dd> 
<dt>&quot;ResetCounter($ctr);&quot;</dt> 
<dd> <p>Resets the counter $ctr to zero.</p> </dd> 
<dt>&quot;GenerateID($document,$node,$whatsit,$prefix);&quot;</dt> 
<dd> <p>Generates an ID for nodes during the construction phase, useful for cases where the counter based scheme is inappropriate. The calling pattern makes it appropriate for use in Tag, as in</p>  <pre>   Tag('ltx:para',afterClose=&gt;sub { GenerateID(@_,'p'); })
    </pre> <p>If $node doesn't already have an xml:id set, it computes an appropriate id by concatenating the xml:id of the closest ancestor with an id (if any), the prefix (if any) and a unique counter.</p> </dd>
</dl> <h3>Document Model</h3>
<p>Constructors define how TeX markup will generate XML fragments, but the Document Model is used to control exactly how those fragments are assembled.</p>
<dl> 
<dt>&quot;Tag(<i>tag</i>, <i>%properties</i>);&quot;</dt> 
<dd> <p>Declares properties of elements with the name <i>tag</i>. Note that &quot;Tag&quot; can set or add properties to any element from any binding file, unlike the properties set on control by &quot;DefPrimtive&quot;, &quot;DefConstructor&quot;, etc.. And, since the properties are recorded in the current Model, they are not subject to TeX grouping; once set, they remain in effect until changed or the end of the document.</p> <p>The <i>tag</i> can be specified in one of three forms:</p>  <pre>   prefix:name matches specific name in specific namespace
   prefix:*    matches any tag in the specific namespace;
   *           matches any tag in any namespace.
    </pre> <p>There are two kinds of properties:</p> </dd>
</dl> <dl> 
<dt>Scalar properties</dt> 
<dd>For scalar properties, only a single value is returned for a given element. When the property is looked up, each of the above forms is considered (the specific element name, the namespace, and all elements); the first defined value is returned. <p>The recognized scalar properties are:</p> </dd>
</dl> <dl> 
<dt>&quot;autoOpen=&gt;<i>boolean</i>&quot;</dt> 
<dd>Specifies whether <i>tag</i> can be automatically opened if needed to insert an element that can only be contained by <i>tag</i>. This property can help match the more SGML-like LaTeX to XML.</dd> 
<dt>&quot;autoClose=&gt;<i>boolean</i>&quot;</dt> 
<dd>Specifies whether this <i>tag</i> can be automatically closed if needed to close an ancestor node, or insert an element into an ancestor. This property can help match the more SGML-like LaTeX to XML.</dd>
</dl> 
<dl> 
<dt>Code properties</dt> 
<dd>These properties provide a bit of code to be run at the times of certain events associated with an element. <i>All</i> the code bits that match a given element will be run, and since they can be added by any binding file, and be specified in a random orders, a little bit of extra control is desirable. <p>Firstly, any <i>early</i> codes are run (eg &quot;afterOpen:early&quot;), then any normal codes (without modifier) are run, and finally any <i>late</i> codes are run (eg. &quot;afterOpen:late&quot;).</p> <p>Within <i>each</i> of those groups, the codes assigned for an element's specific name are run first, then those assigned for its package and finally the generic one (&quot;*&quot;); that is, the most specific codes are run first.</p> <p>When code properties are accumulated by &quot;Tag&quot; for normal or late events, the code is appended to the end of the current list (if there were any previous codes added); for early event, the code is prepended.</p> <p>The recognized code properties are:</p> </dd>
</dl> <dl> 
<dt>&quot;afterOpen=&gt;<i>code</i>($document,$box)&quot;</dt> 
<dd>Provides <i>code</i> to be run whenever a node with this <i>tag</i> is opened. It is called with the document being constructed, and the initiating digested object as arguments. It is called after the node has been created, and after any initial attributes due to the constructor (passed to openElement) are added. <p>&quot;afterOpen:early&quot; or &quot;afterOpen:late&quot; can be used in place of &quot;afterOpen&quot;; these will be run as a group before, or after (respectively) the unmodified blocks.</p> </dd> 
<dt>&quot;afterClose=&gt;<i>code</i>($document,$box)&quot;</dt> 
<dd>Provides <i>code</i> to be run whenever a node with this <i>tag</i> is closed. It is called with the document being constructed, and the initiating digested object as arguments. <p>&quot;afterClose:early&quot; or &quot;afterClose:late&quot; can be used in place of &quot;afterClose&quot;; these will be run as a group bfore, or after (respectively) the unmodified blocks.</p> </dd>
</dl>  
<dl> 
<dt>&quot;RelaxNGSchema(<i>schemaname</i>);&quot;</dt> 
<dd> <p>Specifies the schema to use for determining document model. You can leave off the extension; it will look for &quot;<i>schemaname</i>.rng&quot; (and maybe eventually, &quot;.rnc&quot; if that is ever implemented).</p> </dd> 
<dt>&quot;RegisterNamespace(<i>prefix</i>, <i>URL</i>);&quot;</dt> 
<dd> <p>Declares the <i>prefix</i> to be associated with the given <i>URL</i>. These prefixes may be used in ltxml files, particularly for constructors, xpath expressions, etc. They are not necessarily the same as the prefixes that will be used in the generated document Use the prefix &quot;#default&quot; for the default, non-prefixed, namespace. (See RegisterDocumentNamespace, as well as DocType or RelaxNGSchema).</p> </dd> 
<dt>&quot;RegisterDocumentNamespace(<i>prefix</i>, <i>URL</i>);&quot;</dt> 
<dd> <p>Declares the <i>prefix</i> to be associated with the given <i>URL</i> used within the generated XML. They are not necessarily the same as the prefixes used in code (RegisterNamespace). This function is less rarely needed, as the namespace declarations are generally obtained from the DTD or Schema themselves Use the prefix &quot;#default&quot; for the default, non-prefixed, namespace. (See DocType or RelaxNGSchema).</p> </dd> 
<dt>&quot;DocType(<i>rootelement</i>, <i>publicid</i>, <i>systemid</i>, <i>%namespaces</i>);&quot;</dt> 
<dd> <p>Declares the expected <i>rootelement</i>, the public and system ID's of the document type to be used in the final document. The hash <i>%namespaces</i><i></i> specifies the namespaces prefixes that are expected to be found in the DTD, along with each associated namespace URI. Use the prefix &quot;#default&quot; for the default namespace (ie. the namespace of non-prefixed elements in the DTD).</p> <p>The prefixes defined for the DTD may be different from the prefixes used in implementation CODE (eg. in ltxml files; see RegisterNamespace). The generated document will use the namespaces and prefixes defined for the DTD.</p> </dd>
</dl> <h3>Document Rewriting</h3>
<p>During document construction, as each node gets closed, the text content gets simplfied. We'll call it <i>applying ligatures</i>, for lack of a better name.</p>
<dl> 
<dt>&quot;DefLigature(<i>regexp</i>, <i>%options</i>);&quot;</dt> 
<dd> <p>Apply the regular expression (given as a string: &quot;/fa/fa/&quot; since it will be converted internally to a true regexp), to the text content. The only option is &quot;fontTest=&gt;<i>code</i>($font)&quot;; if given, then the substitution is applied only when &quot;fontTest&quot; returns true.</p> <p>Predefined Ligatures combine sequences of &quot;.&quot; or single-quotes into appropriate Unicode characters.</p> </dd> 
<dt>&quot;DefMathLigature(<i>$string</i>&quot;=&quot;&quot;<i>$replacment</i><i></i>,<i></i><i>%options</i><i></i>);&gt;</dt> 
<dd> <p>A Math Ligature typically combines a sequence of math tokens (XMTok) into a single one. A simple example is</p>  <pre>   DefMathLigature(&quot;:=&quot; =&gt; &quot;:=&quot;, role =&gt; 'RELOP', meaning =&gt; 'assign');
    </pre> <p>replaces the two tokens for colon and equals by a token representing assignment. The options are those characterising an XMTok, namely: &quot;role&quot;, &quot;meaning&quot; and &quot;name&quot;.</p> <p>For more complex cases (recognizing numbers, for example), you may supply a function &quot;matcher=&quot;CODE($document,$node)&gt;, which is passed the current document and the last math node in the sequence. It should examine $node and any preceding nodes (using &quot;previousSibling&quot;) and return a list of &quot;($n,$string,%attributes)&quot; to replace the $n nodes by a new one with text content being $string content and the given attributes. If no replacement is called for, CODE should return undef.</p> </dd>
</dl>
<p>After document construction, various rewriting and augmenting of the document can take place.</p>
<dl> 
<dt>&quot;DefRewrite(<i>%specification</i>);&quot;</dt> 
 
<dt>&quot;DefMathRewrite(<i>%specification</i>);&quot;</dt> 
<dd> <p>These two declarations define document rewrite rules that are applied to the document tree after it has been constructed, but before math parsing, or any other postprocessing, is done. The <i>%specification</i><i></i> consists of a sequence of key/value pairs with the initial specs successively narrowing the selection of document nodes, and the remaining specs indicating how to modify or replace the selected nodes.</p> <p>The following select portions of the document:</p> </dd>
</dl> <dl> 
<dt>&quot;label=&gt;<i>label</i>&quot;</dt> 
<dd>Selects the part of the document with label=$label</dd> 
<dt>&quot;scope=&gt;<i>scope</i>&quot;</dt> 
<dd>The <i>scope</i> could be &quot;label:foo&quot; or &quot;section:1.2.3&quot; or something similar. These select a subtree labelled 'foo', or a section with reference number &quot;1.2.3&quot;</dd> 
<dt>&quot;xpath=&gt;<i>xpath</i>&quot;</dt> 
<dd>Select those nodes matching an explicit xpath expression.</dd> 
<dt>&quot;match=&gt;<i>tex</i>&quot;</dt> 
<dd>Selects nodes that look like what the processing of <i>tex</i> would produce.</dd> 
<dt>&quot;regexp=&gt;<i>regexp</i>&quot;</dt> 
<dd>Selects text nodes that match the regular expression.</dd>
</dl> <p>The following act upon the selected node:</p>
<dl> 
<dt>&quot;attributes=&gt;<i>hashref</i>&quot;</dt> 
<dd>Adds the attributes given in the hash reference to the node.</dd> 
<dt>&quot;replace=&gt;<i>replacement</i>&quot;</dt> 
<dd>Interprets <i>replacement</i> as TeX code to generate nodes that will replace the selected nodes.</dd>
</dl>  <h3>Mid-Level support</h3>
<dl> 
<dt>&quot;$tokens = Expand($tokens);&quot;</dt> 
<dd> <p>Expands the given $tokens according to current definitions.</p> </dd> 
<dt>&quot;$boxes = Digest($tokens);&quot;</dt> 
<dd> <p>Processes and digestes the $tokens. Any arguments needed by control sequences in $tokens must be contained within the $tokens itself.</p> </dd> 
<dt>&quot;@tokens = Invocation($cs,@args);&quot;</dt> 
<dd> <p>Constructs a sequence of tokens that would invoke the token $cs on the arguments.</p> </dd> 
<dt>&quot;RawTeX('... tex code ...');&quot;</dt> 
<dd> <p>RawTeX is a convenience function for including chunks of raw TeX (or LaTeX) code in a Package implementation. It is useful for copying portions of the normal implementation that can be handled simply using macros and primitives.</p> </dd> 
<dt>&quot;Let($token1,$token2);&quot;</dt> 
<dd> <p>Gives $token1 the same `meaning' (definition) as $token2; like TeX's \let.</p> </dd> 
<dt>&quot;StartSemiVerbatim(); ... ; EndSemiVerbatim();&quot;</dt> 
<dd>Disable disable most TeX catcodes.</dd> 
<dt>&quot;$tokens = Tokenize($string);&quot;</dt> 
<dd>Tokenizes the $string using the standard catcodes, returning a LaTeXML::Core::Tokens.</dd> 
<dt>&quot;$tokens = TokenizeInternal($string);&quot;</dt> 
<dd>Tokenizes the $string according to the internal cattable (where @ is a letter), returning a LaTeXML::Core::Tokens.</dd>
</dl> <h3>Argument Readers</h3>
<dl> 
<dt>&quot;ReadParameters($gullet,$spec);&quot;</dt> 
<dd> <p>Reads from $gullet the tokens corresponding to $spec (a Parameters object).</p> </dd> 
<dt>&quot;DefParameterType(<i>type</i>, <i>code</i>($gullet,@values), <i>%options</i>);&quot;</dt> 
<dd> <p>Defines a new Parameter type, <i>type</i>, with <i>code</i> for its reader.</p> <p>Options are:</p> </dd>
</dl> <dl> 
<dt>&quot;reversion=&gt;<i>code</i>($arg,@values);&quot;</dt> 
<dd>This <i>code</i> is responsible for converting a previously parsed argument back into a sequence of Token's.</dd> 
<dt>&quot;optional=&gt;<i>boolean</i>&quot;</dt> 
<dd>whether it is an error if no matching input is found.</dd> 
<dt>&quot;novalue=&gt;<i>boolean</i>&quot;</dt> 
<dd>whether the value returned should contribute to argument lists, or simply be passed over.</dd> 
<dt>&quot;semiverbatim=&gt;<i>boolean</i>&quot;</dt> 
<dd>whether the catcode table should be modified before reading tokens.</dd>
</dl> 
<dl> 
<dt>&quot;&lt;DefColumnType(<i>proto</i>, <i>expansion</i>);&quot;</dt> 
<dd> <p>Defines a new column type for tabular and arrays. <i>proto</i> is the prototype for the pattern, analogous to the pattern used for other definitions, except that macro being defined is a single character. The <i>expansion</i> is a string specifying what it should expand into, typically more verbose column specification.</p> </dd>
</dl> <h3>Access to State</h3>
<dl> 
<dt>&quot;$value = LookupValue($name);&quot;</dt> 
<dd> <p>Lookup the current value associated with the the string $name.</p> </dd> 
<dt>&quot;AssignValue($name,$value,$scope);&quot;</dt> 
<dd> <p>Assign $value to be associated with the the string $name, according to the given scoping rule.</p> <p>Values are also used to specify most configuration parameters (which can therefore also be scoped). The recognized configuration parameters are:</p>  <pre> STRICT            : whether errors (eg. undefined macros)
                     are fatal.
 INCLUDE_COMMENTS  : whether to preserve comments in the
                     source, and to add occasional line
                     number comments. (Default true).
 PRESERVE_NEWLINES : whether newlines in the source should
                     be preserved (not 100% TeX-like).
                     By default this is true.
 SEARCHPATHS       : a list of directories to search for
                     sources, implementations, etc.
    </pre> </dd> 
<dt>&quot;PushValue($name,@values);&quot;</dt> 
<dd> <p>This function, along with the next three are like &quot;AssignValue&quot;, but maintain a global list of values. &quot;PushValue&quot; pushes the provided values onto the end of a list. The data stored for $name is global and must be a LIST reference; it is created if needed.</p> </dd> 
<dt>&quot;UnshiftValue($name,@values);&quot;</dt> 
<dd> <p>Similar to &quot;PushValue&quot;, but pushes a value onto the front of the list. The data stored for $name is global and must be a LIST reference; it is created if needed.</p> </dd> 
<dt>&quot;PopValue($name);&quot;</dt> 
<dd> <p>Removes and returns the value on the end of the list named by $name. The data stored for $name is global and must be a LIST reference. Returns &quot;undef&quot; if there is no data in the list.</p> </dd> 
<dt>&quot;ShiftValue($name);&quot;</dt> 
<dd> <p>Removes and returns the first value in the list named by $name. The data stored for $name is global and must be a LIST reference. Returns &quot;undef&quot; if there is no data in the list.</p> </dd> 
<dt>&quot;LookupMapping($name,$key);&quot;</dt> 
<dd> <p>This function maintains a hash association named by $name. It returns the value associated with $key within that mapping. The data stored for $name is global and must be a HASH reference. Returns &quot;undef&quot; if there is no data associated with $key in the mapping, or the mapping is not (yet) defined.</p> </dd> 
<dt>&quot;AssignMapping($name,$key,$value);&quot;</dt> 
<dd> <p>This function associates $value with $key within the mapping named by $name. The data stored for $name is global and must be a HASH reference; it is created if needed.</p> </dd> 
<dt>&quot;$value = LookupCatcode($char);&quot;</dt> 
<dd> <p>Lookup the current catcode associated with the the character $char.</p> </dd> 
<dt>&quot;AssignCatcode($char,$catcode,$scope);&quot;</dt> 
<dd> <p>Set $char to have the given $catcode, with the assignment made according to the given scoping rule.</p> <p>This method is also used to specify whether a given character is active in math mode, by using &quot;math:$char&quot; for the character, and using a value of 1 to specify that it is active.</p> </dd> 
<dt>&quot;$meaning = LookupMeaning($token);&quot;</dt> 
<dd> <p>Looks up the current meaning of the given $token which may be a Definition, another token, or the token itself if it has not otherwise been defined.</p> </dd> 
<dt>&quot;$defn = LookupDefinition($token);&quot;</dt> 
<dd> <p>Looks up the current definition, if any, of the $token.</p> </dd> 
<dt>&quot;InstallDefinition($defn);&quot;</dt> 
<dd> <p>Install the Definition $defn into $STATE under its control sequence.</p> </dd> 
<dt>&quot;XEquals($token1,$token2)&quot;</dt> 
<dd>Tests whether the two tokens are equal in the sense that they are either equal tokens, or if defined, have the same definition.</dd>
</dl> <h3>Fonts</h3>
<dl> 
<dt>&quot;MergeFont(<i>%fontspec</i>); &quot;</dt> 
<dd> <p>Set the current font by merging the font style attributes with the current font. The <i>%fontspec</i><i></i> specifies the properties of the desired font. Likely values include (the values aren't required to be in this set):</p>  <pre> family : serif, sansserif, typewriter, caligraphic,
          fraktur, script
 series : medium, bold
 shape  : upright, italic, slanted, smallcaps
 size   : tiny, footnote, small, normal, large,
          Large, LARGE, huge, Huge
 color  : any color, default is Black
    </pre> <p>Some families will only be used in math. This function returns nothing so it can be easily used in beforeDigest, afterDigest.</p> </dd> 
<dt>&quot;DeclareFontMap($name,$map,%options);&quot;</dt> 
<dd>Declares a font map for the encoding $name. The map $map is an array of 128 or 256 entries, each element is either a unicode string for the representation of that codepoint, or undef if that codepoint is not supported by this encoding. The only option currently is &quot;family&quot; used because some fonts (notably cmr!) have different glyphs in some font families, such as &quot;family=&quot;'typewriter'&gt;.</dd> 
<dt>&quot;FontDecode($code,$encoding,$implicit);&quot;</dt> 
<dd>Returns the unicode string representing the given codepoint $code (an integer) in the given font encoding $encoding. If $encoding is undefined, the usual case, the current font encoding and font family is used for the lookup. Explicit decoding is used when &quot;\\char&quot; or similar are invoked ($implicit is false), and the codepoint must be represented in the fontmap, otherwise undef is returned. Implicit decoding (ie. $implicit is true) occurs within the Stomach when a Token's content is being digested and converted to a Box; in that case only the lower 128 codepoints are converted; all codepoints above 128 are assumed to already be Unicode. <p>The font map for $encoding is automatically loaded if it has not already been loaded.</p> </dd> 
<dt>&quot;FontDecodeString($string,$encoding,$implicit);&quot;</dt> 
<dd>Returns the unicode string resulting from decoding the individual characters in $string according to FontDecode, above.</dd> 
<dt>&quot;LoadFontMap($encoding);&quot;</dt> 
<dd>Finds and loads the font map for the encoding named $encoding, if it hasn't been loaded before. It looks for &quot;encoding.fontmap.ltxml&quot;, which would typically define the font map using &quot;DeclareFontMap&quot;, possibly including extra maps for families like &quot;typewriter&quot;.</dd>
</dl> <h3>Color</h3>
<dl> 
<dt>&quot;$color=LookupColor($name);&quot;</dt> 
<dd>Lookup the color object associated with $name.</dd> 
<dt>&quot;DefColor($name,$color,$scope);&quot;</dt> 
<dd>Associates the $name with the given $color (a color object), with the given scoping.</dd> 
<dt>&quot;DefColorModel($model,$coremodel,$tocore,$fromcore);&quot;</dt> 
<dd>Defines a color model $model that is derived from the core color model $coremodel. The two functions $tocore and $fromcore convert a color object in that model to the core model, or from the core model to the derived model. Core models are rgb, cmy, cmyk, hsb and gray.</dd>
</dl> <h3>Low-level Functions</h3>
<dl> 
<dt>&quot;CleanID($id);&quot;</dt> 
<dd> <p>Cleans an $id of disallowed characters, trimming space.</p> </dd> 
<dt>&quot;CleanLabel($label,$prefix);&quot;</dt> 
<dd> <p>Cleans a $label of disallowed characters, trimming space. The prefix $prefix is prepended (or &quot;LABEL&quot;, if none given).</p> </dd> 
<dt>&quot;CleanIndexKey($key);&quot;</dt> 
<dd> <p>Cleans an index key, so it can be used as an ID.</p> </dd> 
<dt>&quot;CleanBibKey($key);&quot;</dt> 
<dd>Cleans a bibliographic citation key, so it can be used as an ID.</dd> 
<dt>&quot;CleanURL($url);&quot;</dt> 
<dd> <p>Cleans a url.</p> </dd> 
<dt>&quot;UTF($code);&quot;</dt> 
<dd> <p>Generates a UTF character, handy for the the 8 bit characters. For example, UTF(0xA0) generates the non-breaking space.</p> </dd> 
<dt>&quot;@tokens = roman($number);&quot;</dt> 
<dd> <p>Formats the $number in (lowercase) roman numerals, returning a list of the tokens.</p> </dd> 
<dt>&quot;@tokens = Roman($number);&quot;</dt> 
<dd> <p>Formats the $number in (uppercase) roman numerals, returning a list of the tokens.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>See also LaTeXML::Global, LaTeXML::Common::Object, LaTeXML::Common::Error, LaTeXML::Core::Token, LaTeXML::Core::Tokens, LaTeXML::Core::Box, LaTeXML::Core::List, LaTeXML::Common::Number, LaTeXML::Common::Float, LaTeXML::Common::Dimension, LaTeXML::Common::Glue, LaTeXML::Core::MuDimension, LaTeXML::Core::MuGlue, LaTeXML::Core::Pair, LaTeXML::Core::PairList, LaTeXML::Common::Color, LaTeXML::Core::Alignment, LaTeXML::Common::XML, LaTeXML::Util::Radix.</p> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
