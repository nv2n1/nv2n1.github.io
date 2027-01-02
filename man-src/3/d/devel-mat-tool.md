---
title: "Devel::MAT::Tool(3)"
name: "devel-mat-tool"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool/"
description: "\"Devel::MAT::Tool\" – extend the ability of \"Devel::MAT\""
---

<p>&quot;Devel::MAT::Tool&quot; – extend the ability of &quot;Devel::MAT&quot;</p> <h2>DESCRIPTION</h2>
<p>The &quot;Devel::MAT::Tool::&quot; namespace provides a place to store plugins that extend the abilities of Devel::MAT. Such tools can be used to provide extra analysis or display capabilities on the UI. It can interact with the UI by calling methods in the Devel::MAT::UI package.</p>
<p>A tool should be placed in the namespace and provide an object class. It does not need to inherit from anything specific. Tools will be constructed lazily by the UI as requested by the user.</p> <h2>METHODS</h2>
<p>The following methods should provided on a tool class.</p> <h3>FOR_UI</h3>
<pre>  $display = CLASS-&gt;FOR_UI
</pre>
<p>If the tool should be displayed on the UI's &quot;Tools&quot; menu, this constant method should be provided to return a true value.</p> <h3>CMD</h3>
<pre>  $cname = CLASS-&gt;CMD
</pre>
<p>If the tool provides a named command for the commandline, this constant method should be provided to return its name.</p> <h3>AUTOLOAD_TOOL</h3>
<pre>  $load = CLASS-&gt;AUTOLOAD_TOOL( $pmat )
</pre>
<p>If the tool should be automatically loaded for the given file, this method should be provided to return a true value. This might be useful to provide extra analysis if the tool detects it can provide something useful; for example when the tool peeks inside objects of specific classes, and those classes are found in the file.</p> <h3>init_tool</h3>
<pre>  $tool-&gt;init_tool()
</pre>
<p>Performs any required initialisation, typically tasks such as further bulk analysis performed on the entire dumpfile heap.</p> <h3>init_ui</h3>
<pre>  $tool-&gt;init_ui( $ui )
</pre>
<p>Asks the tool to initialise any UI elements it may require, by calling methods on the given $ui. This may be an object, or the package name &quot;Devel::MAT::UI&quot; directly.</p> <h2>SVs</h2>
<p>Tools may, and are encouraged to where appropriate, add methods to the &quot;Devel::MAT::SV&quot; package to access results of analysis or perform other related activities. All SVs are implemented as blessed HASH references, and tools may use keys beginning &quot;tool_...&quot; in it. Key and method names should be namespaced appropriately according to the tool name, to avoid collisions.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
