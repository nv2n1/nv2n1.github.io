---
title: "fvwm2-menu-xlock(1)"
name: "fvwm2-menu-xlock"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm2-menu-xlock/"
description: "fvwm-menu-xlock – builds xlock menu definition for fvwm"
---

<p>fvwm-menu-xlock – builds xlock menu definition for fvwm</p> <h2>SYNOPSIS</h2>
<pre><code>fvwm-menu-xlock [ --help|-h|-? ] [ --version|-V ] [ --name|-n name ] [ --title|-t title ] [ --item format ] [ --icon-title icon ] [ --icon-item icon ] [ --special-first|-s ] [ -- xlock params ]</code></pre><h2>DESCRIPTION</h2>
<p>A simple perl script which parses xlock's output to build an fvwm menu definition of all xlock's modes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>show the help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show the version and exit</dd> 
<dt><b>--name</b> name</dt> 
<dd>define menu name in the following argument. Default is &quot;XLockMenu&quot;</dd> 
<dt><b>--title</b> title</dt> 
<dd>define menu title in the following argument. Default is &quot;XLock Modes&quot;.</dd> 
<dt><b>--item</b> format</dt> 
<dd>define menu item format in the following argument, default is '%n\t(%d)'. TAB can be specified as '\t', but in .fvwm2rc you should specify a double backslash or a real TAB. <p>Format specifiers:</p>  <pre>  %n - mode name
  %d - mode description
  %D - mode description without &quot;Shows &quot; prefix if any
    </pre> <p>These specifiers can receive an optional integer size, positive for right adjusted string or negative for left adjusted, example: %8x; and optional *num or *-num, which means to leave only the first or last (if minus) num of chars, the num must be greater than 3, since the striped part is replaced with &quot;...&quot;, example: %*30x. Both can be combined: %-10*-20x, this instructs to get only the 20 last characters, but if the length is less then 10 - to fill with up to 10 spaces on the right.</p> </dd> 
<dt><b>--icon-title</b> icon</dt> 
 
<dt><b>--icon-item</b> icon</dt> 
<dd>define menu icon for title and regular item accordingly. Default is no menu icons (equivalent to an empty icon argument).</dd> 
<dt><b>--wm-icons</b></dt> 
<dd>define icon names suitable for use with wm-icons package. Currently this is equivalent to: --icon-title '' --icon-item menu/lock.xpm.</dd> 
<dt><b>--special-first</b></dt> 
<dd>instructs to include special modes (usually black, bomb and random) first.</dd>
</dl>
<p>Option parameters can be specified either using '=' or in the next argument. Short options are ok if not ambiguous: -h, -t; but be careful with short options, what is now unambiguous, can became ambiguous in the next versions.</p>
<p>Additional arguments (after <b>--</b>) will be passed to xlock.</p>
<p>Please see the <b><a href="/docs/linux/man/1-xlock/">xlock</a></b>(1) man page for the xlock options.</p> <h2>USAGE</h2>
<p>Add these lines to your fvwm configuration file:</p>

<pre>  PipeRead 'fvwm-menu-xlock --name MenuSSaver --title &quot;Screensaver&quot; \
    --icon-item mini-bball.xpm --special-first -- -nice 19 -nolock'
  PipeRead 'fvwm-menu-xlock --name MenuSLock --title &quot;Lock Screen&quot; \
    --icon-item mini-rball.xpm --special-first -- -nice 19'
  AddToMenu &quot;Utilities&quot; &quot;Screensaver%mini-monitor.xpm%&quot; Popup MenuSSaver
  AddToMenu &quot;Utilities&quot; &quot;Screenlock%mini-lock.xpm%&quot;     Popup MenuSLock
</pre> <h2>AUTHORS</h2>
<p>Charles K. Hines &lt;chuck_hines@vnet.ibm.com&gt;, initial version.</p>
<p>Mikhael Goikhman &lt;migo@homemail.com&gt;, from 24 Feb 1999.</p> <h2>COPYING</h2>
<p>The script is distributed by the same terms as fvwm itself. See GNU General Public License for details.</p> <h2>BUGS</h2>
<p>Depends on the output of xlock. Will produce an empty menu if the structure of the output is changed.</p>
<p>Report bugs to fvwm-bug@fvwm.org.</p>
