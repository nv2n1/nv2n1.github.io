---
title: "pud-man(7)"
name: "pud-man"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pud-man/"
description: "pud-man – A description of the Portable Unix Documentation Language for writing manual pages"
---

<p>pud-man – A description of the Portable Unix Documentation Language for writing manual pages</p> <h2>DESCRIPTION</h2><p>This document describes the Portable Unix Documentation (PUD) manual page mini-language. PUD-man is built on top of the macro interpreter zoem. A PUD document is generally well-structured, relatively free of formatting statements, compact to write and easily extendable. It can be converted to both troff and html, for viewing in terminals and browsers. High quality Postscript and plain text formats can be derived from the troff output.</p>
<p>Write your own manual pages by copying the example page <i>buzzz.azm</i> and modifying it to your needs. If you are documenting <i>foo</i>, the usual approach is to create <i>foo.azm</i>, and from that create <i>foo.1</i> and <i>foo.html</i> as follows:</p>

<pre>   zoem -i foo -d html
   zoem -i foo -d html
   zoem -i foo -d roff -o foo.1
   zoem -i foo -d roff -o foo.1</pre>
<p>This generates files foo.html and foo.1. Each device is run twice to be certain that references are found and linked. PostScript and text versions can be made from foo.1<i> as follows:</i></p>

<pre>   groff -man foo.1 &gt; foo.ps
   groff -t -e -mandoc -Tascii foo.1 | col -bx &gt; foo.txt</pre>
<p>Note though that foo.1<i> does not use any groff specific</i> <i>extensions; it should be acceptable input to ancient roffs as well.</i> <i>Exceptions to this imply a bug in the PUD man macros.</i></p>
<p>You are advised to start by inspecting a template manual page such as <i>buzzz.azm</i>. The current manual page documents the facilities and macros made available by the PUD manual language by importing the file man.zmm<i>.</i> <i>The structure of a manual page thus typically looks like this:</i></p>

<pre>\import{man.zmm}
   \begin{pud::man}{
      {name}{pud-man}
      {html_title}{The PUD manual page mini-language}
      {author}{Stijn van Dongen}
      {section}{7}
      {year}{2009}
      {month}{Jan}
      {day}{15}
      {tag}{1.002}
      {stamp}{09-015}
      {defstyle}{long}
      {synstyle}{long}
   }
   \${html}{\&quot;pud::man::maketoc&quot;}
   \sec{name}{NAME}
   \NAME{pud-man}{A description of the Portable Unix Documentation Language for writing manual pages}
   \sec{description}{DESCRIPTION}
   \par{ .....  .....}
   \sec{some}{SECTION}
   \par{ .....  .....}
    
   \end{pud::man}</pre>
<p>The PUD manual page macro package automatically imports a set of generic macros from the aephea-base<i> and aephea-ref</i> packages. The <b>aephea-base(7)</b> and <b>aephea-ref(7)</b> manual pages document those macros, which are also essential for writing manual pages. The most important are</p>
<p> <br/> <br/> i) The <i>itemize</i> environment (used as \begin{itemize}[{options}] ... \end{itemize}<i>)</i> <i>and its associated macros</i> <i>\item#1</i>, \items#1<i>, \item</i> \itemskip<i>, \intermezzo</i>, and others. <br/>
</p>
<p> <br/> <br/> ii) The font style/appearance macros \bf#1<i>, \it#1</i>, \tt#1<i>,</i> <i>\v#1</i>, the font size macros \ftinc#2<i> and \ftdec#2</i>. <br/>
</p>
<p> <br/> <br/> iii) The paragraph mark \par#1<i> (required for each paragraph).</i> <br/>
</p>
<p> <br/> <br/> iv) The verbatim macros \verbatim#1<i> and \verbatix#1</i>. <br/>
</p>
<p> <br/> <br/> v) The link macros \httpref#1<i>, \sibref#2</i>, \iref#2<i>,</i> <i>\lref#2</i>, \aref#2<i>.</i> <br/>
</p>
<p> <br/> <br/> vi) In <b>aephea-ref(7)</b> the pair of \reference#2<b> and \refer#1</b>. <br/>
</p>
<p>For the authorative listing consult the <b>aephea-base</b> manual page. The listing above includes a silly demonstration of some itemize features such as alignment and automatic numbering. Read the <b>Zoem User Manual</b> for a better understanding of zoem macro packages and the design of zoem.</p> <h2>MACROS</h2><p>The \$man<b> key in the pud::man</b> environment can be used to set the centered heading found in all UNIX roff manual pages. If not set, a heading is derived from the \$section<b> macro. Below is the listing of default</b> <b>headers. It can probably be improved.</b></p>

<pre>      1     USER COMMANDS
      2     SYSTEM CALLS
      3     LIBRARY CALLS
      4     SPECIAL FILES
      5     FILE FORMATS
      6     GAMES
      7     MACRO PACKAGES
      8     SYSTEM ADMINISTRATION
      9     KERNEL ROUTINES</pre>
<p>The last textual item in a manual page must be the macro \end{pud::man}<b>.</b> <b>See the example page </b><i>buzzz.azm</i><b>.</b> <br/> <br/> <b>\sec#2</b> <br/> <br/> <br/> <b>\secref#1</b> <br/> <br/> <br/> Start a section, refer to a section. The first argument of \sec#2<b> is</b> <b>the anchor for that section, the second argument is the title. The macro</b> <b>\secref#1</b> takes an anchor and outputs the title of the associated section.</p>
<p>The NAME section should be written like the example below, taken from the zoem interpreter manual.</p>

<pre>\sec{name}{NAME}
\NAME{zoem}{interpreter for the Zoem macro/programming language.}</pre>
<p>Usage of the NAME macro ensures that the troff output complies with the format expected by <b>apropos</b>. <br/>
</p>
<p> <br/> <b>\defopt#2</b> <br/> <br/> <br/> <b>\defopt#3</b> <br/> <br/> <br/> <b>\defkvp#3</b> <br/> <br/> <br/> Write entry in the options section. typical usage is within an \item#1<b></b> <b>macro. For all macros the first argument is the option being described,</b> <b>and the last argument is a short string describing the option. This string</b> <b>is printed in case the macro \&quot;man::defstyle&quot;</b> is set to long<b>. The</b> <b>macro \defopt#3</b> is used for options taking arguments; the second argument is the name describing the argument. The macro \defkvp#3<b> is used for long options of the form</b> <b>--mode=str</b>, which you would enter as \defkvp{mode}{str}{set foo mode}<b>. Long options of the form</b> <b>--verbose</b> are simply entered using \defopt#2<b>.</b> <br/>
</p>
<p> <br/> <b>\optref#2</b> <br/> Refer to an option. The first argument is the option, the second argument is the text associated with the link. This text will indeed be linking in html, but nothing special will happen in troff - the text is printed as is. <br/>
</p>
<p> <br/> <b>\synoptopt#2</b> <br/> <br/> <br/> <b>\synoptopt#3</b> <br/> <br/> <br/> <b>\synreqopt#2</b> <br/> <br/> <br/> <b>\synreqopt#3</b> <br/> <br/> <br/> Write entries in the synopsis section. This assumes that somewhere an option was created using one of the defopt<b> family members</b> <b>described below.</b></p>
<p>For all 'syn' options the first argument is simply the option itself. From this argument the anchor is reconstructed that was created by one of the defopt<b> macros. The last argument is always a short string describing</b> <b>the option. It depends on the style chosen, i.e. whether</b> <b>\&quot;man::synstyle&quot;</b> is long<b> or short</b>, whether this string shows up or not. The macros in this group that take two arguments describe unary options that take no argument. The macros taking three arguments describe options that do take an argument.</p>
<p>Here is an example from the zoem manual page:</p>

<pre>\synoptopt{--trace}{trace mode, default}
\synoptopt{--trace-all-long}{long trace mode}
\synoptopt{--trace-all-short}{short trace mode}
\synoptopt{--trace-regex}{trace regexes}
\synoptopt{--show-tracebits}{show trace bits}
\synoptopt{-trace}{k}{trace mode, explicit}
\synoptopt{--stats}{show symbol table stats after run}</pre>

<p> <br/> <b>\&quot;man::synstyle&quot;</b> <br/> <br/> <br/> <b>\&quot;man::defstyle&quot;</b> <br/> <br/> <br/> Before importing the manual macros, set these to your prefered style. Each of these should be set either to short<b> or long</b>. <br/>
</p>
<p> <br/> <b>\genopt#1</b> <br/> <br/> <br/> <b>\genopt#2</b> <br/> <br/> <br/> <b>\genarg#1</b> <br/> <br/> <br/> <b>\useopt#1</b> <br/> <br/> <br/> <b>\useopt#2</b> <br/> <br/> <br/> <b>\usearg#1</b> <br/> <br/> <br/> <b>\genkvp#2</b> <br/> <br/> <br/> <b>\usekvp#2</b> <br/> <br/> <br/> These are for creating a consistent style when refering to options. One is free to disregard these altogether. They are meant as convenience, but some may find the extra typing annoying.</p>
<p>The idea is that the 'gen' macros are used when generic mention is made of an option and possibly its argument. The 'use' macros are used when explicit usage is mentioned. An example is the following: <br/>
</p>
<p>Modes can be chosen using <b>-mode</b> <i>str</i> where <i>str</i> is any of <b>small</b>, <b>medium</b>, or <b>large</b>. Use <b>-mode</b> <b>small</b> if your hardware is outdated.</p>
<p>Use <b>--mileage</b>=<i>str</i> to set the mileage, e.g. <b>--mileage</b>=<b>high</b> or <b>--mileage</b>=<b>astronomical</b>. <br/> <br/>
</p> <h2>SEE ALSO</h2><p>The <b>pud</b> manual page gives an overview of PUD.</p>
