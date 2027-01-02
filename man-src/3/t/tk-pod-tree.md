---
title: "Tk::Pod::Tree(3)"
name: "tk-pod-tree"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pod-tree/"
description: "Tk::Pod::Tree – list Pod file hierarchy"
---

<p>Tk::Pod::Tree – list Pod file hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Pod::Tree;
    $parent-&gt;PodTree;</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name: <b>-showcommand</b></dt> 
<dd>Specifies a callback for selecting a Pod module (Button-1 binding).</dd> 
<dt>Name: <b>-showcommand2</b></dt> 
<dd>Specifies a callback for selecting a Pod module in a different window (Button-2 binding).</dd> 
<dt>Name: <b>-usecache</b></dt> 
<dd>True, if a cache of Pod modules should be created and used. The default is true.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Tk::Pod::Tree</b> widget shows all available Perl Pod documentation in a tree.</p> <h2>WIDGET METHODS</h2>
<dl> 
<dt><i></i><i>$tree</i><i></i>-&gt;<b>Fill</b>(?<i>-nocache =&gt; 1</i>?, ?<i>-forked =&gt; 0|1</i>?, ?<i>-fillcb =&gt; ...</i>?)</dt> 
<dd>Find Pod modules and fill the tree widget. If <i>-nocache</i> is specified, then no cache will be used for loading. <p>A cache of Pod modules is written unless the <b>-usecache</b> configuration option of the widget is set to false.</p> <p>If &quot;-forked&quot; is specified, then searching for Pods is done in the background, if possible. Note that the default is currently unspecified.</p> <p>A callback may be specified with the &quot;-fillcb&quot; option and will be called after the tree is filled.</p> </dd> 
<dt><i></i><i>$tree</i><i></i>-&gt;<b>SeePath</b>($path)</dt> 
<dd>Move the anchor/selection and view to the given $path and open subtrees to make the $path visible, if necessary.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Tk::Tree, Tk::Pod, tkpod, Tk::Pod::FindPods.</p> <h2>AUTHOR</h2>
<p>Slaven Rezić &lt;<i>slaven@rezic.de</i>&gt;</p>
<p>Copyright (c) 2001,2004 Slaven Rezić. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
