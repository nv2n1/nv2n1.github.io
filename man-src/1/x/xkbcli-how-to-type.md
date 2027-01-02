---
title: "xkbcli-how-to-type(1)"
name: "xkbcli-how-to-type"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli-how-to-type/"
description: "xkbcli-how-to-type – query how to type a given Unicode code point or keysym"
---

<p><code>xkbcli-how-to-type</code> – query how to type a given Unicode code point or keysym</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli-how-to-type</code></td> <td>[options] <var>character/code point/keysym</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xkbcli-how-to-type</code> prints the key combinations (keycode + modifiers) in the keymap’s layouts which would produce the given Unicode code point or keysym.</p>
<p><var>code point/keysym</var> is either:</p>
<ul> <li>a single character (requires a terminal which uses UTF-8 character encoding);</li> <li>a Unicode code point, interpreted as hexadecimal if prefixed with <code>0x</code> or <code>U+</code> else as decimal;</li> <li>a keysym if either the previous interpretations failed or if <code>--keysym</code> is used. The parameter is then either a keysym <i>name</i> or a <i>numeric</i> value (hexadecimal if prefixed with <code>0x</code> else decimal). Note that values <code>0</code> – <code>9</code> are special: they are both names and numeric values. The default interpretation is <i>names</i>; use the hexadecimal form <code>0x0</code> – <code>0x9</code> in order to interpret as numeric values.</li>
</ul> <h2>EXAMPLES</h2>
<dl> 
<dt><code>xkbcli-how-to-type</code> <code>--layout</code> <var>us 97</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>xkbcli-how-to-type</code> <code>--layout</code> <var>us 0x61</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>xkbcli-how-to-type</code> <code>--layout</code> <var>us U+0061</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>xkbcli-how-to-type</code> <code>--layout</code> <var>us a</var></dt> 
<dd>Print the key combinations that produce the letter “a” (decimal code point: <var>97</var>, hexadecimal code point: <var>61</var>) in the default <var>us</var> layout.</dd> 
<dt><code>xkbcli-how-to-type</code> <code>--layout</code> <var>us</var> <code>--keysym</code> <var>97</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>xkbcli-how-to-type</code> <code>--layout</code> <var>us</var> <code>--keysym</code> <var>0x61</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>xkbcli-how-to-type</code> <code>--layout</code> <var>us</var> <code>--keysym</code> <var>a</var></dt> 
<dd>Print the key combinations that produce the keysym “a” (decimal code: <var>97</var>, hexadecimal code: <var>61</var>) in the default <var>us</var> layout.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>--keysym</code></dt> 
<dd>Treat the argument as only as a keysym</dd> 
<dt><code>--disable-compose</code></dt> 
<dd>Disable Compose support</dd> 
<dt><code>--format</code> <var>keymap_format</var></dt> 
<dd>Specify the keymap format (numeric or label, e.g. “v1”)</dd> 
<dt><code>--keymap</code> [= <var>PATH</var>]</dt> 
<dd>Load the XKB keymap from a file, ignore RMLVO options. If <var>PATH</var> is empty or “-”, read the stdin.</dd> 
<dt><code>--rules</code> <var>rules</var></dt> 
<dd>The XKB ruleset</dd> 
<dt><code>--model</code> <var>model</var></dt> 
<dd>The XKB model</dd> 
<dt><code>--layout</code> <var>layout</var></dt> 
<dd>The XKB layout</dd> 
<dt><code>--variant</code> <var>variant</var></dt> 
<dd>The XKB layout variant</dd> 
<dt><code>--options</code> <var>options</var></dt> 
<dd>The XKB options</dd> 
<dt><code>--enable-environment-names</code></dt> 
<dd>Allow to set the default RMLVO values via the following environment variables: <ul> <li><code>XKB_DEFAULT_RULES</code></li> <li><code>XKB_DEFAULT_MODEL</code></li> <li><code>XKB_DEFAULT_LAYOUT</code></li> <li><code>XKB_DEFAULT_VARIANT</code></li> <li><code>XKB_DEFAULT_OPTIONS</code></li> </ul> Note that this option may affect the default values of the previous options.</dd> 
<dt><code>--verbose</code></dt> 
<dd>Enable verbose debugging output</dd> 
<dt><code>--help</code></dt> 
<dd>Print a help message and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>xkbcli(1), <a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
