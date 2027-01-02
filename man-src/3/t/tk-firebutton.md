---
title: "Tk::FireButton(3)"
name: "tk-firebutton"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-firebutton/"
description: "Tk::FireButton – Button that keeps invoking callback when pressed"
---

<p>Tk::FireButton – Button that keeps invoking callback when pressed</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::FireButton;
    $fire = $parent-&gt;FireButton( ... );
    # May/should change:
    $w-&gt;Whatever(... -bitmap =&gt; $Tk::FireButton::INCBITMAP, ...);
    $w-&gt;Whatever(... -bitmap =&gt; $Tk::FireButton::DECBITMAP, ...);
    $w-&gt;Whatever(... -bitmap =&gt; $Tk::FireButton::HORIZINCBITMAP, ...);
    $w-&gt;Whatever(... -bitmap =&gt; $Tk::FireButton::HORIZDECBITMAP, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>FireButton</b> is-a <b>Button</b> widget (see Tk::Button) that keeps invoking the callback bound to it as long as the &lt;FireButton&gt; is pressed.</p>
<p>Four suitable bitmaps are predefined in this package: $INCBITMAP and $DECBITMAP for vertical increment and decrement buttons, and $HORIZINCBITMAP and $HORIZDECBITMAP for horizontal increment and decrement buttons. See below for methods accessing these bitmaps.</p> <h2>SUPER-CLASS</h2>
<p>The <b>FireButton</b> widget-class is derived from the <b>Button</b> widget-class and inherits all the methods and options its super-class (see Tk::Button).</p> <h2>STANDARD OPTIONS</h2>
<p><b>FireButton</b> supports all the standard options of a <b>Button</b> widget. See Tk::options for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name: <b>repeatDelay</b></dt> 
 
<dt>Class: <b>RepeatDelay</b></dt> 
 
<dt>Switch: <b>-repeatdelay</b></dt> 
 
<dt>Fallback:		<b>300</b> (milliseconds)</dt> 
<dd>Specifies the amount of time before the callback is first invoked after the Button-1 is pressed over the widget.</dd> 
<dt>Name: <b>repeatInterval</b></dt> 
 
<dt>Class: <b>RepeatInterval</b></dt> 
 
<dt>Switch: <b>-repeatinterval</b></dt> 
 
<dt>Fallback:		<b>100</b> (milliseconds)</dt> 
<dd>Specifies the amount of time between invocations of the callback bound to the widget with the &quot;command&quot; option.</dd>
</dl> <h2>CHANDED OPTION FALLBACK VALUES</h2>
<p>The fallback values of the following options as different from the <b>Button</b> widget:</p>

<pre>        -padx               =&gt; 0,
        -pady               =&gt; 0,
</pre> <h2>METHODS</h2>
<p>Same as for Button widget.</p>
<p>Additionally, there are four methods returning the names of the standard increment and decrement bitmaps: INCBITMAP, HORIZINCBITMAP, DECBITMAP, and HORIZDECBITMAP.</p>
<p>Subclasses of FireButton may override these methods to supply different increment and decrement bitmaps.</p> <h2>ADVERTISED WIDGETS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>The code was extracted from Tk::NumEntry and slightly modified by Achim Bohnet &gt;ach@mpe.mpg.de&gt;. Tk::NumEntry's author is Graham Barr &gt;gbarr@pobox.com&gt;. The current maintainer is Slaven Rezic &gt;slaven@rezic.de&gt;.</p>
