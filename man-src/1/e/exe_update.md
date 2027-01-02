---
title: "exe_update(1)"
name: "exe_update"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exe_update/"
description: "exe_update – Modify windows executable files"
---

<p>exe_update – Modify windows executable files</p> <h2>SYNOPSIS</h2>
<pre><code>exe_update [ --gui | --console ] [ --icon iconfile ]
[ --manifest manifestfile ]
[ --info key=value;... ] exefile</code></pre><h2>DESCRIPTION</h2>
<p>This program rewrites PE headers in a Windows executable file. It can change whether the executable runs with a console window, as well as setting the icons, manifest and version information associated with it. In general, a PE file must have an existing resource section or you cannot add icons, manifests or version info. However, on Win32 platforms a new resource section will be created if none exists.</p> <h2>OPTIONS</h2>
<p>Options are available in a <i>short</i> form and a <i>long</i> form. For example, the three lines below are all equivalent:</p>

<pre>    % exe_update -i new.ico input.exe
    % exe_update --icon new.ico input.exe
    % exe_update --icon=new.ico input.exe
</pre>
<dl> 
<dt><b>-c</b>, <b>--console</b></dt> 
<dd>Set the executable to always display a console window.</dd> 
<dt><b>-g</b>, <b>--gui</b></dt> 
<dd>Set the executable so it does not have a console window.</dd> 
<dt><b>-i</b>, <b>--icon</b>=<i>FILE</i></dt> 
<dd>Specify an icon file (in <i>.ico</i>, <i>.exe</i> or <i>.dll</i> format) for the executable.</dd> 
<dt><b>-m</b>, <b>--manifest</b>=<i>FILE</i></dt> 
<dd>Specify a manifest file in <i>.xml</i> format for the executable.</dd> 
<dt><b>-N</b>, <b>--info</b>=<i>KEY=VAL</i></dt> 
<dd>Attach version information for the executable. The name/value pair is joined by &quot;=&quot;. You may specify &quot;-N&quot; multiple times, or use &quot;;&quot; to link several pairs. <p>These special &quot;KEY&quot; names are recognized:</p>  <pre>    Comments        CompanyName     FileDescription FileVersion
    InternalName    LegalCopyright  LegalTrademarks OriginalFilename
    ProductName     ProductVersion
    </pre> </dd> 
<dt><b>-A</b>, <b>--manifestargs</b>=<i>KEY=VAL</i></dt> 
<dd>As an alternative to specifying a manifest file, specify manifest attributes. The name/value pair is joined by &quot;=&quot;. You may specify &quot;-A&quot; multiple times, or use &quot;;&quot; to link several pairs. This option may be preferable to using a manifest file as these attributes will be combined with any existing manifest that may be in the executable. <p>These special &quot;KEY&quot; names are recognized:</p>  <pre>    ExecutionLevel  UIAccess     ExecName   Description
    CommonControls  Version
    </pre> <p>The CommonControls key is a simple boolean value to indicate that the Common Controls Version 6.0.0.0 dependency should be added to the manifest.</p> <p>e.g</p> <p>--manifestargs=&quot;ExecutionLevel=requireAdministrator;ExecName=My.App;CommonControls=1&quot; --manifestargs=&quot;Version=1.3.6.7895;UIAccess=false&quot;</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, 2006, 2010 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
