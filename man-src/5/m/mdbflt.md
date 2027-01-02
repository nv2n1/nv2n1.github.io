---
title: "mdbFLT(5)"
name: "mdbflt"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbflt/"
description: "mdbFLT – Font Layout Table"
---

<p>mdbFLT – Font Layout Table</p>
 <h2>DESCRIPTION</h2>
<p>For simple scripts, the rendering engine converts character codes into glyph codes one by one by consulting the encoding of each selected font. But, to render text that requires complicated layout (e.g. Thai and Indic scripts), one to one conversion is not sufficient. A sequence of characters may have to be drawn as a single ligature. Some glyphs may have to be drawn at 2-dimensionally shifted positions.</p>
<p>To handle those complicated scripts, the m17n library uses Font Layout Tables (FLTs for short). The FLT driver interprets an FLT and converts a character sequence into a glyph sequence that is ready to be passed to the rendering engine.</p>
<p>An FLT can contain information to extract a grapheme cluster from a character sequence and to reorder the characters in the cluster, in addition to information found in OpenType Layout Tables (CMAP, GSUB, and GPOS).</p>
<p>An FLT is a cascade of one or more conversion stages. In each stage, a sequence is converted into another sequence to be read in the next stage. The length of sequences may differ from stage to stage. Each element in a sequence has the following integer attributes.</p>

<dl> 
<dt>•</dt> 
<dd>code</dd>
</dl>
<p>In the first conversion stage, this is the character code in the original character sequence. In the last stage, it is the glyph code passed to the rendering engine. In other cases, it is an intermediate glyph code.</p>
<dl> 
<dt>•</dt> 
<dd>category</dd>
</dl>
<p>The category code defined in the CATEGORY-TABLE of the current stage, or defined in the one of the former stages and not overwritten by later stages.</p>
<dl> 
<dt>•</dt> 
<dd>combining-spec</dd>
</dl>
<p>If nonzero, it specifies how to combine this (intermediate) glyph with the previous one.</p>
<dl> 
<dt>•</dt> 
<dd>left-padding-flag</dd>
</dl>
<p>If nonzero, it instructs the rendering function to insert a padding space before this (intermediate) glyph so that the glyph does not overlap with the previous one.</p>
<dl> 
<dt>•</dt> 
<dd>right-padding-flag</dd>
</dl>
<p>If nonzero, it instructs the rendering function to insert a padding space after this (intermediate) glyph so that the glyph does not overlap with the next one.</p>
<p>When the layout engine draws text, it at first determines a font and an FLT for each character in the text. For each subsequence of characters that use the same font and FLT, the layout engine generates a corresponding intermediate glyph sequence. The code attribute of each element in the intermediate glyph sequence is its character code, and all other attributes are zeros. This sequence is processed in the first stage of FLT as the current <i>run</i> (substring).</p>
<p>Each stage works as follows.</p>
<p>At first, if the stage has a CATEGORY-TABLE<i>, the category of each glyph in the current run is updated. If there is a glyph that has no category, the current run ends before that glyph.</i></p>
<p>Then, the default values of code-offset, combining-spec, and left-padding-flag of this stage are initialized to zero.</p>
<p>Next, the initial conversion rule of the stage is applied to the current run.</p>
<p>Lastly, the current run is replaced with the newly produced (intermediate) glyph sequence.</p> <h2>SYNTAX and SEMANTICS</h2>
<p>The m17n library loads an FLT from the m17n database using the tag &lt;font, layouter, FLT-NAME&gt;. The date format of an FLT is as follows:</p>

<pre>FONT-LAYOUT-TABLE ::= FLT-DECLARATION ? STAGE0 STAGE *
FLT-DECLARATION ::= '(' 'font' 'layouter' FLT-NAME nil PROP * ')'
FLT-NAME ::= SYMBOL
PROP :: = VERSION | FONT
VERSION ::= '(' 'version' MTEXT ')'
FONT ::= '(' 'font' FONT-SPEC ')'
FONT-SPEC ::=
     '(' [[ FOUNDRY FAMILY
           [ WEIGHT [ STYLE [ STRETCH [ ADSTYLE ]]]]]
         REGISTRY ]
     [ OTF-SPEC ] [ LANG-SPEC ] ')'
STAGE0 ::= CATEGORY-TABLE GENERATOR
STAGE ::= CATEGORY-TABLE ? GENERATOR
CATEGORY-TABLE ::= '(' 'category' CATEGORY-SPEC + ')'
CATEGORY-SPEC ::= '(' CODE CATEGORY ')'
                  | '(' CODE CODE CATEGORY ')'
CODE ::= INTEGER
CATEGORY ::= INTEGER</pre>
<p>In the definition of CATEGORY-SPEC<i>, CODE</i> is a glyph code, and CATEGORY<i> is ASCII code of an upper or lower letter, i.e. one of 'A', ... 'Z', 'a', .. 'z'.</i></p>
<p>The first form of CATEGORY-SPEC<i> assigns CATEGORY</i> to a glyph whose code is CODE<i>. The second form assigns CATEGORY</i> to glyphs whose code falls between the two CODEs<i>.</i></p>

<pre>GENERATOR ::= '(' 'generator' RULE MACRO-DEF * ')'
RULE ::= REGEXP-BLOCK | MATCH-BLOCK | SUBST-BLOCK | COND-BLOCK
         FONT-FACILITY-BLOCK | DIRECT-CODE | COMBINING-SPEC | OTF-SPEC
         | PREDEFINED-RULE | MACRO-NAME
MACOR-DEF ::= '(' MACRO-NAME RULE + ')'</pre>
<p>Each RULE<i> specifies glyphs to be consumed and glyphs to be produced. When some glyphs are consumed, they are taken away from the current run. A rule may fail in some condition. If not described explicitly to fail, it should be regarded that the rule succeeds.</i></p>

<pre>DIRECT-CODE ::= INTEGER</pre>
<p>This rule consumes no glyph and produces a glyph which has the following attributes:</p>

<ul> <li>code : INTEGER<i> plus the default code-offset</i></li> <li>combining-spec : default value</li> <li>left-padding-flag : default value</li> <li>right-padding-flag : zero</li>
</ul>
<p>After having produced the glyph, the default code-offset, combining-spec, and left-padding-flag are all reset to zero.</p>

<pre>PREDEFINED-RULE ::= '=' | '*' | '&lt;' | '&gt;' | '|' | '[' | ']'</pre>
<p>They perform actions as follows.</p>

<dl> 
<dt>•</dt> 
<dd>=<i></i></dd>
</dl>
<p>This rule consumes the first glyph in the current run and produces the same glyph. It fails if the current run is empty.</p>
<dl> 
<dt>•</dt> 
<dd>*<i></i></dd>
</dl>
<p>This rule repeatedly executes the previous rule. If the previous rule fails, this rule does nothing and fails.</p>
<dl> 
<dt>•</dt> 
<dd>&lt;<i></i></dd>
</dl>
<p>This rule specifies the start of a grapheme cluster.</p>
<dl> 
<dt>•</dt> 
<dd>&gt;<i></i></dd>
</dl>
<p>This rule specifies the end of a grapheme cluster.</p>
<dl> 
<dt>•</dt> 
<dd>@<i>[</i></dd>
</dl>
<p>This rule sets the default left-padding-flag to 1. No glyph is consumed. No glyph is produced.</p>
<dl> 
<dt>•</dt> 
<dd>@<i>]</i></dd>
</dl>
<p>This rule changes the right-padding-flag of the lastly generated glyph to 1. No glyph is consumed. No glyph is produced.</p>
<dl> 
<dt>•</dt> 
<dd><i>|</i></dd>
</dl>
<p>This rule consumes no glyph and produces a special glyph whose category is ' ' and other attributes are zero. This is the only rule that produces that special glyph.</p>

<pre>REGEXP-BLOCK ::= '(' REGEXP RULE * ')'
REGEXP ::= MTEXT</pre>
<p>MTEXT<i> is a regular expression that should match the sequence of categories of the current run. If a match is found, this rule executes RULEs</i> temporarily limiting the current run to the matched part. The matched part is consumed by this rule.</p>
<p>Parenthesized subexpressions, if any, are recorded to be used in MATCH-BLOCK<i> that may appear in one of RULEs</i>.</p>
<p>If no match is found, this rule fails.</p>

<pre>MATCH-BLOCK ::= '(' MATCH-INDEX RULE * ')'
MATCH-INDEX ::= INTEGER</pre>
<p>MATCH-INDEX<i> is an integer specifying a parenthesized subexpression recorded by the previous REGEXP-BLOCK</i>. If such a subexpression was found by the previous regular expression matching, this rule executes RULEs<i> temporarily limiting the current run to the matched part of the subexpression. The matched part is consumed by this rule.</i></p>
<p>If no match was found, this rule fails.</p>
<p>If this is the first rule of the stage, MATCH-INDEX<i> must be 0, and it matches the whole current run.</i></p>

<pre>SUBST-BLOCK ::= '(' SOURCE-PATTERN RULE * ')'
SOURCE-PATTERN ::= '(' CODE + ')'
                   | (' 'range' CODE CODE ')'</pre>
<p>If the sequence of codes of the current run matches SOURCE-PATTERN<i>, this rule executes RULEs</i> temporarily limiting the current run to the matched part. The matched part is consumed.</p>
<p>The first form of SOURCE-PATTERN<i> specifies a sequence of glyph codes to be matched. In this case, this rule resets the default code-offset to zero.</i></p>
<p>The second form specifies a range of codes that should match the first glyph code of the code sequence. In this case, this rule sets the default code-offset to the first glyph code minus the first CODE<i> specifying the range.</i></p>
<p>If no match is found, this rule fails.</p>

<pre>FONT-FACILITY-BLOCK ::= '(' FONT-FACILITY RULE * ')'
FONT-FACILITY = '(' 'font-facility' CODE * ')'
            | '(' 'font-facility' FONT-SPEC ')'</pre>
<p>If the current font has glyphs for CODEs<i> or matches with FONT-SPEC</i>, this rule succeeds and RULEs<i> are executed. Otherwise, this rule fails.</i></p>

<pre>COND-BLOCK ::= '(' 'cond' RULE + ')'</pre>
<p>This rule sequentially executes RULEs<i> until one succeeds. If no rule succeeds, this rule fails. Otherwise, it succeeds.</i></p>

<pre>OTF-SPEC ::= SYMBOL</pre>
<p>OTF-SPEC<i> is a symbol whose name specifies an instruction to the OTF driver. The name has the following syntax.</i></p>

<pre>  OTF-SPEC-NAME ::= ':otf=' SCRIPT LANGSYS ? GSUB-FEATURES ? GPOS-FEATURES ?
  SCRIPT ::= SYMBOL
  LANGSYS ::= '/' SYMBOL
  GSUB-FEATURES ::= '=' FEATURE-LIST ?
  GPOS-FEATURES ::= '+' FEATURE-LIST ?
  FEATURE-LIST ::= ( SYMBOL ',' ) * [ SYMBOL | '*' ].fi</pre>
<pre>Each SYMBOL<i> specifies a tag name defined in the OpenType specification.</i></pre>
<pre>For SCRIPT<i>, SYMBOL</i> specifies a Script tag name (e.g. deva for Devanagari).</pre>
<pre>For LANGSYS<i>, SYMBOL</i> specifies a Language System tag name. If LANGSYS<i> is omitted, the Default Language System table is used.</i></pre>
<pre>For GSUB-FEATURES<i>, each SYMBOL</i> in FEATURE-LIST<i> specifies a GSUB Feature tag name to apply. '*' is allowed as the last item to specify all remaining features. If SYMBOL</i> is preceded by '~' and the last item is '*', SYMBOL<i> is excluded from the features to apply. If no SYMBOL</i> is specified, no GSUB feature is applied. If GSUB-FEATURES<i> itself is omitted, all GSUB features are applied.</i></pre>
<pre>When OTF-SPEC<i> appears in a FONT-SPEC</i>, FEATURE-LIST<i> specifies features that the font must have (or must not have if preceded by '~'), and the last'*', even if exists, has no meaning.</i></pre>
<pre>The specification of GPOS-FEATURES<i> is analogous to that of GSUB-FEATURES</i>.</pre>
<pre>Please note that all the tags above must be 4 ASCII printable characters.</pre>
<pre>See the following page for the OpenType specification.
 http://www.microsoft.com/typography/otspec/default.htm</pre>
<pre>COMBINING ::= SYMBOL</pre>
<p>COMBINING<i> is a symbol whose name specifies how to combine the next glyph with the previous one. This rule sets the default combining-spec to an integer code that is unique to the symbol name. The name has the following syntax.</i></p>

<pre>  COMBINING-NAME ::= VPOS HPOS OFFSET VPOS HPOS
  VPOS ::= 't' | 'c' | 'b' | 'B'
  HPOS ::= 'l' | 'c' | 'r'
  OFFSET :: = '.' | XOFF | YOFF XOFF ?
  XOFF ::= ('&lt;' | '&gt;') INTEGER ?
  YOFF ::= ('+' | '-') INTEGER ?</pre>
<p>VPOS<i> and HPOS</i> specify the vertical and horizontal positions as described below.</p>

<pre>                                POINT VPOS HPOS
                                ----- ---- ----
    0----1----2 &lt;---- top       0     t    l
    |         |                 1     t    c
    |         |                 2     t    r
    |         |                 3     B    l
    9   10   11 &lt;---- center    4     B    c
    |         |                 5     B    r
  --3----4----5-- &lt;-- baseline  6     b    l
    |         |                 7     b    c
    6----7----8 &lt;---- bottom    8     b    r
                                9     c    l
    |    |    |                10     c    c
  left center right            11     c    r</pre>
<p>The left figure shows 12 reference points of a glyph by numbers 0 to</p>
<dl> 
<dt>11.</dt> 
<dd>The rectangle 0-6-8-2 is the bounding box of the glyph, the positions 3, 4, and 5 are on the baseline, 9-11 are on the vertical center of the box, 0-2 and 6-8 are on the top and on the bottom respectively. 1, 10, 4, and 7 are on the horizontal center of the box.</dd>
</dl>
<p>The right table shows how those reference points are specified by a pair of VPOS<i> and HPOS</i>.</p>
<p>The first VPOS<i> and HPOS</i> in the definition of COMBINING-NAME<i> specify the reference point of the previous glyph, and the second VPOS</i> and HPOS<i> specify that of the next glyph. The next glyph is drawn so that these two reference points align.</i></p>
<p>OFFSET<i> specifies the way of alignment in detail. If it is '.', the reference points are on the same position.</i></p>
<p>XOFF<i> specifies how much the X position of the reference point of the next glyph should be shifted to the left ('&lt;') or right ('&gt;') from the previous reference point.</i></p>
<p>YOFF<i> specifies how much the Y position of the reference point the next glyph should be shifted upward ('+') or downward ('-') from the previous reference point.</i></p>
<p>In both cases, INTEGER<i> is the amount of shift expressed as a percentage of the font size, i.e., if INTEGER</i> is 10, it means 10% (1/10) of the font size. If INTEGER<i> is omitted, it is assumed that 5 is specified.</i></p>
<p>Once the next glyph is combined with the previous one, they are treated as a single combined glyph.</p>

<pre>MACRO-NAME ::= SYMBOL</pre>
<p>MACRO-NAME<i> is a symbol that appears in one of MACRO-DEF</i>. It is exapanded to the sequence of the corresponding RULEs<i>.</i></p> <h2>CONTEXT DEPENDENT BEHAVIOR</h2>
<p>So far, it has been assumed that each sequence, which is drawn with a specific font, is context free, i.e. not affected by the glyphs preceding or following that sequence. This is true when sequence S1 is drawn with font F1 while the preceding sequence S0 unconditionally requires font F0.</p>

<pre>  sequence                              S0      S1
  currently used font                   F0      F1
  usable font(s)                        F0      F1</pre>
<p>Sometimes, however, a clear separation of sequences is not possible. Suppose that the preceding sequence S0 can be drawn not only with F0 but also with F1.</p>

<pre>  sequence                              S0      S1
  currently used font                   F0      F1
  usable font(s)                        F0,F1   F1</pre>
<p>In this case, glyphs used to draw the preceding S0 may affect glyph generation of S1. Therefore it is necessary to access information about S0, which has already been processed, when processing S1. Generation rules in the first stage (only in the first stage) accept a special regular expression to access already processed parts.</p>

<pre>  &quot;RE0 RE1&quot;</pre>
<p>RE0<i> and RE1</i> are regular expressions that match the preceding sequence S0 and the following sequence S1, respectively.</p>
<p>Pay attention to the space between the two regular expressions. It represents the special category ' ' (see above). Note that the regular expression above belongs to glyph generation rules using font F1, therefore not only RE1 but also RE0 must be expressed with the categories for F1. This means when the preceding sequence S0 cannot be expressed with the categories for F1 (as in the first example above) generation rules having these patterns never match.</p> <h2>SEE ALSO</h2>
<p><b>mdbGeneral(5)</b>, <b>FLTs provided by the m17n database</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
