---

title: "rendercheck(1)"
name: "rendercheck"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rendercheck/"
description: "rendercheck – simple tests of the X Render extension."
---

<p>rendercheck – simple tests of the X Render extension.</p> <h2>SYNOPSIS</h2>
<pre><code>rendercheck [-d|--display display] [-i|--iter] [--sync] [-t|--tests test1,test2,test3,...] [-o|--ops op1,op2,op3,...]
[-v|--verbose] [--minimalrendering]</code></pre><h2>DESCRIPTION</h2>
<p><b>rendercheck</b> is a set of simple tests of the X Render extension. It is designed for authors of Render implementations in X Servers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d|--display display</b></dt> 
<dd>Specifies the display to test against.</dd> 
<dt><b>-i|--iter iterations</b></dt> 
<dd>Specifies the number of times to repeat each operation before sampling results. Some X Servers may behave differently (hardware vs software rendering paths) depending on the previous operations done, so this may be used to influence the server's choices.</dd> 
<dt><b>--sync</b></dt> 
<dd>Enables synchronous xlib operation, for debugging.</dd> 
<dt><b>-t|--tests test1,test2,test3...</b></dt> 
<dd>Enables only a specific subset of the possible tests. Test names include fill, dcoords, scoords, mcoords, tscoords, tmcoords, blend, composite, cacomposite, gradients, repeat, triangles, and bug7366. Names must be separated by commas and have no spaces.</dd> 
<dt><b>-f|--formats format1,format2,format3...</b></dt> 
<dd>Enables only a specific subset of the possible formats. Only formats listed in the server-supported format list are available. Names must be separated by commas and have no spaces.</dd> 
<dt><b>-o|--ops</b></dt> 
<dd>Enables only a specific subset of the Render operators.</dd> 
<dt><b>-v|--verbose</b></dt> 
<dd>Enables verbose printing of information on tests run, and successes and failures.</dd> 
<dt><b>--minimalrendering</b></dt> 
<dd>Disables copying of offscreen destinations to the window, which is on by default to provide the user with visual feedback.</dd>
</dl> <h2>BUGS</h2>
<p>Several limitations are documented in the TODO file accompanying the source. Please report any further bugs you find to http://bugs.freedesktop.org/.</p> <h2>AUTHORS</h2>
<p>Eric Anholt, with help from Keith Packard.</p>
