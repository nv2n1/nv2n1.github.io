---
title: "xte(1)"
name: "xte"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xte/"
description: "xte – Generates fake input using the XTest extension"
---

<p>xte – Generates fake input using the XTest extension</p> <h2>SYNOPSIS</h2>
<pre><code>xte [options] commands...</code></pre><h2>DESCRIPTION</h2>
<p><b>xte</b> is a program that generates fake input using the XTest extension, more reliable than xse.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-i id</b></dt> 
<dd>XInput 2.x device to use. List devices with 'xinput list'.</dd> 
<dt><b>-x display</b></dt> 
<dd>Send commands to remote X server. Note that some commands may not work correctly unless the display is on the console, e.g. the display is currently controlled by the keyboard and mouse and not in the background. This seems to be a limitation of the XTest extension.</dd> 
<dt><b>--help, -h</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>key </b><i>k</i></dt> 
<dd>Press and release key k</dd> 
<dt><b>keydown k</b></dt> 
<dd>Press key k down</dd> 
<dt><b>keyup </b><i>k</i></dt> 
<dd>Release key k</dd> 
<dt><b>str </b><i>string</i></dt> 
<dd>Do a bunch of key X events for each char in string</dd> 
<dt><b>mouseclick </b><i>i</i></dt> 
<dd>Click mouse button i</dd> 
<dt><b>mousemove </b><i>x y</i></dt> 
<dd>Move mouse to screen position x, y</dd> 
<dt><b>mousermove </b><i>x y</i></dt> 
<dd>Move mouse relative from current location by x, y</dd> 
<dt><b>mousedown </b><i>i</i></dt> 
<dd>Press mouse button i down</dd> 
<dt><b>mouseup </b><i>i</i></dt> 
<dd>Release mouse button i</dd> 
<dt><b>sleep </b><i>x</i></dt> 
<dd>Sleep x seconds</dd> 
<dt><b>usleep </b><i>x</i></dt> 
<dd>Usleep x microseconds  </dd>
</dl> <h2>SOME USEFUL KEYS</h2>
<p>These keys are case sensitive.</p>
<p>Home <br/> Left <br/> Up <br/> Right <br/> Down <br/> Page_Up <br/> Page_Down <br/> End <br/> Return <br/> BackSpace <br/> Tab <br/> Escape <br/> Delete <br/> Shift_L <br/> Shift_R <br/> Control_L <br/> Control_R <br/> Meta_L <br/> Meta_R <br/> Alt_L <br/> Alt_R <br/> Multi_key <br/> Super_L <br/> Super_R</p>
<p>Depending on your keyboard layout, the &quot;Windows&quot; key may be one of the Super_ keys or the Meta_ keys.</p>
 <h2>SEE ALSO</h2>
<p><b>pat2ppm</b>(1), <b>patextract</b>(1), <b>png2pat</b>(1), <b>rgb2pat</b>(1), <b>visgrep</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>xte</b> was written by Steve Slaven &lt;bpk@hoopajoo.net&gt;.</p>
 <h2>LIMITATIONS</h2>
<p>The <b>str</b> command doesn't support Unicode characters with more than two bytes. Further, character composing sequences to generate special characters are limited to Multi_key plus two characters. The set of supported characters depends on the current keyboard layout.</p>
