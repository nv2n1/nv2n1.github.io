---
title: "kitten-query-terminal(1)"
name: "kitten-query-terminal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-query-terminal/"
description: "kitten-query-terminal – Query the terminal for various capabilities"
---

<p>kitten-query-terminal - Query the terminal for various capabilities</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten query-terminal [options] [query1 query2 ...]</code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>Query the terminal this kitten is run in for various capabilities. This sends escape codes to the terminal and based on its response prints out data about supported capabilities. Note that this is a blocking operation, since it has to wait for a response from the terminal. You can control the maximum wait time via the --wait-for option.</p>
<p>The output is lines of the form::</p>

<p> <br/> query: data</p>
<p>If a particular query is unsupported by the running kitty version, the data will be blank.</p>
<p>Note that when calling this from another program, be very careful not to perform any I/O on the terminal device until this kitten exits.</p>
<p>Available queries are:</p>
<p>name: <br/> Terminal name (e.g. xterm-kitty)</p>
<p>version: <br/> Terminal version (e.g. 0.48.2)</p>
<p>allow_hyperlinks: <br/> The config option <b>allow_hyperlinks in</b> <i>kitty.conf for allowing hyperlinks can be yes, no or ask</i></p>
<p>font_family: <br/> The current font's PostScript name</p>
<p>bold_font: <br/> The current bold font's PostScript name</p>
<p>italic_font: <br/> The current italic font's PostScript name</p>
<p>bold_italic_font: <br/> The current bold-italic font's PostScript name</p>
<p>font_size: <br/> The current font size in pts</p>
<p>dpi_x: <br/> The current DPI on the x-axis</p>
<p>dpi_y: <br/> The current DPI on the y-axis</p>
<p>foreground: <br/> The current foreground color as a 24-bit # color code</p>
<p>background: <br/> The current background color as a 24-bit # color code</p>
<p>background_opacity: <br/> The current background opacity as a number between 0 and 1</p>
<p>clipboard_control: <br/> The config option <b>clipboard_control in</b> <i>kitty.conf for allowing reads/writes to/from the clipboard</i></p>
<p>os_name: <br/> The name of the OS the terminal is running on. kitty returns values: bsd, linux, macos, unknown</p>

 <h2>Options</h2>
<dl> 
<dt><b>--wait-for</b><i> [=10]</i></dt> 
<dd>The amount of time (in seconds) to wait for a response from the terminal, after querying it.</dd> 
<dt><b>--help, -h</b><i> [=no]</i></dt> 
<dd>Show help for this command</dd>
</dl>
