---
title: "dte-syntax(5)"
name: "dte-syntax"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dte-syntax/"
description: "dte-syntax – Format of syntax highlighting files used by dte(1)"
---

<p>dte-syntax – Format of syntax highlighting files used by <b>dte</b>(1)</p> <h2>SYNOPSIS</h2>
<p>Commands:</p><p>Main commands: syntax name state name [emit-color] default color name... list [-i] name string...</p><p>Conditionals: bufis [-i] string destination [emit-name] char [-bn] characters destination [emit-name] heredocend destination inlist list destination [emit-name] str [-i] string destination [emit-name]</p><p>Default actions: eat destination [emit-name] heredocbegin subsyntax return-state noeat [-b] destination</p><p>Other commands: recolor color [count]</p><h2>DESCRIPTION</h2>
<p>A dte syntax file consists of multiple states. A state consists of optional conditionals and one default action. The best way understand the syntax is to read through some of the built-in syntax files, which can be printed with <b>dte -b</b>, for example:</p>
<dl> 
 
<dd> <pre>dte -b syntax/dte
<b></b></pre> </dd>
</dl>
<p>The basic syntax used is the same as in <b>dterc</b>(5) files, but the available commands are different.</p>
<p>Conditionals and default actions have a destination state. The special destination state <b>this</b> can be used to jump to the current state.</p> <h2>COMMANDS</h2> <h3>Main commands</h3>
<p><b>syntax</b> <i>name</i></p>
<p>Begin a new syntax. One syntax file can contain multiple syntax definitions, but you should only define one real syntax in one syntax file.</p><p>See also: sub-syntaxes.</p> <p><b>state</b> <i>name</i> [<i>emit-color</i>]</p>
<p>Add new state. Conditionals (if any) and one default action must follow. The first state is the <b>start</b> state.</p>
<p><b>default</b> <i>color</i> <i>name</i>...</p>
<p>Set default <i>color</i> for emitted <i>name</i>.</p><p>Example:</p>
<dl> 
 
<dd> <pre>default numeric oct dec hex
<i></i></pre> </dd>
</dl>
<p>If there is no color defined for <i>oct</i>, <i>dec</i> or <i>hex</i> then color <i>numeric</i> is used instead.</p> <p><b>list</b> [<b>-i</b>] <i>name</i> <i>string</i>...</p>
<p>Define a list of strings.</p><p>Example:</p>
<dl> 
 
<dd> <pre>list keyword if else for while do continue switch case
<i></i></pre> </dd>
</dl>
<p>Use the <b>inlist</b> command to test if a buffered string is in a list.</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Make list case-insensitive.</dd>
</dl> <h3>Conditionals</h3>
<p><b>bufis</b> [<b>-i</b>] <i>string</i> <i>destination</i> [<i>emit-name</i>]</p>
<p>Test if buffered bytes are same as <i>string</i>. If they are, emit <i>emit-name</i> and jump to <i>destination</i> state.</p><dl> 
<dt><b>-i</b></dt> 
<dd>Case-insensitive.</dd>
</dl> <p><b>char</b> [<b>-bn</b>] <i>characters</i> <i>destination</i> [<i>emit-name</i>]</p>
<p>Test if current byte is in the <i>characters</i> list. If it is then emit <i>emit-color</i> and jump to <i>destination</i> state. If <i>emit-name</i> is not given then the <i>destination</i> state's emit name is used.</p><p><i>characters</i> is a list of strings. Ranges are supported (<b>a-d</b> is the same as <b>abcd</b>).</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Add byte to buffer.</dd> 
<dt><b>-n</b></dt> 
<dd>Invert character bitmap.</dd>
</dl> <p><b>heredocend</b> <i>destination</i></p>
<p>Compare following characters to heredoc end delimiter and go to destination state if comparison is true.</p>
<p><b>inlist</b> <i>list</i> <i>destination</i> [<i>emit-name</i>]</p>
<p>Test if buffered bytes are found in <i>list</i>. If found, emit <i>emit-name</i> and jump to <i>destination</i> state.</p>
<p><b>str</b> [<b>-i</b>] <i>string</i> <i>destination</i> [<i>emit-name</i>]</p>
<p>See if following bytes are same as <i>string</i>. If they are, emit <i>emit-name</i> and jump to <i>destination</i> state.</p><dl> 
<dt><b>-i</b></dt> 
<dd>Case-insensitive.</dd>
</dl>
<p>NOTE: This conditional can be slow, especially if <i>string</i> is longer than two bytes.</p> <h3>Default actions</h3>
<p>The last command of every state must be a default action. It is an unconditional jump.</p>
<p><b>eat</b> <i>destination</i> [<i>emit-name</i>]</p>
<p>Consume byte, emit <i>emit-name</i> color and continue to <i>destination</i> state.</p>
<p><b>heredocbegin</b> <i>subsyntax</i> <i>return-state</i></p>
<p>Store buffered bytes as heredoc end delimiter and go to <i>subsyntax</i>. Sub-syntax is like any other sub-syntax but it must contain a <i>heredocend</i> conditional.</p>
<p><b>noeat</b> [<b>-b</b>] <i>destination</i></p>
<p>Continue to <i>destination</i> state without emitting color or consuming byte.</p><dl> 
<dt><b>-b</b></dt> 
<dd>Don't stop buffering.</dd>
</dl> <h3>Other commands</h3>
<p><b>recolor</b> <i>color</i> [<i>count</i>]</p>
<p>If <i>count</i> is given, recolor <i>count</i> previous bytes, otherwise recolor buffered bytes.</p> <h2>SUB-SYNTAXES</h2>
<p>Sub-syntaxes are useful when the same states are needed in many contexts.</p>
<p>Sub-syntax names must be prefixed with <b>.</b>. It's recommended to also use the main syntax name in the prefix. For example <b>.c-comment</b> if <b>c</b> is the main syntax.</p>
<p>A sub-syntax is a syntax in which some destination state's name is <b>END</b>. <b>END</b> is a special state name that is replaced by the state specified in another syntax.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># Sub-syntax
syntax .c-comment
state comment
    char &quot;*&quot; star
    eat comment
state star comment
    # END is a special state name
    char / END comment
    noeat comment
# Main syntax
syntax c
state c code
    char &quot; \t\n&quot; c
    char -b a-zA-Z_ ident
    char &quot;\&quot;&quot; string
    char &quot;'&quot; char
    # Call sub-syntax
    str &quot;/*&quot; .c-comment:c
    eat c
# Other states removed
<b></b></pre> </dd>
</dl>
<p>In this example the destination state <b>.c-comment:c</b> is a special syntax for calling a sub-syntax. <b>.c-comment</b> is the name of the sub-syntax and <b>c</b> is the return state defined in the main syntax. The whole sub-syntax tree is copied into the main syntax and all destination states in the sub-syntax whose name is <b>END</b> are replaced with <b>c</b>.</p> <h2>SEE ALSO</h2>
<p><b>dte</b>(1), <b>dterc</b>(5)</p> <h2>AUTHORS</h2>
<p>Craig Barnes <br/> Timo Hirvonen</p>
