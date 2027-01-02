---
title: "dict_lookup(1)"
name: "dict_lookup"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dict_lookup/"
description: "dict_lookup – DICT Protocol Client"
---

<p>dict_lookup – DICT Protocol Client</p> <h2>SYNOPSIS</h2>
<pre><code>dict_lookuop [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dict_lookup</b> reads X selection, then open <b>terminal</b> emulator and run <b>dict</b> client in it allowing user to view content using <b>pager</b>. It makes sense to configure launching dict_lookup on a keyboard shortcut in the window manager.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>display help message.</dd> 
<dt><b>-x</b><i> x</i></dt> 
<dd>X coordinate of terminal emulator.</dd> 
<dt><b>-x</b><i> Y</i></dt> 
<dd>Y coordinate of terminal emulator.</dd> 
<dt><b>-s</b><i> WxH</i></dt> 
<dd>width and height of terminal emulator separated by 'x'.</dd> 
<dt><b>-q</b><i> query</i></dt> 
<dd>query, if it is specified, X selection is not read.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>dict_lookup</b> recognizes the following environment variables. The default value is specified in square brackets.</p>
<dl> 
<dt><b>D_AWK_PROG</b></dt> 
<dd>AWK interpreter to use. [<i>awk</i>]</dd> 
<dt><b>D_XCLIP_PROG</b></dt> 
<dd>xclip application. [<i>xclip</i>]</dd> 
<dt><b>D_XTERM_PROG</b></dt> 
<dd>xterm or equivalent terminal emulator. [<i>xterm</i>]</dd> 
<dt><b>D_UTF8_LOCALE</b></dt> 
<dd>UTF-8 locale. [<i>first available UTF-8 locale on system</i>]</dd> 
<dt><b>D_DICT_PROG</b></dt> 
<dd>Dictionary client program. [<i>dict</i>]</dd> 
<dt><b>D_DICT_SERVER</b></dt> 
<dd>Option for dictionary client specifying the server. [<i>-h dict.org</i>]</dd> 
<dt><b>D_DICT_PORT</b></dt> 
<dd>Option for dictionary client specifying the port. [<i>-p 2628</i>]</dd> 
<dt><b>D_DICT_DB_OPT</b></dt> 
<dd>Option for dictionary client specifying the database. [<i>-d foldoc</i>]</dd> 
<dt><b>D_XTERM_CLASS</b></dt> 
<dd>Option for terminal emulator specifying the class. [<i>-class XTerm</i>]</dd> 
<dt><b>D_XTERM_NAME</b></dt> 
<dd>Option for terminal emulator specifying the name. [<i>-name xterm_dict</i>]</dd> 
<dt><b>D_XTERM_TITLE</b></dt> 
<dd>Option for terminal emulator specifying the title. [<i>-title dict_lookup</i>]</dd> 
<dt><b>D_TEXT_WIDTH</b></dt> 
<dd>Program calculating text width for given text. [<i>cyrillic_text_width</i>] <br/> cyrillic_text_width doesn't work correctly for Japanese, Korean, Chinese and some other languages.</dd> 
<dt><b>D_TERM_X</b></dt> 
<dd>Terminal emulator X coordinate. [<i>+200</i>]</dd> 
<dt><b>D_TERM_Y</b></dt> 
<dd>Terminal emulator Y coordinate. [<i>+200</i>]</dd> 
<dt><b>D_TERM_H</b></dt> 
<dd>Terminal emulator height. [<i>+40</i>]</dd> 
<dt><b>D_PAGER</b></dt> 
<dd>Pager. [<i>less -R</i>]</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dict</b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1), <b>dictd</b>(8), <b>http://www.dict.org,</b> <b>RFC 2229</b></p>
