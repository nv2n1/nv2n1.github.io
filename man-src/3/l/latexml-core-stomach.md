---
title: "LaTeXML::Core::Stomach(3)"
name: "latexml-core-stomach"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-stomach/"
description: "\"LaTeXML::Core::Stomach\" – digests tokens into boxes, lists, etc."
---

<p>&quot;LaTeXML::Core::Stomach&quot; – digests tokens into boxes, lists, etc.</p> <h2>DESCRIPTION</h2>
<p>&quot;LaTeXML::Core::Stomach&quot; digests tokens read from a LaTeXML::Core::Gullet (they will have already been expanded).</p>
<p>It extends LaTeXML::Common::Object.</p>
<p>There are basically four cases when digesting a LaTeXML::Core::Token:</p>
<dl> 
<dt>A plain character</dt> 
<dd>is simply converted to a LaTeXML::Core::Box recording the current LaTeXML::Common::Font.</dd> 
<dt>A primitive</dt> 
<dd>If a control sequence represents LaTeXML::Core::Definition::Primitive, the primitive is invoked, executing its stored subroutine. This is typically done for side effect (changing the state in the LaTeXML::Core::State), although they may also contribute digested material. As with macros, any arguments to the primitive are read from the LaTeXML::Core::Gullet.</dd> 
<dt>Grouping (or environment bodies)</dt> 
<dd>are collected into a LaTeXML::Core::List.</dd> 
<dt>Constructors</dt> 
<dd>A special class of control sequence, called a LaTeXML::Core::Definition::Constructor produces a LaTeXML::Core::Whatsit which remembers the control sequence and arguments that created it, and defines its own translation into &quot;XML&quot; elements, attributes and data. Arguments to a constructor are read from the gullet and also digested.</dd>
</dl> <h3>Digestion</h3>
<dl> 
<dt>&quot;$list = $stomach-&gt;digestNextBody;&quot;</dt> 
<dd>Return the digested LaTeXML::Core::List after reading and digesting a `body' from the its Gullet. The body extends until the current level of boxing or environment is closed.</dd> 
<dt>&quot;$list = $stomach-&gt;digest($tokens);&quot;</dt> 
<dd>Return the LaTeXML::Core::List resuting from digesting the given tokens. This is typically used to digest arguments to primitives or constructors.</dd> 
<dt>&quot;@boxes = $stomach-&gt;invokeToken($token);&quot;</dt> 
<dd>Invoke the given (expanded) token. If it corresponds to a Primitive or Constructor, the definition will be invoked, reading any needed arguments fromt he current input source. Otherwise, the token will be digested. A List of Box's, Lists, Whatsit's is returned.</dd> 
<dt>&quot;@boxes = $stomach-&gt;regurgitate;&quot;</dt> 
<dd>Removes and returns a list of the boxes already digested at the current level. This peculiar beast is used by things like \choose (which is a Primitive in TeX, but a Constructor in LaTeXML).</dd>
</dl> <h3>Grouping</h3>
<dl> 
<dt>&quot;$stomach-&gt;bgroup;&quot;</dt> 
<dd>Begin a new level of binding by pushing a new stack frame, and a new level of boxing the digested output.</dd> 
<dt>&quot;$stomach-&gt;egroup;&quot;</dt> 
<dd>End a level of binding by popping the last stack frame, undoing whatever bindings appeared there, and also decrementing the level of boxing.</dd> 
<dt>&quot;$stomach-&gt;begingroup;&quot;</dt> 
<dd>Begin a new level of binding by pushing a new stack frame.</dd> 
<dt>&quot;$stomach-&gt;endgroup;&quot;</dt> 
<dd>End a level of binding by popping the last stack frame, undoing whatever bindings appeared there.</dd>
</dl> <h3>Modes</h3>
<dl> 
<dt>&quot;$stomach-&gt;beginMode($mode);&quot;</dt> 
<dd>Begin processing in $mode; one of 'text', 'display-math' or 'inline-math'. This also begins a new level of grouping and switches to a font appropriate for the mode.</dd> 
<dt>&quot;$stomach-&gt;endMode($mode);&quot;</dt> 
<dd>End processing in $mode; an error is signalled if $stomach is not currently in $mode. This also ends a level of grouping.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
