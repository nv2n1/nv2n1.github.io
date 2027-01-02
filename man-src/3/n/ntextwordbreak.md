---
title: "ntextWordBreak(3)"
name: "ntextwordbreak"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ntextwordbreak/"
description: "ntextWordBreak – ntext Word Boundary Detection for the Text Widget"
---

<p>ntextWordBreak – ntext Word Boundary Detection for the Text Widget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5-</p><p>package require Tk 8.5-</p><p>package require ntext ?1.0?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ntext</b> package provides a binding tag named <i>Ntext</i> for use by text widgets in place of the default <i>Text</i> binding tag.</p>
<p>Navigation and selection in a text widget require the detection of words and their boundaries. The word boundary detection facilities provided by Tcl/Tk through the <i>Text</i> binding tag are limited because they define only one class of &quot;word&quot; characters and one class of &quot;non-word&quot; characters. The <i>Ntext</i> binding tag uses more general rules for word boundary detection, that define <i>two</i> classes of &quot;word&quot; characters and one class of &quot;non-word&quot; characters.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>The behaviour of <i>Ntext</i> may be configured application-wide by setting the values of a number of namespace variables. One of these is relevant to word boundary detection:</p>
<p><b>::ntext::classicWordBreak</b></p>
<ul> <li><b>0</b> - (default value) selects <i>Ntext</i> behaviour, i.e. platform-independent, two classes of word characters and one class of non-word characters.</li> <li><b>1</b> - selects classic <i>Text</i> behaviour, i.e. platform-dependent, one class of word characters and one class of non-word characters</li> <li>After changing this value, <i>Ntext</i> 's regexp matching patterns should be recalculated. See <b>FUNCTIONS</b> for details and advanced configuration options.</li>
</ul>  <h2>VARIABLES (ADVANCED USE)</h2>
<p><b>::ntext::tcl_match_wordBreakAfter</b></p>
<p><b>::ntext::tcl_match_wordBreakBefore</b></p>
<p><b>::ntext::tcl_match_endOfWord</b></p>
<p><b>::ntext::tcl_match_startOfNextWord</b></p>
<p><b>::ntext::tcl_match_startOfPreviousWord</b></p>
<p>These variables hold the regexp patterns that are used by <i>Ntext</i> to search for word boundaries. If they are changed, subsequent searches are immediately altered. In many situations, it it unnecessary to alter the values of these variables directly: instead call one of the functions <b>::ntext::initializeMatchPatterns</b>, <b>::ntext::createMatchPatterns</b>.</p>
<p>In the <i>Text</i> binding tag one can change the search rules by changing the values of the global variables <b>tcl_wordchars</b> and <b>tcl_nonwordchars</b>. The equivalent operation in the <i>Ntext</i> binding tag is to call <b>::ntext::createMatchPatterns</b> with appropriate arguments.</p> <h2>FUNCTIONS (ADVANCED USE)</h2>
<p>If a simple regexp search should prove insufficient, the following functions (analogous to the Tcl/Tk core's <b>tcl_wordBreakAfter</b> etc) may be replaced by the developer:</p>
<p><b>ntext::new_wordBreakAfter</b></p>
<p><b>ntext::new_wordBreakBefore</b></p>
<p><b>ntext::new_endOfWord</b></p>
<p><b>ntext::new_startOfNextWord</b></p>
<p><b>ntext::new_startOfPreviousWord</b></p> <h2>FUNCTIONS</h2>
<p>Each function calculates the five regexp search patterns that define the word boundary searches. These values are stored in the namespace variables listed above.</p>
<p><b>::ntext::initializeMatchPatterns</b></p>
<dl> 
<dt>•</dt> 
<dd>This function is called when <i>Ntext</i> is first used, and needs to be called again only if the script changes the value of either <b>::ntext::classicWordBreak</b> or <b>::tcl_platform(platform)</b>. The function is called with no arguments. It is useful when the desired search patterns are the default patterns for either the <i>Ntext</i> or <i>Text</i> binding tag, and so are implicitly specified by the values of <b>::ntext::classicWordBreak</b> and <b>::tcl_platform(platform)</b> alone.</dd>
</dl>
<p><b>::ntext::createMatchPatterns</b> <i>new_nonwordchars</i> <i>new_word1chars</i> ?new_word2chars?</p>
<dl> 
<dt>•</dt> 
<dd>This function is useful in a wider range of situations than <b>::ntext::initializeMatchPatterns</b>. It calculates the regexp search patterns for any case with one class of &quot;non-word&quot; characters and one or two classes of &quot;word&quot; characters. <p>Each argument should be a regexp expression defining a class of characters. An argument will usually be a bracket expression, but might alternatively be a class-shorthand escape, or a single character. The third argument may be omitted, or supplied as the empty string, in which case it is unused.</p> <p>The first argument is interpreted as the class of non-word characters; the second argument (and the third, if present) are classes of word characters. The classes should include all possible characters and will normally be mutually exclusive: it is often convenient to define one class as the negation of the other two.</p> </dd>
</dl> <h2>WORD BOUNDARY MATCHING</h2>
<p>The problem of word boundary selection is a vexed one, because text is used to represent a universe of different types of information, and there are no simple rules that are useful for all data types or for all purposes.</p>
<p><i>Ntext</i> attempts to improve on the facilities available in classic <i>Text</i> by providing facilities for more complex definitions of words (with three classes of characters instead of two).</p>
<p><i>What is a word? Why two classes of word?</i></p>
<p>When using the modified cursor keys &lt;Control-Left&gt; and &lt;Control-Right&gt; to navigate through a <i>Ntext</i> widget, the cursor is placed at the start of a word. A word is defined as a sequence of one or more characters from only one of the two defined &quot;word&quot; classes; it may be preceded by a character from the other &quot;word&quot; class or from the &quot;non-word&quot; class.</p>
<p>The double-click of mouse button 1 selects a word of text, where in this case a &quot;word&quot; may be as defined above, or alternatively may be a sequence of one or more characters from the &quot;non-word&quot; class of characters.</p>
<p>Traditionally Tcl has defined only one word class and one non-word class: on Windows, the non-word class is whitespace, and so alphanumerics and punctuation belong to the same class. On other platforms, punctuation is bundled with whitespace as &quot;non-word&quot; characters. In either case, the navigation and selection of text are unnecessarily coarse-grained, and sometimes give unhelpful results.</p>
<p>The use of three classes of characters might make selection too fine-grained; but in this case, holding down the <i>Shift</i> key and double-clicking another word is an excellent way to select a longer range of text (a useful binding that Tcl/Tk has long provided but which is missing in other systems).</p>
<p>As well as its defaults, <i>Ntext</i> permits the developer to define their own classes of characters, or to revert to the classic <i>Text</i> definitions, or to specify their own regexp matching patterns.</p> <h2>BUGS</h2>
<p>This version of <b>ntext</b> is intended to be compatible with all releases of <b>Tk</b> 8.5, 8.6, and 8.7, and with the branches <i>core-8-5-branch</i>, <i>core-8-6-branch</i>, and <i>trunk</i> in the source code repository for <b>Tk</b>. Any incompatibility with any of these versions, for any <b>Tk</b> windowing system, should be reported as a bug. Please report such in the category <i>ntext</i> of the <i>Tklib Trackers</i> [https://core.tcl-lang.org/tklib/reportlist].</p> <h2>EXAMPLE</h2>
<p>To use <i>Ntext</i> with Tcl/Tk's usual word-boundary detection rules:</p> <pre>package require ntext
text .t
bindtags .t {.t Ntext . all}
set ::ntext::classicWordBreak 1
::ntext::initializeMatchPatterns
</pre><p>See bindtags for more information.</p><p>To define a different set of word-boundary detection rules:</p> <pre>package require ntext
text .t
bindtags .t {.t Ntext . all}
::ntext::createMatchPatterns  {[[:space:][:cntrl:]]} {[[:punct:]]} {[^[:punct:][:space:][:cntrl:]]}
</pre><p>See regexp, re_syntax for more information.</p><h2>SEE ALSO</h2>
<p>bindtags, ntext, re_syntax, regexp, text</p> <h2>KEYWORDS</h2>
<p>bindtags, re_syntax, regexp, text</p>
