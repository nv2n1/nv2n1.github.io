---
title: "LaTeXML::Core::State(3)"
name: "latexml-core-state"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-state/"
description: "\"LaTeXML::Core::State\" – stores the current state of processing."
---

<p>&quot;LaTeXML::Core::State&quot; – stores the current state of processing.</p> <h2>DESCRIPTION</h2>
<p>A &quot;LaTeXML::Core::State&quot; object stores the current state of processing. It recording catcodes, variables values, definitions and so forth, as well as mimicking TeX's scoping rules.</p> <h3>Access to State and Processing</h3>
<dl> 
<dt>&quot;$STATE-&gt;getStomach;&quot;</dt> 
<dd>Returns the current Stomach used for digestion.</dd> 
<dt>&quot;$STATE-&gt;getModel;&quot;</dt> 
<dd>Returns the current Model representing the document model.</dd>
</dl> <h3>Scoping</h3>
<p>The assignment methods, described below, generally take a $scope argument, which determines how the assignment is made. The allowed values and their implications are:</p>

<pre> global   : global assignment.
 local    : local assignment, within the current grouping.
 undef    : global if \global preceded, else local (default)
 &lt;name&gt;   : stores the assignment in a `scope' which
            can be loaded later.
</pre>
<p>If no scoping is specified, then the assignment will be global if a preceding &quot;\global&quot; has set the global flag, otherwise the value will be assigned within the current grouping.</p>
<dl> 
<dt>&quot;$STATE-&gt;pushFrame;&quot;</dt> 
<dd>Starts a new level of grouping. Note that this is lower level than &quot;\bgroup&quot;; See LaTeXML::Core::Stomach.</dd> 
<dt>&quot;$STATE-&gt;popFrame;&quot;</dt> 
<dd>Ends the current level of grouping. Note that this is lower level than &quot;\egroup&quot;; See LaTeXML::Core::Stomach.</dd> 
<dt>&quot;$STATE-&gt;setPrefix($prefix);&quot;</dt> 
<dd>Sets a prefix (eg. &quot;global&quot; for &quot;\global&quot;, etc) for the next operation, if applicable.</dd> 
<dt>&quot;$STATE-&gt;clearPrefixes;&quot;</dt> 
<dd>Clears any prefixes.</dd>
</dl> <h3>Values</h3>
<dl> 
<dt>&quot;$value = $STATE-&gt;lookupValue($name);&quot;</dt> 
<dd>Lookup the current value associated with the the string $name.</dd> 
<dt>&quot;$STATE-&gt;assignValue($name,$value,$scope);&quot;</dt> 
<dd>Assign $value to be associated with the the string $name, according to the given scoping rule. <p>Values are also used to specify most configuration parameters (which can therefore also be scoped). The recognized configuration parameters are:</p>  <pre> STRICT            : whether errors (eg. undefined macros)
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
<dt>&quot;$STATE-&gt;pushValue($name,$value);&quot;</dt> 
<dd>This is like &quot;-&gt;assign&quot;, but pushes a value onto the end of the stored value, which should be a LIST reference. Scoping is not handled here (yet?), it simply pushes the value onto the last binding of $name.</dd> 
<dt>&quot;$boole = $STATE-&gt;isValuebound($type,$name,$frame);&quot;</dt> 
<dd>Returns whether the value $name is bound. If $frame is given, check whether it is bound in the $frame-th frame, with 0 being the top frame.</dd>
</dl> <h3>Category Codes</h3>
<dl> 
<dt>&quot;$value = $STATE-&gt;lookupCatcode($char);&quot;</dt> 
<dd>Lookup the current catcode associated with the the character $char.</dd> 
<dt>&quot;$STATE-&gt;assignCatcode($char,$catcode,$scope);&quot;</dt> 
<dd>Set $char to have the given $catcode, with the assignment made according to the given scoping rule. <p>This method is also used to specify whether a given character is active in math mode, by using &quot;math:$char&quot; for the character, and using a value of 1 to specify that it is active.</p> </dd>
</dl> <h3>Definitions</h3>
<dl> 
<dt>&quot;$defn = $STATE-&gt;lookupMeaning($token);&quot;</dt> 
<dd>Get the &quot;meaning&quot; currently associated with $token, either the definition (if it is a control sequence or active character) <br/> or the token itself if it shouldn't be executable. (See LaTeXML::Core::Definition)</dd> 
<dt>&quot;$STATE-&gt;assignMeaning($token,$defn,$scope);&quot;</dt> 
<dd>Set the definition associated with $token to $defn. If $globally is true, it makes this the global definition rather than bound within the current group. (See LaTeXML::Core::Definition, and LaTeXML::Package)</dd> 
<dt>&quot;$STATE-&gt;installDefinition($definition, $scope);&quot;</dt> 
<dd>Install the definition into the current stack frame under its normal control sequence.</dd>
</dl> <h3>Named Scopes</h3>
<p>Named scopes can be used to set variables or redefine control sequences within a scope other than the standard TeX grouping. For example, the LaTeX implementation will automatically activate any definitions that were defined with a named scope of, say &quot;section:4&quot;, during the portion of the document that has the section counter equal to 4. Similarly, a scope named &quot;label:foo&quot; will be activated in portions of the document where &quot;\label{foo}&quot; is in effect.</p>
<dl> 
<dt>&quot;$STATE-&gt;activateScope($scope);&quot;</dt> 
<dd>Installs any definitions that were associated with the named $scope. Note that these are placed in the current grouping frame and will disappear when that grouping ends.</dd> 
<dt>&quot;$STATE-&gt;deactivateScope($scope);&quot;</dt> 
<dd>Removes any definitions that were associated with the named $scope. Normally not needed, since a scopes definitions are locally bound anyway.</dd> 
<dt>&quot;$sp = $STATE-&gt;convertUnit($unit);&quot;</dt> 
<dd>Converts a TeX unit of the form '10em' (or whatever TeX unit) into scaled points. (Defined here since in principle it could track the size of ems and so forth (but currently doesn't))</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
