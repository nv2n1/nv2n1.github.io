---

title: "acpihelp(1)"
name: "acpihelp"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpihelp/"
description: "acpihelp – ACPI help utility"
---

<p>acpihelp – ACPI help utility</p> <h2>SYNOPSIS</h2>
<pre><code>acpihelp &lt;option&gt;... [&lt;name-prefix&gt;|&lt;hex-value&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>acpihelp</b> command. The option list is taken from the acpihelp interactive help.</p>
<p><b>acpihelp</b> provides descriptive text for AML and ASL keywords, methods, and opcodes.</p>
<p>Much more detailed documentation may be found at http://www.acpica.org/documentation/.</p>
<p>If neither a &lt;name-prefix&gt; or a &lt;hex-value&gt; is provided, <b>acpihelp</b> will do the logical equivalent of a &quot;display all.&quot;</p>
<p>A default search (that is, a search with no options) and a &lt;name-prefix&gt; can mean two different things: (1) if &lt;name-prefix&gt; does not start with an underscore, find ASL operator names, or (2) if &lt;name-prefix&gt; does start with an underscore, find ASL predefined method names.</p>
 <h2>OPTIONS</h2> <h3>ACPI Names and Symbols</h3>
<dl> 
<dt><b>-k [&lt;name-prefix&gt;]</b></dt> 
<dd>Find/Display ASL non-operator keyword(s)</dd> 
<dt><b>-m [&lt;name-prefix&gt;]</b></dt> 
<dd>Find/Display AML opcode name(s)</dd> 
<dt><b>-p [&lt;name-prefix&gt;]</b></dt> 
<dd>Find/Display ASL predefined method name(s)</dd> 
<dt><b>-s [&lt;name-prefix&gt;]</b></dt> 
<dd>Find/Display ASL operator name(s)  </dd>
</dl> <h3>ACPI Values</h3>
<dl> 
<dt><b>-e [&lt;hex-value&gt;]</b></dt> 
<dd>Decode ACPICA exception code</dd> 
<dt><b>-i</b></dt> 
<dd>Display known ACPI Device IDs (_HID)</dd> 
<dt><b>-i [&lt;hex-value&gt;]</b></dt> 
<dd>Decode hex AML opcode  </dd>
</dl> <h2>AUTHOR</h2>
<p>acpihelp was written by Robert Moore &lt;robert.moore@intel.com&gt;.</p>
<p>This manual page was written by Al Stone &lt;ahs3@redhat.com&gt; for the Fedora project (but may be used by others).</p>
