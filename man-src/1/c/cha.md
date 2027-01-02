---
title: "cha(1)"
name: "cha"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cha/"
description: "cha – the Chawan text-mode browser"
---

<p>cha – the Chawan text-mode browser</p> <h2>SYNOPSIS</h2>
<pre><code>cha [options] [URL(s) or file(s)...]</code></pre><h2>DESCRIPTION</h2>
<p>Chawan is a text-mode browser. It can be used as a pager, or as a web/(S)FTP/gopher/gemini/file browser. It understands HTML and CSS, and when enabled by the user, can also execute JavaScript and display images (on terminals supporting Sixel or the Kitty image protocol.)</p>
<p>Chawan can also be used as a general text-based document viewer as described in <b>cha-mailcap</b>(5), or as a hyperlinked man page viewer using <b>mancha</b>(1).</p>
<p>This document describes the invocation of Chawan. For a list of default keybindings, type <i>cha about:chawan</i>. For a detailed description of the configuration format, see <b>cha-config</b>(5).</p> <h2>ARGUMENTS</h2>
<p>On invocation, Chawan attempts to open all URL/file arguments supplied. If no URLs could successfully be opened, Chawan exits automatically.</p>
<p>Chawan may also be started without specifying a file, if a file is provided through a pipe. In this case, you can specify the content type using the <b>-T</b> switch.</p> <h2>OPTIONS</h2>
<p>All command line options have short forms (e.g. <b>-d</b>) and long forms (e.g. <b>--dump</b>).</p>
<p>Long forms must be introduced with two dashes; when only a single dash is provided, each letter is parsed as a separate short form.</p>
<p>In short form, it is also valid to provide values to arguments without a subsequent space. For example, <b>-obuffer.images=true</b> is valid.</p>
<dl> 
<dt><b>-c</b>, <b>--css</b> <i>stylesheet</i></dt> 
<dd>Temporarily modify the user stylesheet. If a user stylesheet is already being used, the stylesheet given is appended to that.</dd> 
<dt><b>-d</b>, <b>--dump</b></dt> 
<dd>Start in headless mode, and sequentially print the opened files to stdout. This option is implicitly enabled if stdout is not a tty (e.g. when piping <i>cha</i> output).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short version of this page, then exit.</dd> 
<dt><b>-o</b>, <b>--opt</b> <i>config</i></dt> 
<dd>Pass temporary configuration options. This accepts the configuration format described in <b>cha-config</b>(5), so the passed string must be valid TOML.</dd>
</dl> <p>To ease specifying string parameters, unrecognized bare keywords are converted to strings. So this works:</p>
<p><b>--opt</b> display.color-mode=<i>eight-bit</i>.</p>
<p>However, symbols and words starting with a number must still be quoted, i.e. you have to quote them twice to bypass shell quoting.</p> <dl> 
<dt><b>-r</b>, <b>--run</b> <i>script</i>/<i>file</i></dt> 
<dd>Execute the string provided as a JS script, or execute the supplied JS file. If the file ends in .mjs, it is executed as an ES module.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print information about the browser’s version, then exit.</dd> 
<dt><b>-C</b>, <b>--config</b> <i>file</i></dt> 
<dd>Override the default configuration search path. Both absolute and relative paths are allowed.</dd> 
<dt><b>-I</b>, <b>--input-charset</b> <i>charset</i></dt> 
<dd>Override the character set of all input files. Useful when Chawan is incorrectly recognizing the input character set.</dd>
</dl> <p>(If this happens often, consider changing the default input charset recognition list <i>encoding.document-charset</i> in the configuration.)</p> <dl> 
<dt><b>-M</b>, <b>--monochrome</b></dt> 
<dd>Force monochrome output. Formatting (bold/italic/etc.) is not affected. This is a shortcut for <b>-o</b> display.color-mode=<i>monochrome</i>.</dd> 
<dt><b>-O</b>, <b>--output-charset</b> <i>charset</i></dt> 
<dd>Override the output character set. This is a shortcut for <b>-o</b> encoding.display-charset=<i>charset</i>.</dd> 
<dt><b>-T</b>, <b>--type</b> <i>content-type</i></dt> 
<dd>Override the content type of all input files. Useful when the content type cannot be guessed from the file extension, or when reading a non-plaintext file from stdin.</dd> 
<dt><b>-V</b>, <b>--visual</b></dt> 
<dd>When no files/URLs are passed, open the page specified in <i>start.visual-home</i> instead of printing a help screen.</dd> 
<dt><b>--</b></dt> 
<dd>Interpret all following arguments as files. For example, you can open a file named <i>-o</i>, using <i>cha</i> <b>--</b> <i>-o</i>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Certain environment variables are read and used by Chawan.</p>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>When set, the default configuration stores temporary files inside this directory (and <i>/tmp/cha-tmp-user</i> otherwise.)</dd> 
<dt><b>HTTP_HOME</b>, <b>WWW_HOME</b></dt> 
<dd>When set, Chawan starts in visual mode by default and opens the page specified by one of these variables. <b>HTTP_HOME</b> takes precedence over <b>WWW_HOME</b>.</dd> 
<dt><b>CHA_DIR</b></dt> 
<dd>When set, it switches the configuration directory to the path specified.</dd> 
<dt><b>COLORTERM</b></dt> 
<dd>When set to <i>24bit</i> or <i>truecolor</i>, and the <i>display.color-mode</i> configuration option is set to <i>auto</i>, Chawan sets the color mode to true color.</dd> 
<dt><b>TERM</b></dt> 
<dd>Used by Chawan to adjust to terminal-specific quirks. When not set, defaults to <i>xterm</i>.</dd> 
<dt><b>VISUAL</b>, <b>EDITOR</b></dt> 
<dd>Used to determine the editor to use when the <i>external.editor</i> configuration option is not set.</dd> 
<dt><b>LINES</b>, <b>COLUMNS</b></dt> 
<dd>Used as fallback values when window size detection fails.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mancha</b>(1), <b>cha-config</b>(5), <b>cha-mailcap</b>(5), <b>cha-mime.types</b>(5), <b>cha-cgi</b>(5), <b>cha-urimethodmap</b>(5), <b>cha-protocols</b>(7), <b>cha-image</b>(7), <b>cha-css</b>(7), <b>cha-troubleshooting</b>(7), <b>cha-terminal</b>(7)</p>
