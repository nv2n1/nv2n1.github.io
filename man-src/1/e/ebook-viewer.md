---
title: "ebook-viewer(1)"
name: "ebook-viewer"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebook-viewer/"
description: "ebook-viewer – ebook-viewer"
---

<p>ebook-viewer – ebook-viewer</p> 
<pre>ebook-viewer [options] file
</pre>
<p>View an e-book.</p>
<p>Whenever you pass arguments to <b>ebook-viewer</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--continue</b></dt> 
<dd>Continue reading the last opened book</dd>
</dl><dl> 
<dt><b>--detach</b></dt> 
<dd>Detach from the controlling terminal, if any (Linux only)</dd>
</dl><dl> 
<dt><b>--force-reload</b></dt> 
<dd>Force reload of all opened books</dd>
</dl><dl> 
<dt><b>--full-screen, --fullscreen, -f</b></dt> 
<dd>If specified, the E-book viewer window will try to open full screen when started.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--new-instance</b></dt> 
<dd>Open a new viewer window even when the option to use only a single viewer window is set</dd>
</dl><dl> 
<dt><b>--open-at</b></dt> 
<dd>The position at which to open the specified book. The position is a location or position you can get by using the Go to-&gt;Location action in the viewer controls. Alternately, you can use the form toc:something and it will open at the location of the first Table of Contents entry that contains the string <b>&quot;</b>something<b>&quot;</b>. The form toc-href:something will match the href (internal link destination) of toc nodes. The matching is exact. If you want to match a substring, use the form toc-href-contains:something. The form ref:something will use Reference mode references. The form search:something will search for something after opening the book. The form regex:something will search for the regular expression something after opening the book.</dd>
</dl><dl> 
<dt><b>--raise-window</b></dt> 
<dd>If specified, the E-book viewer window will try to come to the front when started.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
