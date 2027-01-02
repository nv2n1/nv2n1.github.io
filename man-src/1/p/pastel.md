---
title: "pastel(1)"
name: "pastel"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel/"
description: "pastel – A command-line tool to generate, analyze, convert and manipulate colors"
---

<p>pastel – A command-line tool to generate, analyze, convert and manipulate colors</p> <h2>SYNOPSIS</h2>
<pre><code>pastel [--color-picker] [-f|--force-color] [-h|--help] [-m|--color-mode] [-V|--version] &lt;subcommands&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A command-line tool to generate, analyze, convert and manipulate colors</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--color-picker</b></dt> 
<dd>Use a specific tool to pick the colors <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>gpick</li> <li>xcolor</li> <li>wcolor</li> <li>grabc</li> <li>colorpicker</li> <li>chameleon</li> <li>kcolorchooser</li> <li>zenity</li> <li>yad</li> <li>hyprpicker</li> <li>gdbus</li>
</ul> <dl> 
<dt><b>-f</b>, <b>--force-color</b></dt> 
<dd>Alias for --mode=24bit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>-m</b>, <b>--color-mode</b> <i>&lt;mode&gt;</i></dt> 
<dd>Specify the terminal color mode: 24bit, 8bit, off, *auto*</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>pastel-color(1)</dt> 
<dd>Display information about the given color</dd> 
<dt>pastel-colorblind(1)</dt> 
<dd>Simulate a color under a certain colorblindness profile</dd> 
<dt>pastel-colorcheck(1)</dt> 
<dd>Check if your terminal emulator supports 24-bit colors.</dd> 
<dt>pastel-complement(1)</dt> 
<dd>Get the complementary color (hue rotated by 180°)</dd> 
<dt>pastel-darken(1)</dt> 
<dd>Darken color by a specified amount</dd> 
<dt>pastel-desaturate(1)</dt> 
<dd>Decrease color saturation by a specified amount</dd> 
<dt>pastel-distinct(1)</dt> 
<dd>Generate a set of visually distinct colors</dd> 
<dt>pastel-format(1)</dt> 
<dd>Convert a color to the given format</dd> 
<dt>pastel-gradient(1)</dt> 
<dd>Generate an interpolating sequence of colors</dd> 
<dt>pastel-gray(1)</dt> 
<dd>Create a gray tone from a given lightness</dd> 
<dt>pastel-help(1)</dt> 
<dd>Print this message or the help of the given subcommand(s)</dd> 
<dt>pastel-lighten(1)</dt> 
<dd>Lighten color by a specified amount</dd> 
<dt>pastel-list(1)</dt> 
<dd>Show a list of available color names</dd> 
<dt>pastel-mix(1)</dt> 
<dd>Mix two colors in the given colorspace</dd> 
<dt>pastel-paint(1)</dt> 
<dd>Print colored text using ANSI escape sequences</dd> 
<dt>pastel-pick(1)</dt> 
<dd>Interactively pick a color from the screen (pipette)</dd> 
<dt>pastel-random(1)</dt> 
<dd>Generate a list of random colors</dd> 
<dt>pastel-rotate(1)</dt> 
<dd>Rotate the hue channel by the specified angle</dd> 
<dt>pastel-saturate(1)</dt> 
<dd>Increase color saturation by a specified amount</dd> 
<dt>pastel-set(1)</dt> 
<dd>Set a color property to a specific value</dd> 
<dt>pastel-sort-by(1)</dt> 
<dd>Sort colors by the given property</dd> 
<dt>pastel-textcolor(1)</dt> 
<dd>Get a readable text color for the given background color</dd> 
<dt>pastel-to-gray(1)</dt> 
<dd>Completely desaturate a color (preserving luminance)</dd>
</dl> <h2>VERSION</h2>
<p>v0.12.0</p>
