---
title: "LaTeXML::Core::KeyVal(3)"
name: "latexml-core-keyval"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-keyval/"
description: "\"LaTeXML::Core::KeyVal\" – Key-Value Definitions in LaTeXML"
---

<p>&quot;LaTeXML::Core::KeyVal&quot; – Key-Value Definitions in LaTeXML</p> <h2>DESCRIPTION</h2>
<p>Provides an interface to define and access KeyVal definition. Used in conjunction with &quot;LaTeXML::Core::KeyVals&quot; to fully implement KeyVal pairs. It extends LaTeXML::Common::Object.</p> <h3>Exposed Methods</h3>
<dl> 
<dt>&quot;DefKeyVal(<i>keyset</i>, <i>key</i>, <i>type</i>, <i>default</i>, <i>%options</i>); &quot;</dt> 
<dd>Defines a new KeyVal Parameter in the given <i>keyset</i>, <i>key</i> and with optional prefix <i>option{prefix}</i>. For descriptions of further parameters, see <i>LaTeXML::Core::KeyVal::define</i>.</dd> 
<dt>&quot;HasKeyVal(<i>prefix</i>, <i>keyset</i>, <i>key</i>); &quot;</dt> 
<dd>Checks if the given KeyVal pair exists.</dd> 
<dt>&quot;DisableKeyVal(<i>prefix</i>, <i>keyset</i>, <i>key</i>); &quot;</dt> 
<dd>Disables the given KeyVal so that it can not be used.</dd>
</dl> <h3>Constructors</h3>
<dl> 
<dt>&quot;&lt;LaTeXML::Core::KeyVal-&quot;new(<i>preset</i>, <i>keyset</i>, <i>key</i>); &gt;&gt;</dt> 
<dd>Creates a new <i>KeyVal</i> object. This serves as a simple reference to the given KeyVal object, regardless of its existence or not.</dd>
</dl> <h3>KeyVal Key Definition</h3>
<dl> 
<dt>&quot;$keyval-&gt;define($type, $default, %options);&quot;</dt> 
<dd>(Re-)defines this Key of kind 'kind'. Defines a keyword <i>key</i> used in keyval arguments for the set <i>keyset</i> and, and if the option <i>code</i> is given, defines appropriate macros when used with the <i>keyval</i> package (or extensions thereof). <p>If <i>type</i> is given, it defines the type of value that must be supplied, such as 'Dimension'. If <i>default</i> is given, that value will be used when <i>key</i> is used without an equals and explicit value in a keyvals argument.</p> <p>A <i>scope</i> option can be given, which can be used to defined the key-value pair globally instead of in the current scope.</p> <p>Several more <i>option</i>s can be given. These implement the behaviour of the xkeyval package.</p> <p>The <i>prefix</i> parameter can be used to configure a custom prefix for the macros to be defined. The <i>kind</i> parameter can be used to configure special types of xkeyval pairs.</p> <p>The 'ordinary' kind behaves like a normal keyval parameter.</p> <p>The 'command' kind defines a command key, that when run stores the value of the key in a special macro, which can be further specefied by the <i>macroprefix</i> option.</p> <p>The 'choice' kind defines a choice key, which takes additional options <i>choices</i> (to specify which choices are valid values), <i>mismatch</i> (to be run if an invalid choice is made) and <i>bin</i> (see xkeyval documentation for details).</p> <p>The 'boolean' kind defines a special choice key that takes possible values true and false, and defines a new Conditional according to the assumed value. The name of this conditional can be specified with the <i>macroprefix</i> option.</p> <p>The kind parameter only takes effect when <i>code</i> is given, otherwise only meta-data is stored.</p> </dd> 
<dt>&quot;$keyval-&gt;defineOrdinary($code);&quot;</dt> 
<dd>Helper function to define $STATE necessary for an ordinary key.</dd> 
<dt>&quot;$keyval-&gt;defineCommand($code, $macroprefix);&quot;</dt> 
<dd>Helper function to define $STATE necessary for a command key.</dd> 
<dt>&quot;$keyval-&gt;defineChoice($code, $mismatch, $choices, $normalize, $bin);&quot;</dt> 
<dd>Helper function to define $STATE necessary for an choice key.</dd> 
<dt>&quot;$keyval-&gt;defineBoolean($code, $mismatch, $macroprefix);&quot;</dt> 
<dd>Helper function to define $STATE necessary for a boolean key.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tom Wiesing &lt;tom.wiesing@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
