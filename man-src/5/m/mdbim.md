---
title: "mdbIM(5)"
name: "mdbim"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbim/"
description: "mdbIM – Input Method"
---

<p>mdbIM – Input Method</p>
 <h2>DESCRIPTION</h2>
<p>The m17n library provides a driver for input methods that are dynamically loadable from the m17n database (see <b>m17nInputMethod</b> ).</p>
<p>This section describes the data format that defines those input methods.</p> <h2>SYNTAX and SEMANTICS</h2>
<p>The following data format defines an input method. The driver loads a definition from a file, a stream, etc. The definition is converted into the form of plist in the driver.</p>

<pre>INPUT-METHOD ::=
    IM-DECLARATION ? IM-DESCRIPTION ? TITLE ?
     VARIABLE-LIST ? COMMAND-LIST ?  MODULE-LIST ?
     MACRO-LIST ? MAP-LIST ? STATE-LIST ?
IM-DECLARATION ::= '(' 'input-method' LANGUAGE NAME EXTRA-ID ? VERSION ? ')'
LANGUAGE ::= SYMBOL
NAME ::= SYMBOL
EXTRA-ID ::= SYMBOL
VERSION ::= '(' 'version' VERSION-NUMBER ')'
IM-DESCRIPTION ::= '(' 'description' DESCRIPTION ')'
DESCRIPTION ::= MTEXT-OR-GETTEXT | 'nil'
MTEXT-OR-GETTEXT ::=  [ MTEXT | '(' '_' MTEXT ')']
TITLE ::= '(' 'title' TITLE-TEXT ')'
TITLE-TEXT ::= MTEXT
VARIABLE-LIST ::= '(' 'variable' VARIABLE-DECLARATION * ')'
VARIABLE-DECLARATION ::=  '(' VAR-NAME [ DESCRIPTION VALUE VALUE-CANDIDATE * ]')'
VAR-NAME ::= SYMBOL
VALUE ::= MTEXT | SYMBOL | INTEGER
VALUE-CANDIDATE ::= VALUE | '(' RANGE-FROM RANGE-TO ')'
RANGE-FROM ::= INTEGER
RANGE-TO ::= INTEGER
COMMAND-LIST ::= '(' 'command' COMMAND-DECLARATION * ')'
COMMAND-DECLARATION ::=  '(' CMD-NAME [ DESCRIPTION KEYSEQ * ] ')'
CMD-NAME ::= SYMBOL.fi</pre>
<pre>IM-DECLARATION<b> specifies the language and name of this input method. </b>
</pre>
<pre>When LANGUAGE<b> is t</b>, the use of the input method is not limited to one language.</pre>
<pre>When NAME<b> is nil</b>, the input method is not standalone, but is expected to be used in other input methods. In such cases, EXTRA-ID<b> is required to identify the input method.</b></pre>
<pre>VERSION<b> specifies the required minimum version number of the m17n library. The format is 'XX.YY.ZZ' where XX is a major version number, YY is a minor version number, and ZZ is a patch level.</b></pre>
<pre>DESCRIPTION<b>, if not nil, specifies the description text of an input method, a variable or a command. If MTEXT-OR-GETTEXT</b> takes the second form, the text is translated according to the current locale by 'gettext' (if the translation is provided).</pre>
<pre>TITLE-TEXT<b> is a text displayed on the screen when this input method is active.</b></pre>
<pre>There is one special input method file 'global.mim' that declares common variables and commands. The input method driver always loads this file and other input methods can inherit the variables and the commands.</pre>
<pre>VARIABLE-DECLARATION<b> declares a variable used in this input method. If a variable must be initialized to the default value, or is to be customized by a user, it must be declared here. The declaration can be used in two ways. One is to introduce a new variable. In that case, VALUE</b> must not be omitted. Another is to inherit the variable from what declared in 'global.mim', and to give the different default value and/or to make the variable customizable specially for the current input method. In the latter case, VALUE<b> can be omitted.</b></pre>
<pre>COMMAND-DECLARATION<b> declares a command used in this input method. If a command must be bound to the default key sequence, or is to be customized by a user, it must be declared here. Like VARIABLE-DECLARATION</b>, the declaration can be used in two ways. One is to introduce a new command. In that case, KEYSEQ<b> must not be omitted. Another is to inherit the command from what declared in 'global.mim', and to give the different key binding and/or to make the command customizable specially for the current input method. In the latter case, KEYSEQ</b> can be omitted.</pre>
<pre>MODULE-LIST ::= '(' 'module' MODULE * ')'
MODULE ::= '(' MODULE-NAME FUNCTION * ')'
MODULE-NAME ::= SYMBOL
FUNCTION ::= SYMBOL</pre>
<p>Each MODULE<b> declares the name of an external module (i.e. dynamic library) and function names exported by the module. If a FUNCTION</b> has name 'init', it is called with only the default arguments (see the section about CALL<b>) when an input context is created for the input method. If a FUNCTION</b> has name 'fini', it is called with only the default arguments when an input context is destroyed.</p>

<pre>MACRO-LIST ::=  MACRO-INCLUSION ? '(' 'macro' MACRO * ')' MACRO-INCLUSION ?
MACRO ::= '(' MACRO-NAME MACRO-ACTION * ')'
MACRO-NAME ::= SYMBOL
MACRO-ACTION ::= ACTION
TAGS ::= `(` LANGUAGE NAME EXTRA-ID ? `)`
MACRO-INCLUSION ::= '(' 'include' TAGS 'macro' MACRO-NAME ? ')'.fi</pre>
<pre>MACRO-INCLUSION<b> includes macros from another input method specified by TAGS</b>. When MACRO-NAME<b> is not given, all macros from the input method are included.</b></pre>
<pre>MAP-LIST ::= MAP-INCLUSION ? '(' 'map' MAP * ')'
MAP-INCLUSION ?
MAP ::= '(' MAP-NAME RULE * ')'
MAP-NAME ::= SYMBOL
RULE ::= '(' KEYSEQ MAP-ACTION * ')'
KEYSEQ ::= MTEXT | '(' [ SYMBOL | INTEGER ] * ')'
MAP-INCLUSION ::= '(' 'include' TAGS 'map' MAP-NAME ? ')'.fi</pre>
<pre>When an input method is never standalone and always included in another method, MAP-LIST<b> can be omitted.</b></pre>
<pre>SYMBOL<b> in the definitions of MAP-NAME</b> must not be t<b> nor nil</b>.</pre>
<pre>MTEXT<b> in the definition of KEYSEQ</b> consists of characters that can be generated by a keyboard. Therefore MTEXT<b> usually contains only ASCII characters. However, if the input method is intended to be used, for instance, with a West European keyboard, MTEXT</b> may contain Latin-1 characters.</pre>
<pre>SYMBOL<b> in the definition of KEYSEQ</b> must be the return value of the minput_event_to_key() function. Under the X window system, you can quickly check the value using the xev<b> command. For example, the return key, the backspace key, and the 0 key on the keypad are represented as </b>(Return) , <b>(BackSpace) , and </b>(KP_0) respectively. If the shift, control, meta, alt, super, and hyper modifiers are used, they are represented by the S- , C- , M- , A- , s- , and H- prefixes respectively in this order. Thus, 'return with
shift with meta with hyper' is <b>(S-M-H-Return) . Note that 'a with</b>
<b>shift' .. 'z with shift' are represented simply as A .. Z . Thus 'a</b>
<b>with shift with meta with hyper' is </b>(M-H-A) .</pre>
<pre>INTEGER<b> in the definition of KEYSEQ</b> must be a valid character code.</pre>
<pre>MAP-INCLUSION<b> includes maps from another input method specified by TAGS</b>. When MAP-NAME<b> is not given, all maps from the input method are included.</b></pre>
<pre>MAP-ACTION ::= ACTION
ACTION ::= INSERT | DELETE | SELECT | MOVE | MARK
           | SHOW | HIDE | PUSHBACK | POP | UNDO 
       | COMMIT | UNHANDLE | SHIFT | CALL
       | SET | IF | COND | '(' MACRO-NAME ')'
PREDEFINED-SYMBOL ::=
    '@0' | '@1' | '@2' | '@3' | '@4'
    | '@5' | '@6' | '@7' | '@8' | '@9'
    | '@&lt;' | '@=' | '@&gt;' | '@-' | '@+' | '@[' | '@]'
    | '@@'
    | '@-0' | '@-N' | '@+N'</pre>

<pre>STATE-LIST ::= STATE-INCUSION ? '(' 'state' STATE * ')'  STATE-INCUSION ?
STATE ::= '(' STATE-NAME [ STATE-TITLE-TEXT ] BRANCH * ')'
STATE-NAME ::= SYMBOL
STATE-TITLE-TEXT ::= MTEXT
BRANCH ::= '(' MAP-NAME BRANCH-ACTION * ')'
       | '(' 'nil' BRANCH-ACTION * ')'
       | '(' 't' BRANCH-ACTION * ')'
STATE-INCLUSION ::= '(' 'include' TAGS 'state' STATE-NAME ? ')'.fi</pre>
<pre>When an input system is never standalone and always included in another system, STATE-LIST<b> can be omitted.</b></pre>
<pre>STATE-INCLUSION<b> includes states from another input method specified by TAGS</b>. When STATE-NAME<b> is not given, all states from the input method are included.</b></pre>
<pre>The optional STATE-TITLE-TEXT<b> specifies a title text displayed on the screen when the input method is in this state. If STATE-TITLE-TEXT</b> is omitted, TITLE-TEXT<b> is used.</b></pre>
<pre>In the first form of BRANCH<b>, MAP-NAME</b> must be an item that appears in MAP<b>. In this case, if a key sequence matching one of KEYSEQs</b> of MAP-NAME<b> is typed, BRANCH-ACTIONs</b> are executed.</pre>
<pre>In the second form of BRANCH<b>, BRANCH-ACTIONs</b> are executed if a key sequence that doesn't match any of Branch's<b> of the current state is typed.</b></pre>
<pre>If there is no BRANCH<b> beginning with nil</b> and the typed key sequence does not match any of the current BRANCHs<b>, the input method transits to the initial state.</b></pre>
<pre>In the third form of BRANCH<b>, BRANCH-ACTIONs</b> are executed when shifted to the current state. If the current state is the initial state, BRANCH-ACTIONs<b> are executed also when an input context of the input method is created.</b></pre>
<pre>BRANCH-ACTION ::= ACTION</pre>
<p>An input method has the following two lists of symbols.</p>

<dl> 
<dt>•</dt> 
<dd>marker list</dd>
</dl>
<p>A marker is a symbol indicating a character position in the preediting text. The MARK<b> action assigns a position to a marker. The position of a marker is referred by the MOVE</b> and the DELETE<b> actions.</b></p>
<dl> 
<dt>•</dt> 
<dd>variable list</dd>
</dl>
<p>A variable is a symbol associated with an integer, a symbol, or an M-text value. The integer value of a variable can be set and referred by the SET<b> action. It can be referred by the SET</b>, the INSERT<b>, the SELECT</b>, the UNDO<b>, the IF</b>, the COND<b> actions. The M-text value of a variable can be referred by the INSERT</b> action. The symbol value of a variable can not be referred directly, is used the library implicitly (e.g. candidates-charset). All variables are implicitly initialized to the integer value zero.</p>
<p>Each PREDEFINED-SYMBOL<b> has a special meaning when used as a marker.</b></p>

<dl> 
<dt>•</dt> 
<dd>@0<b>, @1</b>, @2<b>, @3</b>, @4<b>, @5</b>, @6<b>, @7</b>, @8<b>, @9</b></dd>
</dl>
<p>The 0th, 1st, 2nd, ... 9th position respectively.</p>
<dl> 
<dt>•</dt> 
<dd>@&lt;<b>, @=</b>, @&gt;<b></b></dd>
</dl>
<p>The first, the current, and the last position.</p>
<dl> 
<dt>•</dt> 
<dd>@-<b>, @+</b></dd>
</dl>
<p>The previous and the next position.</p>
<dl> 
<dt>•</dt> 
<dd>@<b>[, @</b>]</dd>
</dl>
<p>The previous and the next position where a candidate list changes.</p>
<p>Some of the PREDEFINED-SYMBOL<b> has a special meaning when used as a candidate index in the SELECT</b> action.</p>

<dl> 
<dt>•</dt> 
<dd>@&lt;<b>, @=</b>, @&gt;<b></b></dd>
</dl>
<p>The first, the current, and the last candidate of the current candidate group.</p>
<dl> 
<dt>•</dt> 
<dd>@-<b></b></dd>
</dl>
<p>The previous candidate. If the current candidate is the first one in the current candidate group, then it means the last candidate in the previous candidate group.</p>
<dl> 
<dt>•</dt> 
<dd>@+<b></b></dd>
</dl>
<p>The next candidate. If the current candidate is the last one in the current candidate group, then it means the first candidate in the next candidate group.</p>
<dl> 
<dt>•</dt> 
<dd>@<b>[, @</b>]</dd>
</dl>
<p>The candidate in the previous and the next candidate group having the same candidate index as the current one.</p>
<p>And, this also has a special meaning.</p>

<dl> 
<dt>•</dt> 
<dd>@@<b></b></dd>
</dl>
<p>Number of handled keys at that moment.</p>
<p>These are for supporting surround text handling.</p>

<dl> 
<dt>•</dt> 
<dd>@-0<b></b></dd>
</dl>
<p>-1 if surrounding text is supported, -2 if not.</p>
<dl> 
<dt>•</dt> 
<dd>@-N<b></b></dd>
</dl>
<p>Here, N<b> is a positive integer. The value is the Nth previous character in the preedit buffer. If there are only M (M&lt;N) previous characters in it, the value is the (N-M)th previous character from the inputting spot. When this is used as the argument of delete</b> action, it specifies the number of characters to be deleted.</p>
<dl> 
<dt>•</dt> 
<dd>@+N<b></b></dd>
</dl>
<p>Here, N<b> is a positive integer. The value is the Nth following character in the preedit buffer. If there are only M (M&lt;N) following characters in it, the value is the (N-M)th following character from the inputting spot. When this is used as the argument of delete</b> action, it specifies the number of characters to be deleted.</p>
<p>The arguments and the behavior of each action are listed below.</p>

<pre>INSERT ::= '(' 'insert' MTEXT ')'
           | MTEXT
       | INTEGER
       | SYMBOL
           | '(' 'insert' SYMBOL ')'
           | '(' 'insert' '(' CANDIDATES * ')' ')'
           | '(' CANDIDATES * ')' 
CANDIDATES ::= MTEXT | '(' MTEXT * ')'</pre>
<p>The first and second forms insert MTEXT<b> before the current position.</b></p>
<p>The third form inserts the character INTEGER<b> before the current position.</b></p>
<p>The fourth and fith form treats SYMBOL<b> as a variable, and inserts its value (if it is a valid character code) before the current position.</b></p>
<p>In the sixth and seventh forms, each CANDIDATES<b> represents a candidate group, and each element of CANDIDATES</b> represents a candidate, i.e. if CANDIDATES<b> is an M-text, the candidates are the characters in the M-text; if CANDIDATES</b> is a list of M-texts, the candidates are the M-texts in the list.</p>
<p>These forms insert the first candidate before the current position. The inserted string is associated with the list of candidates and the information indicating the currently selected candidate.</p>
<p>The marker positions affected by the insertion are automatically relocated.</p>

<pre>DELETE ::= '(' 'delete' SYMBOL ')'
           | '(' 'delete' INTEGER ')'</pre>
<p>The first form treats SYMBOL<b> as a marker, and deletes characters between the current position and the marker position.</b></p>
<p>The second form treats INTEGER<b> as a character position, and deletes characters between the current position and the character position.</b></p>
<p>The marker positions affected by the deletion are automatically relocated.</p>

<pre>SELECT ::= '(' 'select' PREDEFINED-SYMBOL ')'
           | '(' 'select' INTEGER ')'
       | '(' 'select' SYMBOL ')'</pre>
<p>This action first checks if the character just before the current position belongs to a string that is associated with a candidate list. If it is, the action replaces that string with a candidate specified by the argument.</p>
<p>The first form treats PREDEFINED-SYMBOL<b> as a candidate index (as described above) that specifies a new candidate in the candidate list.</b></p>
<p>The second form treats INTEGER<b> as a candidate index that specifies a new candidate in the candidate list.</b></p>
<p>In the third form, SYMBOL<b> must have a integer value, and it is treated as a candidate index.</b></p>

<pre>SHOW ::= '(show)' .fi</pre>
<pre>This actions instructs the input method driver to display a candidate list associated with the string before the current position.</pre>
<pre>HIDE ::= '(hide)'</pre>
<p>This action instructs the input method driver to hide the currently displayed candidate list.</p>

<pre>MOVE ::= '(' 'move' SYMBOL ')'
         | '(' 'move' INTEGER ')'</pre>
<p>The first form treats SYMBOL<b> as a marker, and makes the marker position be the new current position.</b></p>
<p>The second form treats INTEGER<b> as a character position, and makes that position be the new current position.</b></p>

<pre>MARK ::= '(' 'mark' SYMBOL ')'</pre>
<p>This action treats SYMBOL<b> as a marker, and sets its position to the current position. SYMBOL</b> must not be a PREDEFINED-SYMBOL<b>.</b></p>

<pre>PUSHBACK :: = '(' 'pushback' INTEGER ')'
              | '(' 'pushback' KEYSEQ ')'</pre>
<p>The first form pushes back the latest INTEGER<b> number of key events to the event queue if INTEGER</b> is positive, and pushes back all key events if INTEGER<b> is zero.</b></p>
<p>The second form pushes back keys in KEYSEQ<b> to the event queue.</b></p>

<pre>POP ::= '(' 'pop' ')'</pre>
<p>This action pops the first key event that is not yet handled from the event queue.</p>

<pre>UNDO :: = '(' 'undo' [ INTEGER | SYMBOL ] ')'</pre>
<p>If there's no argument, this action cancels the last two key events (i.e. the one that invoked this command, and the previous one).</p>
<p>If there's an integer argument NUM, it must be positive or negative (not zero). If positive, from the NUMth to the last events are canceled. If negative, the last (- NUM) events are canceled.</p>
<p>If there's a symbol argument, it must be resolved to an integer number and the number is treated as the actual argument as above.</p>

<pre>COMMIT :: = '(commit)'</pre>
<p>This action commits the current preedit.</p>

<pre>UNHANDLE :: = '(unhandle)'</pre>
<p>This action commits the current preedit and returns the last key as unhandled.</p>

<pre>SHIFT :: = '(' 'shift' STATE-NAME ')'</pre>
<p>If STATE-NAME<b> is t</b>, this action shifts the current state to the previous one, otherwise it shifts to STATE-NAME<b>. In the latter case, STATE-NAME</b> must appear in STATE-LIST<b>.</b></p>

<pre>CALL ::= '(' 'call' MODULE-NAME FUNCTION ARG * ')'
ARG ::= INTEGER | SYMBOL | MTEXT | PLIST</pre>
<p>This action calls the function FUNCTION<b> of external module MODULE-NAME</b>. MODULE-NAME<b> and FUNCTION</b> must appear in MODULE-LIST<b>.</b></p>
<p>The function is called with an argument of the type (#MPlist *). The key of the first element is #Mt and its value is a pointer to an object of the type #MInputContext. The key of the second element is #Msymbol and its value is the current state name. ARGs<b> are used as the value of the third and later elements. Their keys are determined automatically; if an ARG</b> is an integer, the corresponding key is #Minteger; if an ARG<b> is a symbol, the corresponding key is #Msymbol, etc.</b></p>
<p>The function must return NULL or a value of the type (#MPlist *) that represents a list of actions to take.</p>

<pre>SET ::= '(' CMD SYMBOL1 EXPRESSION ')'
CMD ::= 'set' | 'add' | 'sub' | 'mul' | 'div'
EXPRESSION ::= INTEGER | SYMBOL2 | '(' OPERATOR EXPRESSION * ')'
OPERATOR ::= '+' | '-' | '*' | '/' | '|' | '&amp;' | '!'
            | '=' | '&lt;' | '&gt;' | '&lt;=' | '&gt;='.fi</pre>
<pre>This action treats SYMBOL1<b> and SYMBOL2</b> as variables and sets the value of SYMBOL1<b> as below.</b></pre>
<pre>If CMD<b> is 'set', it sets the value of SYMBOL1</b> to the value of EXPRESSION<b>.</b></pre>
<pre>If CMD<b> is 'add', it increments the value of SYMBOL1</b> by the value of EXPRESSION<b>.</b></pre>
<pre>If CMD<b> is 'sub', it decrements the value of SYMBOL1</b> by the value of EXPRESSION<b>.</b></pre>
<pre>If CMD<b> is 'mul', it multiplies the value of SYMBOL1</b> by the value of EXPRESSION<b>.</b></pre>
<pre>If CMD<b> is 'div', it divides the value of SYMBOL1</b> by the value of EXPRESSION<b>.</b></pre>
<pre>IF ::= '(' CONDITION ACTION-LIST1 ACTION-LIST2 ? ')'
CONDITION ::= [ '=' | '&lt;' | '&gt;' | '&lt;=' | '&gt;=' ] EXPRESSION1 EXPRESSION2
ACTION-LIST1 ::= '(' ACTION * ')'
ACTION-LIST2 ::= '(' ACTION * ')'</pre>
<p>This action performs actions in ACTION-LIST1<b> if CONDITION</b> is true, and performs ACTION-LIST2<b> (if any) otherwise.</b></p>

<pre>COND ::= '(' 'cond' [ '(' EXPRESSION ACTION * ') ] * ')'</pre>
<p>This action performs the first action ACTION<b> whose corresponding EXPRESSION</b> has nonzero value.</p> <h2>EXAMPLE 1</h2>
<p>This is a very simple example for inputting Latin characters with diacritical marks (acute and cedilla). For instance, when you type:</p>

<pre>    Comme'die-Franc,aise, chic,,
</pre>
<p>you will get this:</p>
<p>The definition of the input method is very simple as below, and it is quite straight forward to extend it to cover all Latin characters.</p> <h2>EXAMPLE 2</h2>
<p>This example is for inputting Unicode characters by typing C-u (Control-u) followed by four hexadecimal digits. For instance, when you type ('^u' means Control-u):</p>

<pre>    ^u2190^u2191^u2192^u2193
</pre>
<p>you will get this (Unicode arrow symbols):</p>
<p>The definition utilizes SET<b> and IF</b> commands as below:</p>

<pre>(title &quot;UNICODE&quot;)
(map
 (starter
  ((C-U) &quot;U+&quot;))
 (hex
  (&quot;0&quot; ?0) (&quot;1&quot; ?1) ... (&quot;9&quot; ?9) (&quot;a&quot; ?A) (&quot;b&quot; ?B) ... (&quot;f&quot; ?F)))
(state
 (init
  (starter (set code 0) (set count 0) (shift unicode)))
 (unicode
  (hex (set this @-)
       (&lt; this ?A
      ((sub this 48))
      ((sub this 55)))
       (mul code 16) (add code this)
       (add count 1)
       (= count 4
      ((delete @&lt;) (insert code) (shift init))))))
</pre> <h2>EXAMPLE 3</h2>
<p>This example is for inputting Chinese characters by typing PinYin key sequence.</p> <h2>SEE ALSO</h2>
<p><b>Input Methods provided by the m17n database</b>, <b>mdbGeneral(5)</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
