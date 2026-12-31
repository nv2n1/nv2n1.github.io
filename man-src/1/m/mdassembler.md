---

title: "mdassembler(1)"
name: "mdassembler"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdassembler/"
description: "mdassembler – Compile documentation for use in monodoc browser"
---

<p>mdassembler – Compile documentation for use in monodoc browser</p> <h2>SYNOPSIS</h2>
<pre><code>mdassembler OPTIONS* DIRS+</code></pre><h2>DESCRIPTION</h2>
<p><i>mdassembler</i> has been obsoleted by <b><a href="/docs/linux/man/1-mdoc/">mdoc</a></b>(1). See the <b><a href="/docs/linux/man/1-mdoc-assemble/">mdoc-assemble</a></b>(1) man page.</p>
<p><i>mdassembler</i> is a program that creates <i>.tree</i> and <i>.zip</i> files for use in the <b>monodoc</b> documentation browser.</p>
<p>The <i>.tree</i> and <i>.zip</i> files are copied into monodoc's <i>sources</i> directory, and reside with a <i>.source</i> file which is used by <b>monodoc</b> to specify where the documentation should be displayed. The <i>.source</i> file's <i>/monodoc/source/@basefile</i> attribute specifies the filename prefix for the documentation files. This must be the same prefix as used with the <b>--out</b> parameter.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--ecma</i></dt> 
<dd>The documentation found within <i>DIRS</i> is in the Mono ECMA documentation format. See the <b>Mono ECMA Documentation Format</b> section below.</dd> 
<dt><i>--ecmaspec</i></dt> 
<dd>The documentation found within <i>DIRS</i> is in the ECMA Specification documentation format. See the <b>Mono ECMA Specification Documentation Format</b> section below.</dd> 
<dt><i>--error</i></dt> 
<dd>The documentation found within <i>DIRS</i> is in &quot;error&quot; format. See the <b>Error Documentation Format</b> section below.</dd> 
<dt><i>--help</i></dt> 
<dd>Show program argument information.</dd> 
<dt><i>--man</i></dt> 
<dd>The documentation found within <i>DIRS</i> is in man page format. See the <b>Man Page Documentation Format</b> section below.</dd> 
<dt><i>-o, --out PREFIX</i></dt> 
<dd>Specify the output file prefix. <b>mdassembler</b> creates the files <i>PREFIX.zip</i> and <i>PREFIX.tree</i> .</dd> 
<dt><i>--simple</i></dt> 
<dd>The documentation found within <i>DIRS</i> is in &quot;simple&quot; format. See the <b>Simple Documentation Format</b> section below.</dd> 
<dt><i>--xhtml, --hb</i></dt> 
<dd>The documentation found within <i>DIRS</i> is in XHTML format. See the <b>XHTML Documentation Format</b> section below.</dd>
</dl> <h2>FORMATS</h2>
<p>The following documentation formats are supported:</p> <h3>Mono ECMA Documentation Format</h3>
<p>An XML documentation format with one file per type.</p>
<p>See the <b><a href="/docs/linux/man/5-mdoc/">mdoc</a></b>(5) man page for more information.</p> <h3>Mono ECMA Specification Documentation Format</h3>
<p>This is not the format you're looking for.</p>
<p>This is the format used to represent the ECMA-334 (C#) standard within <b>monodoc</b>. It is not used to display class library documentation; for class library documentation, use the <b>--ecma</b> format.</p> <h3>Error Documentation Format</h3>
<p>Used to present detailed error messages, and is used in <b>monodoc</b>'s &quot;C# Compiler Error Reference&quot; tree. <i>DIRS</i> is not a directory, but is instead a configuration file, containing the XML:</p>

<pre>    &lt;ErrorProviderConfig&gt;
        &lt;FilesPath&gt;../../mcs/errors&lt;/FilesPath&gt;
        &lt;Match&gt;cs????*.cs&lt;/Match&gt;
        &lt;ErrorNumSubstringStart&gt;2&lt;/ErrorNumSubstringStart&gt;
        &lt;ErrorNumSubstringLength&gt;4&lt;/ErrorNumSubstringLength&gt;
        &lt;FriendlyFormatString&gt;CS{0:0###}&lt;/FriendlyFormatString&gt;
    &lt;/ErrorProviderConfig&gt;</pre>
<p><i>/ErrorProviderConfig/FilesPath</i> specifies where to look for files, <i>/ErrorProviderConfig/Match</i> specifies the filename pattern to look for within <i>/ErrorProviderConfig/FilesPath</i>, <i>/ErrorProviderConfig/ErrorNumSubstringStart</i> and <i>/ErrorProviderConfig/ErrorNumSubstringLength</i> control which portion of the filename is used as the error number, and <i>/ErrorProviderConfig/FriendlyFormatString</i> controls how the formatting/display of the node in the <b>monodoc</b> tree.</p>
<p>For each file found, it is converted to HTML with C# syntax coloring applied.</p> <h3>Simple Documentation Format</h3>
<p>Converts text files into HTML by translating each newline into an HTML <i>&lt;br&gt;</i> element.</p> <h3>Man Page Documentation Format</h3>
<p>Converts man pages into HTML for display.</p> <h3>XHTML Documentation Format</h3>
<p>Copies the XHTML file as-is.</p> <h2>EXAMPLES</h2>
<p>To install your documenation for use with monodoc:</p>
<dl> 
<dt><i>Create a PREFIX.source file</i></dt> 
<dd>with the contents: <pre>&lt;?xml version=&quot;1.0&quot;?&gt;
&lt;monodoc&gt;
  &lt;source provider=&quot;FORMAT&quot; basefile=&quot;PREFIX&quot; path=&quot;PATH&quot;/&gt;
&lt;/monodoc&gt;
    </pre> where FORMAT is the documentation format contained within the <i>PREFIX.tree</i> file, e.g. <i>ecma</i>, or <i>simple</i>. <i>PREFIX is the basename of the</i> <i>.tree</i> and <i>.zip</i> files that <b>mdassembler</b> creates. <i>PATH</i> is the &quot;path&quot; in the monodoc tree that should contain the documentation. See the <i>@prefix@/lib/monodoc/monodoc.xml</i> file for a list of PATH values (the <i>//node/@name</i> values). <p>See also: http://www.mono-project.com/docs/tools+libraries/tools/monodoc/generating-documentation/</p> </dd> 
<dt><i>Create your documentation</i></dt> 
<dd>See also the <b><a href="/docs/linux/man/1-monodocer/">monodocer</a></b>(1) man page, e.g. <pre>	monodocer -assembly:foo.dll -path:foo/en
    </pre> </dd> 
<dt><i>Assemble the documentation</i></dt> 
<dd> <pre>	mdassembler --ecma foo/en PREFIX
    </pre> Make sure that you use the same <i>PREFIX</i> here as you did above.</dd> 
<dt><i>Install the documentation by using the command</i></dt> 
<dd> <pre>	cp PREFIX.source PREFIX.tree PREFIX.zip \
	`pkg-config monodoc --variable=sourcesdir`
    </pre> (Note the backticks used in the <b>pkg-config</b> command!) This copies the <i>.source</i> , <i>.tree</i> , and <i>.zip</i> files into the <b>monodoc</b> <i>sources</i> directory, which will allow <b>monodoc</b> to display the documentation.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mdcs2ecma</b>(1), <b>mdnormalizer</b>(1), <b><a href="/docs/linux/man/1-mdoc/">mdoc</a></b>(1), <b><a href="/docs/linux/man/1-mdoc-assemble/">mdoc-assemble</a></b>(1), <b>mdvalidator</b>(1), <b><a href="/docs/linux/man/1-monodocer/">monodocer</a></b>(1), <b><a href="/docs/linux/man/1-monodocs2html/">monodocs2html</a></b>(1)</p> <h2>MAILING LISTS</h2>
<dl> 
<dt>Visit http://lists.ximian.com/mailman/listinfo/mono-docs-list for details.</dt> 

</dl> <h2>WEB SITE</h2>
<p>See also: http://www.mono-project.com and http://www.mono-project.com/docs/tools+libraries/tools/mdassembler/</p>
