---
title: "cli-al(1)"
name: "cli-al"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cli-al/"
description: "al, al2 – Mono Assembly Linker"
---

<p>al, al2 – Mono Assembly Linker</p> <h2>SYNOPSIS</h2>
<pre><code>al [option] [source-files]</code></pre><h2>DESCRIPTION</h2>
<p>AL is the Mono assembly linker.</p>
<p>This linker is used to put together assemblies from a collection of modules (.netmodule files), assembly manifest files and resources.</p>
<p>Do not confuse this with the <b>monolinker,</b> which is a tool to reduce the size of assemblies based on the code used.</p>
<p>Use al for processing 1.0 assemblies, use al2 to process 2.0 assemblies.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>@&lt;filename&gt;</b></dt> 
<dd>Read response file for more options.</dd> 
<dt><b>-algid:&lt;id&gt;</b></dt> 
<dd>Algorithm used to hash files. The &lt;id&gt; must be specified in hexadecimal.</dd> 
<dt><b>-base:&lt;addr&gt; | -baseaddress:&lt;addr&gt;</b></dt> 
<dd>Base address for the library. THIS FEATURE ISN'T IMPLEMENTED.</dd> 
<dt><b>-bugreport:&lt;filename&gt;</b></dt> 
<dd>Create a 'Bug Report' file. THIS FEATURE ISN'T IMPLEMENTED.</dd> 
<dt><b>-comp:&lt;text&gt; | -company:&lt;text&gt;</b></dt> 
<dd>This inserts the company name into the assembly metadata. This is equivalent to adding the [AssemblyCompany (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-config:&lt;text&gt; | -configuration:&lt;text&gt;</b></dt> 
<dd>This inserts the configuration string into the assembly metadata. This is equivalent to adding the [AssemblyConfiguration (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-copy:&lt;text&gt; | -copyright:&lt;text&gt;</b></dt> 
<dd>This inserts the copyright message into the assembly metadata. This is equivalent to adding the [AssemblyCopyright (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-c:&lt;text&gt; | -culture:&lt;text&gt;</b></dt> 
<dd>This inserts the supported culture into the assembly metadata. This is equivalent to adding the [AssemblyCulture (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-delay | -delay+ | -delaysign | -delaysign+</b></dt> 
<dd>The generated assembly will be delay signed. This is equivalent to adding the [AssemblyDelaySignAttribute (true)] attribute into C# source code.</dd> 
<dt><b>-delay- | -delaysign-</b></dt> 
<dd>The generated assembly will be fully signed (i.e. not delay signed). This is the default option when signing (-keyfile or -keyname).</dd> 
<dt><b>-descr:&lt;text&gt; | -description:&lt;text&gt;</b></dt> 
<dd>This inserts a description of the assembly into the assembly metadata. This is equivalent to adding the [AssemblyDescription (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-e:&lt;filename&gt; | -evidence:&lt;filename&gt;</b></dt> 
<dd>This embed into the assembly the specified file as assembly security evidences.</dd> 
<dt><b>-fileversion:&lt;version&gt;</b></dt> 
<dd>Optional Win32 version. This overrides the normal assembly version.</dd> 
<dt><b>-flags:&lt;flags&gt;</b></dt> 
<dd>Assembly flags. The &lt;flags&gt; must be specified in hexadecimal.</dd> 
<dt><b>-fullpaths</b></dt> 
<dd>Display files using fully-qualified filenames.</dd> 
<dt><b>-keyf:&lt;filename&gt; | -keyfile:&lt;filename&gt;</b></dt> 
<dd>Strongname (sign) the output assembly using the key pair present in the specified strong name key file (snk). A full key pair is required unless the delay signing option is also specified (-delay+). This is equivalent to adding the [AssemblyKeyFile (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-keyn:&lt;text&gt; | -keyname:&lt;text&gt;</b></dt> 
<dd>Strongname (sign) the output assembly using the key pair present in the specified container. Delay signing isn't supported when using key containers. This is equivalent to adding the [AssemblyKeyName (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-main:&lt;method&gt;</b></dt> 
<dd>Specifies the method name of the assembly entry point.</dd> 
<dt><b>-nologo</b></dt> 
<dd>Suppress the startup banner and copyright message.</dd> 
<dt><b>-out:&lt;filename&gt;</b></dt> 
<dd>Output file name for the assembly manifest.</dd> 
<dt><b>-prod:&lt;text&gt; | product:&lt;text&gt;</b></dt> 
<dd>This inserts the product name into the assembly metadata. This is equivalent to adding the [AssemblyProduct (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-productv[ersion]:&lt;text&gt;</b></dt> 
<dd>This inserts the product version into the assembly metadata. This is equivalent to adding the [AssemblyInformationalVersion (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-t[arget]:&lt;target&gt; | -target=&lt;target&gt;</b></dt> 
<dd>Valid &lt;target&gt;s are: <b>lib | library</b> to create a library (.dll), <b>exe</b> to create a console executable (.exe), and <b>win | winexe</b> to create a Windows executable (.exe).</dd> 
<dt><b>-template:&lt;filename&gt;</b></dt> 
<dd>Specifies an assembly to get default options from.</dd> 
<dt><b>-title:&lt;text&gt;</b></dt> 
<dd>This inserts an assembly title into the assembly metadata. This is equivalent to adding the [AssemblyTitle (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-trade:&lt;text&gt; | -trademark:&lt;text&gt;</b></dt> 
<dd>This inserts a trademark message into the assembly metadata. This is equivalent to adding the [AssemblyTrademark (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-v:&lt;version&gt; | -version:&lt;version&gt;</b></dt> 
<dd>This inserts the assembly version into the assembly metadata. You can use * to auto-generate remaining numbers. This is equivalent to adding the [AssemblyVersion (&quot;&lt;text&gt;&quot;)] attribute into C# source code.</dd> 
<dt><b>-win32icon:&lt;filename&gt;</b></dt> 
<dd>Use this icon for the output.</dd> 
<dt><b>-win32res:&lt;filename&gt;</b></dt> 
<dd>Specifies the Win32 resource file.</dd> 
<dt><b>-? | -help</b></dt> 
<dd>Display information about AL</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sn/">sn</a>(1), <a href="/docs/linux/man/1-monolinker/">monolinker</a>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 Novell, Inc (http://www.novell.com)</p> <h2>MAILING LISTS</h2>
<p>Visit http://lists.ximian.com/mailman/listinfo/mono-devel-list for details.</p> <h2>WEB SITE</h2>
<p>Visit: http://www.mono-project.com for details</p>
