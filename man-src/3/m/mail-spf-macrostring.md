---
title: "Mail::SPF::MacroString(3)"
name: "mail-spf-macrostring"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-macrostring/"
description: "Mail::SPF::MacroString – SPF record macro string class"
---

<p>Mail::SPF::MacroString – SPF record macro string class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<h3>Providing the expansion context early</h3><pre><code>    use Mail::SPF::MacroString;
    my $macrostring = Mail::SPF::MacroString-&gt;new(
        text    =&gt; '%{ir}.%{v}._spf.%{d2}',
        server  =&gt; $server,
        request =&gt; $request
    );
    my $expanded = $macrostring-&gt;expand;</code></pre><h3>Providing the expansion context late</h3><pre><code>    use Mail::SPF::MacroString;
    my $macrostring = Mail::SPF::MacroString-&gt;new(
        text    =&gt; '%{ir}.%{v}._spf.%{d2}'
    );
    my $expanded1 = $macrostring-&gt;expand($server, $request1);
    $macrostring-&gt;context($server, $request2);
    my $expanded2 = $macrostring-&gt;expand;</code></pre><h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::MacroString</b> represents a macro string that can be expanded to a plain string in the context of an SPF request.</p> <h3>Constructor</h3>
<p>The following constructor is provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::MacroString</i></dt> 
<dd>Creates a new SPF record macro string object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>text</b></dt> 
<dd><i>Required</i>. The unexpanded text of the new macro string.</dd> 
<dt><b>server</b></dt> 
<dd>The <i>Mail::SPF::Server</i> object that is to be used when expanding the macro string. A server object need not be attached statically to the macro string; it can be specified dynamically when calling the &quot;expand&quot; method.</dd> 
<dt><b>request</b></dt> 
<dd>The <i>Mail::SPF::Request</i> object that is to be used when expanding the macro string. A request object need not be attached statically to the macro string; it can be specified dynamically when calling the &quot;expand&quot; method.</dd> 
<dt><b>is_explanation</b></dt> 
<dd>A <i>boolean</i> denoting whether the macro string is an explanation string obtained via an &quot;exp&quot; modifier. If <b>true</b>, the &quot;c&quot;, &quot;r&quot;, and &quot;t&quot; macros may appear in the macro string, otherwise they may not, and if they do, a <i>Mail::SPF::EInvalidMacro</i> exception will be thrown when the macro string is expanded. Defaults to <b>false</b>.</dd>
</dl>  <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b>: returns <i>string</i></dt> 
<dd>Returns the unexpanded text of the macro string.</dd> 
<dt><b>context($server, </b><b>$request</b><b>)</b>: throws <i>Mail::SPF::EOptionRequired</i></dt> 
<dd>Attaches the given <i>Mail::SPF::Server</i> and <i>Mail::SPF::Request</i> objects as the context for the macro string.</dd> 
<dt><b>expand</b>: returns <i>string</i>; throws <i>Mail::SPF::EMacroExpansionCtxRequired</i>, <i>Mail::SPF::EInvalidMacroString</i>, <i>Mail::SPF::Result::PermError</i></dt> 
 
<dt><b>expand($server, </b><b>$request</b><b>)</b>: returns <i>string</i>; throws <i>Mail::SPF::EMacroExpansionCtxRequired</i>, <i>Mail::SPF::EInvalidMacroString</i>, <i>Mail::SPF::Result::PermError</i></dt> 
<dd>Expands the text of the macro string using either the context specified through an earlier call to the context() method, or the given context, and returns the resulting string. See RFC 4408, 8, for how macros are expanded.</dd> 
<dt><b>is_explanation</b>: returns <i>boolean</i></dt> 
<dd>Returns <b>true</b> if the macro string is an explanation string obtained via an &quot;exp&quot; modifier. See the description of the &quot;new&quot; constructor's &quot;is_explanation&quot; option.</dd> 
<dt><b>stringify</b>: returns <i>string</i></dt> 
<dd>Returns the expanded text of the macro string if a context is attached to the object. Returns the unexpanded text otherwise. You can simply use a Mail::SPF::MacroString object as a string for the same effect, see &quot;OVERLOADING&quot;.</dd>
</dl> <h2>OVERLOADING</h2>
<p>If a Mail::SPF::MacroString object is used as a <i>string</i>, the &quot;stringify&quot; method is used to convert the object into a string.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Server, Mail::SPF::Request</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
