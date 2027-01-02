---
title: "setstyle(1)"
name: "setstyle"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setstyle/"
description: "setstyle – set style related options for Window Maker or loads a theme"
---

<p>setstyle – set style related options for Window Maker or loads a theme</p> <h2>SYNOPSIS</h2>
<pre><code>setstyle [options] stylefile|themepack</code></pre><h2>DESCRIPTION</h2>
<p><b>setstyle</b> reads the file <i>stylefile</i> and writes its contents to the <i>WMWindowMaker</i> domain, effectively setting the Window Maker style. If the supplied path is a directory (<i>themepack</i>), it will be treated as a theme pack and it will be loaded appropriately.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options.</dd> 
<dt><b>--ignore</b> <i>keyword</i></dt> 
<dd>ignore the attribute named <i>keyword</i> from the style file. You can specify this option as many times as needed. You may find a non-exhaustive list of the keywords from the <b>getstyle</b>(1) man page.</dd> 
<dt><b>--no-cursors</b></dt> 
<dd>ignore cursor definition options from the style file (<i>NormalCursor</i>, <i>ArrowCursor</i>, <i>MoveCursor</i>, <i>ResizeCursor</i>, <i>TopLeftResizeCursor</i>, <i>TopRightResizeCursor</i>, <i>BottomLeftResizeCursor</i>, <i>BottomRightResizeCursor</i>, <i>VerticalResizeCursor</i>, <i>HorizontalResizeCursor</i>, <i>WaitCursor</i>, <i>QuestionCursor</i>, <i>TextCursor</i>, <i>SelectCursor</i>).</dd> 
<dt><b>--no-fonts</b></dt> 
<dd>ignore font related options from the style file (<i>IconTitleFont</i>, <i>ClipTitleFont</i>, <i>MenuTextFont</i>, <i>MenuTitleFont</i>, <i>WindowTitleFont</i>).</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>WMAKER_USER_ROOT</dt> 
<dd>specifies the initial path for the Defaults directory. &quot;Defaults/&quot; is appended to this variable to determine the actual location of the databases. If the variable is not set, it defaults to &quot;~/GNUstep&quot;</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>WMAKER_USER_ROOT/Defaults/WindowMaker</dt> 
<dd>This is the actual file that's written.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>getstyle</b>(1), <b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt;.</p>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;.</p>
