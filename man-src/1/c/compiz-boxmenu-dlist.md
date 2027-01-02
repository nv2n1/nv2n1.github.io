---
title: "compiz-boxmenu-dlist(1)"
name: "compiz-boxmenu-dlist"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compiz-boxmenu-dlist/"
description: "compiz-boxmenu-dlist – tell compiz-boxmenu-daemon to display just a document list"
---

<p>compiz-boxmenu-dlist – tell compiz-boxmenu-daemon to display just a document list</p> <h2>SYNOPSIS</h2>
<pre><code>compiz-boxmenu-dlist [ -h ] [ -i ] [ -c COMMAND ] [ -a AGE ] [ -l LIMIT ] [ -s SORT TYPE ]</code></pre><h2>DESCRIPTION</h2>
<p><b>compiz-boxmenu-dlist</b> is a D-Bus client for compiz-boxmenu-daemon that shows a recently opened menu.</p>
 <h2>OPTIONS</h2>
<p>If no options are given, <b>compiz-boxmenu-dlist</b> will just show a recent documents menu with no icons in most recently used order. I haven't done a precise item count on the defaults, but I'll write that later.</p>

<dl> 
<dt><b>-h</b></dt> 
<dd>Show help options  </dd> 
<dt><b>-i, <b>--images</b></b></dt> 
<dd>Use IMAGES in the document list  </dd> 
<dt><b>-c <i>COMMAND</i>, <b>--command</b><i>[=COMMAND]</i></b></dt> 
<dd>Use <i>COMMAND</i> instead of xdg-open to open recent documents  </dd> 
<dt><b>-a <i>AGE</i>, <b>--age</b><i>[=AGE]</i></b></dt> 
<dd>Limit documents to <i>AGE</i> number of days  </dd> 
<dt><b>-c <i>LIMIT</i>, <b>--limit</b><i>[=LIMIT]</i></b></dt> 
<dd>Display up to <i>LIMIT</i> items  </dd> 
<dt><b>-s <i>SORT TYPE</i>, <b>--sort-type</b><i>[=SORT TYPE]</i></b></dt> 
<dd>Sort items according to <i>SORT TYPE</i>. Valid sorting options are <i>most used</i> and <i>least used</i>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by ShadowKyogre</p>  <h2>SEE ALSO</h2>
<p>compiz-boxmenu(1), compiz-boxmenu-daemon(1), compiz-boxmenu-editor(1), <br/> compiz-boxmenu-dplist(1), compiz-boxmenu-vplist(1), compiz-boxmenu-wlist(1)</p>
