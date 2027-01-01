---
title: "Text::LineFold(3)"
name: "text-linefold"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-linefold/"
description: "Text::LineFold – Line Folding for Plain Text"
---

<p>Text::LineFold – Line Folding for Plain Text</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::LineFold;
    $lf = Text::LineFold-&gt;new();
    
    # Fold lines
    $folded = $lf-&gt;fold($string, 'PLAIN');
    $indented = $lf-&gt;fold(' ' x 8, ' ' x 4, $string);
    # Unfold lines
    $unfolded = $lf-&gt;unfold($string, 'FIXED');</code></pre><h2>DESCRIPTION</h2>
<p>Text::LineFold folds or unfolds lines of plain text. As it mainly focuses on plain text e-mail messages, RFC 3676 flowed format is also supported.</p> <h3>Public Interface</h3>
<dl> 
<dt>new ([KEY =&gt; VALUE, ...])</dt> 
<dd><i>Constructor</i>. About KEY =&gt; VALUE pairs see config method.</dd> 
<dt>$self-&gt;config (KEY)</dt> 
 
<dt>$self-&gt;config ([KEY =&gt; VAL, ...])</dt> 
<dd><i>Instance method</i>. Get or update configuration. Following KEY =&gt; VALUE pairs may be specified.</dd>
</dl> <dl> 
<dt>Charset =&gt; CHARSET</dt> 
<dd>Character set that is used to encode string. It may be string or MIME::Charset object. Default is &quot;UTF-8&quot;.</dd> 
<dt>Language =&gt; LANGUAGE</dt> 
<dd>Along with Charset option, this may be used to define language/region context. Default is &quot;XX&quot;. See also &quot;Context&quot; in Unicode::LineBreak option.</dd> 
<dt>Newline =&gt; STRING</dt> 
<dd>String to be used for newline sequence. Default is &quot;\n&quot;.</dd> 
<dt>OutputCharset =&gt; CHARSET</dt> 
<dd>Character set that is used to encode result of <b>fold()</b>/<b>unfold()</b>. It may be string or MIME::Charset object. If a special value &quot;_UNICODE_&quot; is specified, result will be Unicode string. Default is the value of Charset option.</dd> 
<dt>TabSize =&gt; NUMBER</dt> 
<dd>Column width of tab stops. When 0 is specified, tab stops are ignored. Default is 8.</dd> 
<dt>BreakIndent</dt> 
 
<dt>CharMax</dt> 
 
<dt>ColMax</dt> 
 
<dt>ColMin</dt> 
 
<dt>ComplexBreaking</dt> 
 
<dt>EAWidth</dt> 
 
<dt>HangulAsAL</dt> 
 
<dt>LBClass</dt> 
 
<dt>LegacyCM</dt> 
 
<dt>Prep</dt> 
 
<dt>Urgent</dt> 
<dd>See &quot;Options&quot; in Unicode::LineBreak.</dd>
</dl> 
<dl> 
<dt>$self-&gt;fold (STRING, [METHOD])</dt> 
 
<dt>$self-&gt;fold (INITIAL_TAB, SUBSEQUENT_TAB, STRING, ...)</dt> 
<dd><i>Instance method</i>. <b>fold()</b> folds lines of string STRING and returns it. Surplus SPACEs and horizontal tabs at end of line are removed, newline sequences are replaced by that specified by Newline option and newline is appended at end of text if it does not exist. Horizontal tabs are treated as tab stops according to TabSize option. <p>By the first style, following options may be specified for METHOD argument.</p> </dd>
</dl> <dl> 
<dt>&quot;FIXED&quot;</dt> 
<dd>Lines preceded by &quot;&gt;&quot; won't be folded. Paragraphs are separated by empty line.</dd> 
<dt>&quot;FLOWED&quot;</dt> 
<dd>&quot;Format=Flowed; DelSp=Yes&quot; formatting defined by RFC 3676.</dd> 
<dt>&quot;PLAIN&quot;</dt> 
<dd>Default method. All lines are folded.</dd>
</dl> <p>Second style is similar to &quot;<b>wrap()</b>&quot; in Text::Wrap. All lines are folded. INITIAL_TAB is inserted at beginning of paragraphs and SUBSEQUENT_TAB at beginning of other broken lines.</p> <dl> 
<dt>$self-&gt;unfold (STRING, METHOD)</dt> 
<dd>Conjunct folded paragraphs of string STRING and returns it. <p>Following options may be specified for METHOD argument.</p> </dd>
</dl> <dl> 
<dt>&quot;FIXED&quot;</dt> 
<dd>Default method. Lines preceded by &quot;&gt;&quot; won't be conjuncted. Treat empty line as paragraph separator.</dd> 
<dt>&quot;FLOWED&quot;</dt> 
<dd>Unfold &quot;Format=Flowed; DelSp=Yes&quot; formatting defined by RFC 3676.</dd> 
<dt>&quot;FLOWEDSP&quot;</dt> 
<dd>Unfold &quot;Format=Flowed; DelSp=No&quot; formatting defined by RFC 3676.</dd>
</dl>  <h2>BUGS</h2>
<p>Please report bugs or buggy behaviors to developer.</p>
<p>CPAN Request Tracker: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Unicode-LineBreak&gt;.</p> <h2>VERSION</h2>
<p>Consult $VERSION variable.</p> <h2>SEE ALSO</h2>
<p>Unicode::LineBreak, Text::Wrap.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2009-2012 Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
