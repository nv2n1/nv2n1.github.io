---
title: "getstyle(1)"
name: "getstyle"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getstyle/"
description: "getstyle – dumps the current Window Maker style related configuration or creates a theme pack."
---

<p>getstyle – dumps the current Window Maker style related configuration or creates a theme pack.</p> <h2>SYNOPSIS</h2>
<pre><code>getstyle [-t|--theme-options] [-p|--pack] [style file]</code></pre><h2>DESCRIPTION</h2>
<p><b>getstyle</b> can either dump the current Window Maker style related configuration information to a file/stdout or create a self-contained theme pack. A theme pack is a directory that contains everything that is needed for a redistributable theme, including the style information and pixmaps used by it.</p>
<p>Note that style information stored in the global configuration of the system is not read.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options.</dd> 
<dt><b>--pack</b> or <b>-p</b></dt> 
<dd>creates a theme pack in the directory named by the theme name appended with the .themed suffix.</dd> 
<dt><b>--theme-options</b> or <b>-t</b></dt> 
<dd>dumps theme related information too, which includes the root background texture. This option is always enabled when the -p option is used.</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes.  </dd>
</dl> <h2>STYLE CONTENT</h2>
<p>The following options are stored by default: <i>TitleJustify</i>, <i>ClipTitleFont</i>, <i>WindowTitleFont</i>, <i>MenuTitleFont</i>, <i>MenuTextFont</i>, <i>IconTitleFont</i>, <i>LargeDisplayFont</i>, <i>HighlightColor</i>, <i>HighlightTextColor</i>, <i>ClipTitleColor</i>, <i>CClipTitleColor</i>, <i>FTitleColor</i>, <i>PTitleColor</i>, <i>UTitleColor</i>, <i>FTitleBack</i>, <i>PTitleBack</i>, <i>UTitleBack</i>, <i>ResizebarBack</i>, <i>MenuTitleColor</i>, <i>MenuTextColor</i>, <i>MenuDisabledColor</i>, <i>MenuTitleBack</i>, <i>MenuTextBack</i>, <i>IconBack</i>, <i>IconTitleColor</i>, <i>IconTitleBack</i>, <i>FrameBorderWidth</i>, <i>FrameBorderColor</i>, <i>FrameSelectedBorderColor</i>, <i>MenuStyle</i>, <i>WindowTitleExtendSpace</i>, <i>MenuTitleExtendSpace</i>, and <i>MenuTextExtendSpace</i>.</p>
<p>If either <b>-t</b> or <b>--theme-options</b> is specified, in addition to the previous options, <i>WorkspaceBack</i> is also stored, along with any user-definable mouse cursor settings (<i>NormalCursor</i>, <i>ArrowCursor</i>, <i>MoveCursor</i>, <i>ResizeCursor</i>, <i>TopLeftResizeCursor</i>, <i>TopRightResizeCursor</i>, <i>BottomLeftResizeCursor</i>, <i>BottomRightResizeCursor</i>, <i>VerticalResizeCursor</i>, <i>HorizontalResizeCursor</i>, <i>WaitCursor</i>, <i>QuestionCursor</i>, <i>TextCursor</i>, <i>SelectCursor</i>) that are present.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt>WMAKER_USER_ROOT</dt> 
<dd>specifies the initial path for the Defaults directory. &quot;Defaults/&quot; is appended to this variable to determine the actual location of the databases. If the variable is not set, it defaults to &quot;~/GNUstep&quot;</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>WMAKER_USER_ROOT/Defaults/WindowMaker</dt> 
<dd>This is the actual file that gets written.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>setstyle</b>(1), <b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt;.</p>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;.</p>
