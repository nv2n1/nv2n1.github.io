---
title: "setkeycodes(8)"
name: "setkeycodes"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setkeycodes/"
description: "setkeycodes – load kernel scancode-to-keycode mapping table entries"
---

<p>setkeycodes – load kernel scancode-to-keycode mapping table entries</p> <h2>SYNOPSIS</h2>
<pre><code>setkeycodes [options] scancode keycode ...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>setkeycodes</i> command reads its arguments two at a time, each pair of arguments consisting of a scancode (given in hexadecimal) and a keycode (given in decimal). For each such pair, it tells the kernel keyboard driver to map the specified scancode to the specified keycode.</p>
<p>This command is useful only for people with slightly unusual keyboards, that have a few keys which produce scancodes that the kernel does not recognize.</p>
 <h2>THEORY</h2>
<p>The usual PC keyboard produces a series of scancodes for each key press and key release. (Scancodes are shown by <b>showkey -s</b>, see <b><a href="/docs/linux/man/1-showkey/">showkey</a></b>(1) ) The kernel parses this stream of scancodes, and converts it to a stream of keycodes (key press/release events). (Keycodes are shown by <b>showkey</b>.) Apart from a few scancodes with special meaning, and apart from the sequence produced by the Pause key, and apart from shiftstate related scancodes, and apart from the key up/down bit, the stream of scancodes consists of unescaped scancodes xx (7 bits) and escaped scancodes e0 xx (8+7 bits). To these scancodes or scancode pairs, a corresponding keycode can be assigned (in the range 1-127). For example, if you have a Macro key that produces e0 6f according to <b><a href="/docs/linux/man/1-showkey/">showkey</a></b>(1), the command</p>
<p><b>setkeycodes e06f 112</b></p><p>will assign the keycode 112 to it, and then <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) can be used to define the function of this key.</p><p>Some older kernels might hardwire a low scancode range to the equivalent keycodes; setkeycodes will fail when you try to remap these.</p>
 <h2>2.6 KERNELS</h2>
<p>In 2.6 kernels key codes lie in the range 1-255, instead of 1-127. (It might be best to confine oneself to the range 1-239.)</p>
<p>In 2.6 kernels raw mode, or scancode mode, is not very raw at all. The code returned by showkey -s will change after use of setkeycodes. A kernel bug. See also <b><a href="/docs/linux/man/1-showkey/">showkey</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.</dd>
</dl> <h2>BUGS</h2>
<p>The keycodes of X have nothing to do with those of Linux. Unusual keys can be made visible under Linux, but not under X.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1), <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1), <b><a href="/docs/linux/man/1-showkey/">showkey</a></b>(1), <b><a href="/docs/linux/man/8-getkeycodes/">getkeycodes</a></b>(8)</p>
