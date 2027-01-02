---
title: "Tk::Pod_usage(3)"
name: "tk-pod_usage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pod_usage/"
description: "Tk::Pod_usage – How to use the perl/Tk Pod browser widget"
---

<p>Tk::Pod_usage – How to use the perl/Tk Pod browser widget</p> <h2>DESCRIPTION</h2>
<p>To navigate through the documentation one could use</p> <h3>Hyperlinks</h3>
<p>A <b>click</b> on a hyperlink display the corresponding Pod documentation (if there is any) in the same window. An URL will be displayed in a web browser. A man page will be displayed in a man viewer (if one is available).</p>
<p>With &lt;Button-2&gt; the documentation is loaded into a new window (&lt;Shift-Button-1&gt; works also for those with only a 2 button mouse).</p> <h3>Selection</h3>
<p>A <b>double click</b> tries to load the documentation for the selected word in the same window.</p>
<p>If the &quot;Shift&quot; key is simultaneously pressed a new browser window is opened.</p> <h3>Key bindings</h3>
<p>The Tk::Pod::Text widget is based on the Tk::More widget inheriting its key bindings.</p> <h3>Search</h3>
<p>Pressing &lt;Key-/&gt; lets you search in the displayed documentation.</p> <h3>Section Menu</h3>
<p>The Section Menu</p>
<p>The 'Section' menu allows one to directly jump to the start of a section in the documentation.</p> <h3>Action Menu</h3>
<p>If you press the right mouse button you get a popup menu that allows:</p>
<dl> 
<dt>o Back</dt> 
<dd>in history of displayed documentation</dd> 
<dt>o Forward</dt> 
<dd>in history of displayed documentation</dd> 
<dt>o Reload</dt> 
<dd>the documentation</dd> 
<dt>o Edit Pod</dt> 
<dd>Start editor with source of the displayed document. <p>The used editor is selected by the first definition of the environment variables &quot;TKPODEDITOR&quot;, &quot;XEDITOR&quot;, &quot;VISUAL&quot;, &quot;EDITOR&quot; or as default <i>/usr/bin/vi</i>. If no terminal is available (or on Windows platforms), the ptked editor (bundled with Perl/Tk) will be used instead.</p> <p>See also the menu entries 'File' -&gt; 'Edit' and 'File' -&gt; 'Edit with ptked'.</p> </dd> 
<dt>o Search fulltext</dt> 
<dd>Full text search of the Pod in the perl library directories. (Note: to use it one has to install the perlindex distribution and build an index for the perl documentation, see Text::English)</dd>
</dl>
<p>The remaining menu entries are the same as in normal &quot;Text&quot; widgets.</p> <h3>Tree view</h3>
<p>You can toggle the tree view of all installed modules on or off with the 'View' -&gt; 'Pod Tree' menu entry. The tree view is organized in three sections: Perl language (general documentation about Perl), Pragmata, and Modules. The labels in the tree are colored, where green means &quot;standard module which comes with the Perl core distribution&quot;, red means &quot;locally installed module, probably from CPAN&quot;, and grey means &quot;no module available, look at the subtree&quot;.</p>
<p>The tree data is cached in a temporary directory on a per-perl-version and per-user basis. A reload can be forced with the <b>Reload</b> entry in the action menu of the tree view. With the <b>Search</b> entry a search in the tree can be performed. The <b>Show modules at CPAN</b> entry is highly experimental - you can download, extract and look at the documentation of all CPAN modules.</p> <h2>SEE ALSO</h2>
<p>tkpod, perlpod, pod2man, pod2text, pod2html, Tk::Pod, Tk::Pod::Text, Tk::Pod::Tree, Tk::More, Text::English.</p> <h2>KEYWORDS</h2>
<p>pod, browser, tk, hypertext</p> <h2>AUTHOR</h2>
<p>Achim Bohnet &lt;<i>ach@mpe.mpg.de</i>&gt;</p>
<p>Current maintainer is Slaven Rezic &lt;<i>slaven@rezic.de</i>&gt;</p>
<p>Copyright (c) 1997-1998 Achim Bohnet. All rights reserved. This documentation is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
