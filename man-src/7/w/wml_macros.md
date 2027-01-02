---
title: "wml_macros(7)"
name: "wml_macros"
section: "7"
letter: "w"
url: "/docs/linux/man/7-wml_macros/"
description: "WML Macros – Writing powerful WML macros"
---

<p>WML Macros – Writing powerful WML macros</p> <h2>DESCRIPTION</h2>
<p>This tutorial is a guide for writing macros in WML. It should help beginners to write their first templates, but also give useful hints to write tricky macros. To take best benefit of this document, it is highly recommended to read documentation of individual passes first.</p>
<p>Following examples are compiled with</p>

<pre>  wml -q -p123 test.wml
</pre>
<p>Most of them could be passed through <i>mp4h</i> only, but the line below is more generic.</p> <h2>INTRODUCTION</h2> <h3>Definitions</h3>
<p>These definitions are those used in this document, they may differ from those of the W3C because i do not want to enter into deep details.</p>
<ul> <li>A <i>tag</i> is a portion of text enclosed between bracket angles, like  <pre>     &lt;a&gt;
     &lt;/table&gt;
     &lt;!-- hey this is a comment --&gt;
     &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
    </pre> </li> <li>A <i>start</i> tag is a tag which begins an <i>element</i> (see below). It consists of a left angle bracket, followed by the element name, optional <i>attributes</i> (see below), and a right angle bracket. All these are start tags:  <pre>     &lt;a href=&quot;#name&quot;&gt;
     &lt;td&gt;
     &lt;meta name=&quot;generator&quot; content=&quot;vi&quot;&gt;
    </pre> </li> <li>An <i>end</i> tag is a tag which ends an <i>element</i> (see below). It consists of a left angle bracket, a slash, the element name, and a right angle bracket, like in  <pre>     &lt;/table&gt;
     &lt;/a&gt;
    </pre> <p>This tag cannot contain attributes.</p> </li> <li>An <i>element</i> is an elementary unit of the document. It mainly consists of pair of start and end tags, like in  <pre>     &lt;a href=&quot;#name&quot;&gt;Click here&lt;/a&gt;
    </pre> </li> <li>The <i>body</i> of an element is the portion of text contained between the start and the end tags. In the example above, there is one element, which name is &quot;a&quot;, and its body is &quot;&quot;Click here&quot;&quot;.</li> <li><i>Attributes</i> are parameters to make elements more flexible. They must be put in the start tag. An element may have any number of attributes, which are separated by one or more spaces, tabulations or newlines. Each element may define which attributes are mandatory and which are optional.  <pre>     &lt;img src=&quot;logo.png&quot; alt=&quot;Logo&quot;
          title=&quot;Our nice and beautiful logo&quot;&gt;
    </pre> <p>The &quot;img&quot; element has 3 attributes</p> </li> <li>A <i>simple tag</i> is an element without end tag.</li> <li>A <i>complex tag</i> is an element with start and end tags.</li>
</ul> <h3>First contact</h3>
<p>Basically all macro definitions are performed with the &quot;&lt;define-tag&gt;&quot;. Here is a trivial example:</p>
<p>Input:</p>

<pre>  1| &lt;define-tag foo&gt;
  2| bar
  3| &lt;/define-tag&gt;
  4| &lt;FOO&gt;
</pre>
<p>Output:</p>

<pre>  1|
  2|
  3| bar
  4|
</pre>
<p>Whereas trivial this example shows some interesting points:</p>
<ul> <li>Newlines are preserved, there is the same number of lines on input and output, but we will discuss about whitespaces in detail below.</li> <li>Tag names are case insensitive.</li>
</ul> <h3>About Simple Tags</h3>
<p>In HTML simple tags are an element without end tag, e.g.</p>

<pre>    &lt;br&gt;
</pre>
<p>But XML specifies that simple tags must be written with one of these 2 forms:</p>

<pre>    &lt;br&gt;&lt;/br&gt;
    &lt;br/&gt;
</pre>
<p>i.e. either as a complex tag, without body, or by adding a trailing slash to the start tag. The first one will not work with WML, and also may confuse HTML browsers, and so should be avoided. You have to choose to write this trailing slash or not, WML works with both forms.</p>
<p>In this document, i will now always write simple tags with this trailing slash, to conform to the new XHTML standard. This is my preferred writing of input text, but one may still continue without this trailing slash. You decide to which syntax you want to conform to.</p>
<p>On the other hand, HTML browsers may be confused by XHTML syntax, so output text does not contain this trailing slash. This seems contradictory, but with this approach our input files are ready to be processed by future XML tools, and we only have to run WML with adequate flags to produce XHTML compliant pages.</p> <h2>DEFINING NEW TAGS</h2>
<p>Each time a known element is found in input text, it is removed and its replacement text is put here. After that, this replacement text is scanned in case it contains other macros.</p>
<p>All user macros are defined with the &quot;define-tag&quot; element. Its first attribute is the macro name which is defined, and its body function is the replacement text which is inserted in lieu of this macro.</p>
<p>Let us begin with a simple example:</p>
<p>Input:</p>

<pre>  1| &lt;define-tag homepage&gt;https://thewml.github.io/&lt;/define-tag&gt;
  2| &lt;homepage/&gt;
</pre>
<p>Output:</p>

<pre>  1|
  2| https://thewml.github.io/
</pre>
<p>Defining a complex tag is no more difficult, just add an &quot;endtag=required&quot; attribute.</p>
<p>Input:</p>

<pre>  1| &lt;define-tag foo endtag=required&gt;bar&lt;/define-tag&gt;
  2| &lt;foo&gt;baz&lt;/foo&gt;
</pre>
<p>Output:</p>

<pre>  1|
  2| bar
</pre> <h3>Special Text</h3>
<p>Some strings have a special meaning when found in replacement text, to allow full customization of macros:</p>
<dl> 
<dt>%0 %1 ...</dt> 
<dd>Attributes: %0 is the first attribute, %1 the second, and so on.</dd> 
<dt>%name</dt> 
<dd>Macro name</dd> 
<dt>%attributes</dt> 
<dd>Space-separated list of all attributes</dd> 
<dt>%body</dt> 
<dd>Macro body (for complex tags only)</dd> 
<dt>%#</dt> 
<dd>Number of arguments</dd> 
<dt>%%</dt> 
<dd>A percent sign</dd>
</dl>
<p>Input:</p>

<pre>  1| &lt;define-tag foo endtag=required&gt;
  2| Macro name:          %name
  3| Number of arguments: %#
  4| First argument:      %0
  5| Second argument:     %1
  6| All arguments:       %attributes
  7| Body macro:          %body
  8| &lt;/define-tag&gt;
  9| &lt;foo Here are attributes&gt;
 10| And the body
 11| goes here.
 12| &lt;/foo&gt;
</pre>
<p>Output:</p>

<pre>  1|
  2|
  3| Macro name:          foo
  4| Number of arguments: 3
  5| First argument:      Here
  6| Second argument:     are
  7| All arguments:       Here are attributes
  8| Body macro:
  9| And the body
 10| goes here.
 11|
 12|
</pre>
<p>These special strings may also be altered by modifiers, which are a set of letters (one or more) put after the percent sign. These modifiers, and their actions, are:</p>
<dl> 
<dt>U (Unexpanded)</dt> 
<dd>Text is replaced, but not expanded (see section about expansion for details).</dd> 
<dt>A (Array)</dt> 
<dd>Lists are separated by newlines instead of spaces. This modifier makes sense with %attributes only. <p>Input:</p>  <pre>  1| &lt;define-tag foo endtag=required&gt;
  2| First argument:      %A0
  3| All arguments:       %Aattributes
  4| Body macro:          %Abody
  5| &lt;/define-tag&gt;
  6| &lt;foo Here are attributes&gt;
  7| And the body
  8| goes here.
  9| &lt;/foo&gt;
    </pre> <p>Output:</p>  <pre>  1|
  2|
  3| First argument:      Here
  4| All arguments:       Here
  5| are
  6| attributes
  7| Body macro:
  8| And the body
  9| goes here.
 10|
 11|
    </pre> </dd>
</dl>
<p>Note that these sequences are replaced when macro is read, after what replacement text is scanned again. This is very important, because you should never write constructs like</p>

<pre>   &lt;if &lt;get-var foo /&gt; %body /&gt;
</pre>
<p>Indded, %body is replaced <i>before</i> &quot;&lt;if&gt;&quot; element is scanned, which may cause unpredictable results. A better solution is</p>

<pre>   &lt;if &lt;get-var foo /&gt; &quot;%body&quot; /&gt;
</pre>
<p>but it will cause trouble when %body contains double quotes. For this reason, you should never use &quot;&lt;if&gt;&quot; (and derivatives) tests when one of its arguments is a special sequence. Use instead</p>

<pre>   &lt;when &lt;get-var foo /&gt;&gt;
   %body
   &lt;/when&gt;
</pre> <h2>WHITESPACES</h2>
<p>Previous examples show that expansion prints lots of unused newlines. There are some techniques to remove them. The first one is with pass 1, by putting a backslash at end of line, which will discard this end of line.</p>
<p>Input:</p>

<pre>  1| &lt;define-tag foo&gt;\
  2| bar\
  3| &lt;/define-tag&gt;\
  4| &lt;FOO/&gt;
</pre>
<p>Output:</p>

<pre>  1| bar
</pre>
<p>Another solution is to specify &quot;whitespace=delete&quot; when defining macros, e.g.</p>

<pre>  1| &lt;define-tag foo whitespace=delete&gt;
  2| bar
  3| &lt;/define-tag&gt;
  4| &lt;FOO/&gt;
</pre>
<p>Output:</p>

<pre>  1|
  1| bar
</pre>
<p>The first line is caused by newline after &quot;&lt;/define-tag&gt;&quot; which is not discarded.</p>
<p>When this attribute is used, all trailing and leading whitespaces are removed, and also newlines outside of angle brackets.</p> <h2>MACROS WITH ATTRIBUTES</h2>
<p>One nice feature of WML is its ability to deal with arbitrary attributes. There are many ways to define macros accepting attributes, we will discuss here the one used in all WML modules, and is so the standard way.</p>
<p>Attributes are stored in variables, because HTML syntax &quot;attribute=value&quot; is very closed to assignment to variables. In order to keep variables local, a mechanism of push/pop is used. Here is an example</p>
<p>Input:</p>

<pre>  1| &lt;define-tag href whitespace=delete&gt;
  2| &lt;preserve url /&gt;
  3| &lt;preserve name /&gt;
  4| &lt;set-var %attributes /&gt;
  5| &lt;if &lt;get-var name /&gt; &quot;&quot;
  6|   &lt;set-var name=&quot;&lt;tt&gt;&lt;get-var url /&gt;&lt;/tt&gt;&quot; /&gt; /&gt;
  7| &lt;a href=&quot;&lt;get-var url /&gt;&quot;&gt;&lt;get-var name /&gt;&lt;/a&gt;
  8| &lt;restore name /&gt;
  9| &lt;restore url /&gt;
 10| &lt;/define-tag&gt;
 11| &lt;href url=&quot;http://www.w3.org/&quot; /&gt;
</pre>
<p>Output:</p>

<pre>  1|
  2| &lt;a href=&quot;http://www.w3.org/&quot;&gt;&lt;tt&gt;http://www.w3.org/&lt;/tt&gt;&lt;/a&gt;
</pre>
<p>The &quot;&lt;preserve&gt;&quot; tag pushes the variable passed in argument in top of a stack and clears this variable. So this variable is non-null only when it has been assigned via &quot;&lt;set-var %attributes&gt;&quot;. The &quot;&lt;resstore&lt;gt&quot;&gt; tag pops the value at top of the stack and sets the variable passed in argument to this value.</p>
<p>In HTML some attributes are valid without value. This attribute may be detected with</p>
<p>Input:</p>

<pre>  1| #use wml::std::info
  2| &lt;define-tag head whitespace=delete&gt;
  3| &lt;preserve title&gt;
  4| &lt;preserve info&gt;
  5| &lt;set-var info=*&gt;
  6| &lt;set-var %attributes&gt;
  7| &lt;head*&gt;
  8| &lt;ifeq &quot;&lt;get-var info&gt;&quot; &quot;&quot; &lt;info style=meta&gt;&gt;
  9| &lt;if &quot;&lt;get-var title&gt;&quot; &quot;&lt;title*&gt;&lt;get-var title&gt;&lt;/title*&gt;&quot;&gt;
 10| &lt;/head*&gt;
 11| &lt;restore info&gt;
 12| &lt;restore title&gt;
 13| &lt;/define-tag&gt;
 14| &lt;head title=&quot;Test page 1&quot;&gt;
 15| &lt;head info title=&quot;Test page 2&quot;&gt;
</pre>
<p>Output: (only non-blank lines are printed)</p>

<pre>     &lt;head&gt;&lt;title&gt;Test page 1&lt;/title&gt;&lt;/head&gt;
     &lt;head&gt;
     &lt;nostrip&gt;&lt;meta name=&quot;Author&quot;    content=&quot;Denis Barbier, barbier@localhost&quot;&gt;
     &lt;meta name=&quot;Generator&quot; content=&quot;WML 2.32.0 (31-Oct-2020)&quot;&gt;
     &lt;meta name=&quot;Modified&quot;  content=&quot;2000-05-09 23:57:31&quot;&gt;
     &lt;/nostrip&gt;
     &lt;title&gt;Test page 2&lt;/title&gt;&lt;/head&gt;
</pre> <h2>QUOTING AND GROUPING</h2>
<p>In HTML it is possible to specify attributes containing several words, by quoting them with single or double quotes. WML knows only double quotes.</p>

<pre>  1| &lt;define-tag foo&gt;\
  2| Number of arguments: %#
  3| First argument:      %0
  4| &lt;/define-tag&gt;\
  5| &lt;foo Here are attributes /&gt;\
  6| &lt;foo &quot;Here are&quot; attributes /&gt;\
</pre>
<p>Output:</p>

<pre>  1| Number of arguments: 3
  2| First argument:      Here
  3| Number of arguments: 2
  4| First argument:      Here are
</pre> <h2>EXPANSION</h2>
<p>In this section, all examples are processed with the command line</p>

<pre>   wml -W2,-dat -q -p123
</pre>
<p>and all output lines beginning with &quot;trace&quot; are generated by these debug flags.</p>
<p>This section is harder to understand, but one can work with WML without understanding it, because these notions are required in rare cases (mostly when writing macros for WML tutorials).</p>
<p>By default, macros are expanded when tags are scanned.</p>
<p>Input:</p>

<pre>  1| &lt;define-tag foo&gt;%attributes&lt;/define-tag&gt;\
  2| &lt;define-tag bar&gt;baz&lt;/define-tag&gt;\
  3| &lt;foo name=&quot;&lt;bar/&gt;&quot; /&gt;
</pre>
<p>Output:</p>

<pre>  1| trace: -1- &lt;define-tag foo&gt;
  2| trace: -1- &lt;define-tag bar&gt;
  3| trace: -2- &lt;bar&gt;
  4| trace: -1- &lt;foo name=baz&gt;
  5| name=baz
</pre>
<p>We see that the &quot;&lt;bar&gt;&quot; macro is processed first (digit between hyphens represent enesting level), and then &quot;&lt;foo&gt;&quot;. Indeed WML finds the &quot;foo&quot; name. As this is a macro name, attributes are searched for. When scanning attributes, it finds the &quot;&lt;bar&gt;&quot;. As this macro has no attribute, it is now replaced by its replacement text, after that scanning of &quot;&lt;foo&gt;&quot; attributes is finished.</p>
<p>Consider now</p>
<p>Input:</p>

<pre>  1| &lt;define-tag foo attributes=verbatim&gt;%attributes&lt;/define-tag&gt;\
  2| &lt;define-tag bar&gt;baz&lt;/define-tag&gt;\
  3| &lt;foo name=&quot;&lt;bar/&gt;&quot; /&gt;
</pre>
<p>Output:</p>

<pre>  1| trace: -1- &lt;define-tag foo&gt;
  2| trace: -1- &lt;define-tag bar&gt;
  3| trace: -2- &lt;bar&gt;
  4| trace: -1- &lt;foo name=&lt;bar&gt;&gt;
  5| trace: -1- &lt;bar&gt;
  6| name=baz
</pre>
<p>The &quot;attributes=verbatim&quot; attribute tells WML that when scanning this macro attributes, no expansion is performed. So the four first lines are now easy to understand. But after &quot;&lt;foo&gt;&quot; is expanded into</p>

<pre>   name=&lt;bar&gt;
</pre>
<p>this text is scanned again and &quot;&lt;bar&gt;&quot; is expanded in turn.</p>
<p>The solution to forbid this expansion is to use the &quot;U&quot; modifier, explained in section <b>Special Text</b>.</p>
<p>Input:</p>

<pre>  1| &lt;define-tag foo attributes=verbatim&gt;%Uattributes&lt;/define-tag&gt;\
  2| &lt;define-tag bar&gt;baz&lt;/define-tag&gt;\
  3| &lt;foo name=&quot;&lt;bar/&gt;&quot; /&gt;
</pre>
<p>Output:</p>

<pre>  1| trace: -1- &lt;define-tag foo&gt;
  2| trace: -1- &lt;define-tag bar&gt;
  3| trace: -2- &lt;bar&gt;
  4| trace: -1- &lt;foo name=&lt;bar&gt;&gt;
  5| name=&lt;bar&gt;
</pre> <h2>MIXING MP4H AND EPERL</h2>
<p>After these preliminaries it is time to see how to mix <i>mp4h</i> and <i>ePerl</i>. The following section is a bit tricky, you may skip to section <b>How to use these macros</b> to quickly learn which changes are needed.</p> <h3>Nested ePerl macros do not work</h3>
<p>Consider this macro:</p>

<pre>   &lt;define-tag show-attr&gt;&lt;: print &quot;attrs:%attributes&quot;; :&gt;&lt;/define-tag&gt;
</pre>
<p>At first look, it behaves like</p>

<pre>   &lt;define-tag show-attr-ok&gt;attrs:%attributes&lt;/define-tag&gt;
</pre>
<p>But what happens when these macros are nested?</p>
<p>Input:</p>

<pre>  1| &lt;show-attr-ok &lt;show-attr-ok 0 /&gt; /&gt;
</pre>
<p>Output:</p>

<pre>  1| attrs:attrs:0
</pre>
<p>It works fine! On the other hand,</p>
<p>Input:</p>

<pre>  1| &lt;show-attr &lt;show-attr 0 /&gt; /&gt;
</pre>
<p>Output:</p>

<pre>  1| ePerl:Error: Perl parsing error (interpreter rc=255)
  2|
  3| ---- Contents of STDERR channel: ---------
  4| Backslash found where operator expected at /tmp/wml.1183.tmp1.wml line
  5| 10, near &quot;&quot;attrs:&lt;: print attrs:0; print &quot;\&quot;
  6|         (Missing operator before \?)
  7| syntax error at /tmp/wml.1183.tmp1.wml line 10, near &quot;&quot;attrs:&lt;: print
  8| attrs:0; print &quot;\&quot;
  9| Execution of /tmp/wml.1151.tmp1.wml aborted due to compilation errors.
 10| ------------------------------------------
 11| ** WML:Break: Error in Pass 3 (rc=74).
</pre>
<p>Huh, looks like something went wrong. Output after pass 2 is</p>

<pre>  1| &lt;: print &quot;attrs:&lt;: print attrs:0; :&gt;&quot;; :&gt;
</pre>
<p>And because ePerl commands cannot be nested, an error is reported (if you do not understand why we have this text after pass 2, reread previous section).</p>
<p>This example is simplistic, and a workaround is trivial (use &quot;&lt;show-attr-ok&gt;&quot; instead), but there are many cases where these problems are much more difficult to track. For instance if you nest macros defined in WML modules, you do not know whether they use ePerl code or not.</p> <h3>First try to solve this problem</h3>
<p>One problem is that ePerl commands cannot be nested, according to its documentation. So our first try is to count nested levels and print ePerl delimiters when in outer mode only.</p>
<p>Input:</p>

<pre>  1| &lt;set-var __perl:level=0 /&gt;\
  2| &lt;define-tag perl endtag=required whitespace=delete&gt;
  3| &lt;increment __perl:level /&gt;
  4| &lt;when &lt;eq &lt;get-var __perl:level /&gt; 1 /&gt;&gt;
  5| &lt;: %body :&gt;
  6| &lt;/when&gt;
  7| &lt;when &lt;neq &lt;get-var __perl:level /&gt; 1 /&gt;&gt;
  8| %body
  9| &lt;/when&gt;
 10| &lt;decrement __perl:level /&gt;
 11| &lt;/define-tag&gt;\
 12| &lt;define-tag add1 endtag=required&gt;\
 13| &lt;perl&gt;$a += 1; %body&lt;/perl&gt;\
 14| &lt;/define-tag&gt;\
 15| &lt;add1&gt;&lt;add1&gt;&lt;add1&gt;&lt;/add1&gt;&lt;/add1&gt;&lt;/add1&gt;
 16| &lt;:= $a :&gt;
</pre>
<p>Output:</p>

<pre>  1|
  2| 3
</pre>
<p>Another example (lines 1-11 are left unchanged)</p>
<p>Input:</p>

<pre> 12| &lt;define-tag remove-letter endtag=required whitespace=delete&gt;
 13| &lt;perl&gt;
 14|   $string = q|%body|; $string =~ s|%0||g; print $string;
 15| &lt;/perl&gt;
 16| &lt;/define-tag&gt;\
 17| &lt;remove-letter e&gt;Hello this is a test&lt;/remove-letter&gt;
</pre>
<p>Output:</p>

<pre>  1| Hllo this is a tst
</pre>
<p>With previous definitions, here is what happens when nesting &quot;&lt;remove-letter&gt;&quot; tags:</p>
<p>Input:</p>

<pre> 17| &lt;remove-letter s&gt;&lt;remove-letter e&gt;\
 18| Hello this is a test\
 19| &lt;/remove-letter&gt;&lt;/remove-letter&gt;
</pre>
<p>Output:</p>

<pre>  1| ePerl:Error: Perl parsing error (interpreter rc=255)
  2|
  3| ---- Contents of STDERR channel: ---------
  4| Bareword found where operator expected at /tmp/wml.1198.tmp1.wml
  5| line 10, near &quot;q|$string = q|Hello&quot;
  6| syntax error at /tmp/wml.1198.tmp1.wml line 10, near &quot;q|$string =
  7| q|Hello this &quot;syntax error at /tmp/wml.1198.tmp1.wml line 10, near &quot;;|&quot;
  8| Execution of /tmp/wml.1198.tmp1.wml aborted due to compilation errors.
  9| ------------------------------------------
 10| ** WML:Break: Error in Pass 3 (rc=74).
</pre>
<p>To understand why this error is reported, we run only the first two passes to see which input is sent to ePerl:</p>

<pre>    prompt$ wml -q -p12 qaz.wml
    &lt;: $string = q|$string = q|Hello this is a test|; $string =~ s|e||g;
    print $string;|; $string =~ s|s||g; print $string; :&gt;
</pre>
<p>As expected ePerl delimiters are only put around the whole sentence, and are not nested. But we can see this is not sufficient, because the %body directive was replaced by ePerl code, and not a string.</p>
<p>In one word, there will be trouble whenever special sequences (&quot;%&lt;digit&gt;&quot;, %body, %attributes, ...) appear within ePerl delimiters, because you can not ensure that replacement text does not contain ePerl commands too.</p> <h3>Macros defined by the wml::std::tags module</h3>
<p>The <i>wml::std::tags</i>(3) module provides a solution to deal with nested ePerl commands. Previous example may be written like this</p>
<p>Input:</p>

<pre>  1| #use wml::std::tags
  2|
  3| &lt;define-tag remove-letter endtag=required whitespace=delete&gt;
  4| &lt;perl&gt;
  5| &lt;perl:assign $string&gt;%body&lt;/perl:assign&gt;
  6| &lt;perl:assign $letter&gt;%0&lt;/perl:assign&gt;
  7| $string =~ s|$letter||g;
  8| &lt;perl:print: $string /&gt;
  9| &lt;/perl&gt;
 10| &lt;/define-tag&gt;\
 11| &lt;remove-letter s&gt;&lt;remove-letter e&gt;\
 12| Hello this is a test\
 13| &lt;/remove-letter&gt;&lt;/remove-letter&gt;
</pre>
<p>Output:</p>

<pre>      ...61 empty lines...
  62| Hllo thi i a tt
  63|
  64|
</pre>
<p>How this works is beyond the scope of this document, and we will focus on commands provided by the <i>wml::std::tags</i> module, and how to use them. In the list below, pseudo-perl commands show an equivalent form of these macros.</p>
<dl> 
<dt>&lt;perl:var /&gt;</dt> 
<dd>This macro expands to a Perl variable, which is different in all nested levels.  <pre>    $perl_var&lt;get-var __perl:level /&gt;
    </pre> </dd> 
<dt>&lt;perl:print&gt;string&lt;/perl:print&gt;</dt> 
<dd>This complex tag prints its body.  <pre>   print qq(string);
    </pre> </dd> 
<dt>&lt;perl:print: string /&gt;</dt> 
<dd>This simple tag prints its attributes.  <pre>   print string;
    </pre> </dd> 
<dt>&lt;perl:print:var /&gt;</dt> 
<dd>Prints the &quot;&lt;perl:var&gt;&quot; variable  <pre>  print $perl_var&lt;get-var __perl:level /&gt;;
    </pre> </dd> 
<dt>&lt;perl:assign $variable&gt;value&lt;/perl:assign&gt;</dt> 
<dd>Assign a Perl variable. If there is no attribute, value is assigned to &quot;&lt;perl:var&gt;&quot;.  <pre>   $variable = qq(value);
    </pre> </dd> 
<dt>&lt;perl:assign:sq $variable&gt;value&lt;/perl:assign&gt;</dt> 
<dd>Assign a Perl variable. If there is no attribute, value is assigned to &quot;&lt;perl:var&gt;&quot;.  <pre>   $variable = q(value);
    </pre> </dd>
</dl> <h3>How to use these macros</h3>
<p>Now that we know our problem has a solution, you are certainly impatient to learn how to proceed. There are two golden rules:</p>
<dl> 
<dt>1.</dt> 
<dd>Never write special sequences (&quot;%&lt;digit&gt;&quot;, %body, %attributes, ...) inside a Perl statement.</dd> 
<dt>2.</dt> 
<dd>Never use the Perl &quot;print&quot; statement, nor its derivatives.</dd>
</dl>
<p>First rule tells to replace</p>

<pre>  $var1 = qq|%body|;
  $var2 = q|%body|;
</pre>
<p>by</p>

<pre>  &lt;perl:assign $var1&gt;%body&lt;/perl:assign&gt;
  &lt;perl:assign:sq $var2&gt;%body&lt;/perl:assign:sq&gt;
</pre>
<p>and second rule</p>

<pre>  print $string;
  print &quot;&lt;img src=\&quot;$src\&quot; alt=\&quot;$alt\&quot;&gt;&quot;;
</pre>
<p>by</p>

<pre>  &lt;perl:print: $string&gt;
  &lt;perl:print&gt;&lt;img src=&quot;$src&quot; alt=&quot;$alt&quot;&gt;&lt;/perl:print&gt;
</pre> <h3>Examples</h3>
<p>Example 1: simplified version of &quot;wml::des::lowsrc&quot;</p>
<p>Non-nestable version:</p>

<pre>  &lt;define-tag lowsrc&gt;
  &lt;:
  {
      my $src = '%0';
      my $lowsrc = $src;
      $lowsrc =~ s|\.([^.]+)$|.lowsrc.$1|;
      system(&quot;convert -monochrome $src $lowsrc&quot;);
      print &quot;lowsrc=\&quot;$lowsrc\&quot;&quot;;
  }
  :&gt;
  &lt;/define-tag&gt;
</pre>
<p>Nestable version:</p>

<pre>  &lt;define-tag lowsrc&gt;
  &lt;perl&gt;
  {
      my $src;
      &lt;perl:assign:sq $src&gt;%0&lt;/perl:assign:sq&gt;
      my $lowsrc = $src;
      $lowsrc =~ s|\.([^.]+)$|.lowsrc.$1|;
      system(&quot;convert -monochrome $src $lowsrc&quot;);
      &lt;perl:print&gt; lowsrc=&quot;$lowsrc&quot;&lt;/perl:print&gt;
  }
  &lt;/perl&gt;
  &lt;/define-tag&gt;
</pre>
<p>The first change (assignment to $src) allows attribute to be an ePerl command, and second change (print result) allows this macro to appear inside ePerl commands. As you see, this is fairly straightforward, and you may look how WML modules are written.</p>
<p>In all previous examples and definitions, output was printed to standard output. But sometimes it is printed to filehandles. Here is how to proceed, with an example taken from &quot;wml::fmt::xtable&quot;.</p>
<p>Non-nestable version:</p>

<pre>  &lt;define-tag xtable endtag=required&gt;
  &lt;:
  {
      my $options = qq|%attributes|;
      my $tmpfile = &quot;&lt;get-var WML_TMPDIR&gt;/wml.table.$$.tmp&quot;;
      local (*FP);
      open(FP, &quot;&gt;$tmpfile&quot;);
      print FP &quot;&lt;&quot; . &quot;wwwtable $options&gt;\n&quot;;
      print FP &lt;&lt;'__XTABLE__EOT'
  %body
  __XTABLE__EOT
  ;
      print FP &quot;&lt;&quot; . &quot;/wwwtable&gt;\n&quot;;
      close(FP);
      open(FP, &quot;$WML_LOC_LIBDIR/exec/freetable -w $tmpfile|&quot;);
      local ($/) = undef;
      print &lt;FP&gt;;
      close(FP);
      unlink(&quot;$tmpfile&quot;);
  }
  :&gt;
  &lt;/define-tag&gt;
</pre>
<p>Nestable version:</p>

<pre>  &lt;set-var __xtable:level=0 /&gt;
  &lt;define-tag xtable endtag=required&gt;
  &lt;increment __xtable:level /&gt;
  &lt;perl filehandle=&quot;FH_XTABLE&quot;&gt;
  {
      my $tmpfile = &quot;&lt;get-var WML_TMPDIR /&gt;/wml.table.$$.tmp&quot;;
      my $options;
      &lt;perl:assign $options&gt;%attributes&lt;/perl:assign&gt;;
      &lt;when &lt;eq &lt;get-var __xtable:level /&gt; 1 /&gt;&gt;
      local *FH_XTABLE;
      open(FH_XTABLE, &quot;&gt;$tmpfile&quot;);
      &lt;/when&gt;
      &lt;perl:assign&gt;
      &lt;wwwtable $options&gt;
          %body
      &lt;/wwwtable&gt;
      &lt;/perl:assign&gt;
  &lt;/perl&gt;
  #   we cut here to change filehandle
  &lt;perl&gt;
      &lt;when &lt;eq &lt;get-var __xtable:level /&gt; 1 /&gt;&gt;
      print FH_XTABLE &lt;perl:var/&gt;;
      close(FH_XTABLE);
      open(FH_XTABLE_IN,
         &quot;&lt;get-var WML_LOC_LIBDIR /&gt;/exec/freetable -w $tmpfile |&quot;);
      local ($/) = undef;
      #  The asterisk below prevents expansion during pass 2 and is
      #  removed after this pass.
      &lt;perl:var/&gt; = &lt;*FH_XTABLE_IN&gt;;
      close(FH_XTABLE_IN);
      &lt;perl:print:var/&gt;
      unlink(&quot;$tmpfile&quot;);
      &lt;/when&gt;
  }
  &lt;/perl&gt;
  &lt;decrement __xtable:level /&gt;
  &lt;/define-tag&gt;
</pre>
<p>Filehandles are defined via attributes to the &quot;perl&quot; tag. All subsequent calls to &quot;&lt;perl:print&gt;&quot; are then printed to this filehandle.</p> <h2>AUTHOR</h2>
<pre> Denis Barbier
 barbier@engelschall.com
</pre>
