---
title: "lirc-config-tool(1)"
name: "lirc-config-tool"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lirc-config-tool/"
description: "lirc-config-tool – tool to scan and generate lirc config files"
---

<p><b>lirc-config-tool</b> - tool to scan and generate lirc config files</p> <h2>SYNOPSIS</h2>
<p>lirc-config-tool -s|-u [ -c FILE]</p><p>lirc-config-tool [-o DIR] [-d] [-c FILE] [FILES]</p><p>lirc-config-tool -l</p><h2>OPTIONS</h2>
<p>Without options, generates all available application specific lircrc files in ~/.config/lirc. The optional [files] is a list of files to build or dump, as listed by -l.</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Scan lircd file for key symbols which are duplicated or not in namespace.</dd> 
<dt><b>-u</b></dt> 
<dd>Update existing lircd file to use key symbols in namespace.</dd> 
<dt><b>-l</b></dt> 
<dd>List available files to generate.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump file templates usable as stdin on stdout.</dd> 
<dt><b>-o</b> <i> &lt;dir&gt;</i></dt> 
<dd>Output directory, defaults to ~/.config/lirc</dd> 
<dt><b>-c</b> <i> &lt;lircd-filename&gt;</i></dt> 
<dd><a href="/docs/linux/man/8-lircd/">lircd</a>(8) config file, defaults to /etc/lirc/lircd.conf</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The script is designed to assist in the setup of the lirc(8) configuration files for ordinary remote controls. It is not aimed to handle full-blown keyboards or joystick devices. The generated lircrc files represents a starting point which will need further, manual refinements but might &quot;work&quot; in a basic sense in many cases.</p>
<p>The setup involves normalizing the lircd.conf to use symbols in the legal namespace, and to create application specific lircrc files which uses the normalized symbols.</p>
<p>To assist normalizing /etc/lircd.conf, the script can report symbols used which not are in the namespace. It can can also update many of these symbols to corresponding symbols within the namespace.</p>
<p>The script also can create application specific lircrc files such as mythtv.lircrc or vlc.lircrc. It then uses the normalized key symbols in /etc/lirdc.conf. By default, files are created in ~/.config/lirc.</p>
<p>Generated lircrc files basically combines known keys from /etc/lirc/lircd.conf with template data for an application. The process results in a lircrc file, a list a of unused keys and some entries which don't match any existing key. The unused keys and unmatched entries are written as comments into the generated file.</p>
<p>An 'illegal' key i. e., a key not in namespace, will not match any entry and will thus always be unused. However, it's perfectly possible to use it later on while manually modifying the lircrc files.</p>
<p>When updating files, script always makes backup copies.</p>
<p>The generated lircrc files are intended to be included in a main ~/.config/lircrc file. A minimal such might look like</p>
<dl> 
 
<dd>include ~/.config/lirc/mythtv.lircrc  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Scan /etc/lirc/lircd.conf for duplicated symbols and symbols not in namespace:</p>
<dl> 
 
<dd>lirc-config-tool -s</dd>
</dl>
<p>Update a local lircd.conf file to use symbols in namespace:</p>
<dl> 
 
<dd>lirc-config-tool -uc ./lircd.conf</dd>
</dl>
<p>List available files to generate:</p>
<dl> 
 
<dd>lirc-config-tool -l</dd>
</dl>
<p>Generate one of the files listed by -l, creates ~/.config/lirc/mythtv.lircrc:</p>
<dl> 
 
<dd>lirc-config-tool mythtv</dd>
</dl>
<p>Dump template data for mythtv:</p>
<dl> 
 
<dd>lirc-config-tool -d mythtv &gt;mythtv.lircdata</dd>
</dl>
<p>Use possibly edited data to create a modified mythtv.lircrc in current dir:</p>
<dl> 
 
<dd>lirc-config-tool -o . stdin &lt; mythtv.lircdata  </dd>
</dl> <h2>LIRCD.CONF CONVERSIONS</h2>
<p>The -s option simply reports all key symbols not in namespace. It also reports some symbols which although legal are inappropriate in this context, notably KEY_NUMERIC_0..KEY_NUMERIC_9. If present, duplicated keys are also reported.</p>
<p>The -u option converts several known symbols to their corresponding KEY_* symbols. Symbols which have names like KEY_WINDOWS but not are in namespace gets a X_ prefix e. g., KEY_WINDOWS -&gt; X_KEY_WINDOWS. The converted file thus guarantees that any key symbol starting with KEY_ is a legal symbol.</p>
<p>All known numeric keys such as '1', 'KEY_1', 'KEY_KP_1', 'KEY_NUMERIC_1 are converted to KEY_1.</p>
<p>All modifications are marked by comments in file.</p>
 <h2>EXTENDING</h2>
<p>The script can be extended to support more applications by providing a shell function named *.lircdata. E. g., to add a new application named &quot;my_app&quot; based on the built-in vlc application:</p>
<p> <br/> $ lirc-config-tool -d vlc &gt;my_app.lircdata <br/> $ function my_app_lircdata() <br/> &gt; { <br/> &gt; cat my_app.lircdata <br/> &gt; } <br/> $ export -f my_app_lircdata <br/> $ lirc-config-tool my_app</p>
 <h2>DATA FORMAT</h2>
<p>The script uses a simple, line-oriented format to represent the lircrc files. The purpose of the format is to be compact and thus to give a good overview, and also to be easy to parse. Each line is divided in comma-separated tokens. There are four kind of lines.</p>
<p>Comment lines begins with a '#'. These are copied verbatim to the output file.</p>
<p>The first data line represents global items, applicable to all entrys. The first word is the program name. It's used in the first 'program=' line. Following words, if present, are optional lines which will be appended to each entry in the file.</p>
<p>A data line starting with 'begin' or 'end' is a mode block designator. It's copied verbatim to output file.</p>
<p>All other data lines represents a button/config entry. The format is <br/> &lt;button&gt; &lt;config&gt; [extra]... <br/> The button value is used in the button = line, and the config item is used in the config = line. Both are mandatory. Following items, if any, are copied as verbatim lines to the entry.</p>
<p>An unlikely example: The data format</p>
<p> <br/> myprog, flags = quit <br/> begin volume_mode <br/> KEY_VOLUMEUP, volume-up, delay=4, repeat=1 <br/> KEY_VOLUMEDOWN, volume-down <br/> end volume_mode</p>
<p>translates to:</p>
<p> <br/> begin volume_mode <br/> begin <br/> program = myprog <br/> button = KEY_VOLUME_UP <br/> config = volume-up <br/> delay = 4 <br/> repeat = 1 <br/> flags = quit <br/> end <br/> begin <br/> program = myprog <br/> button = KEY_VOLUME_DOWN <br/> config = volume-down <br/> flags = quit <br/> end <br/> end volume_mode</p>
 <h2>COPYRIGHT</h2>
<p>License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-lircd/">lircd</a>(8) <br/> http://www.lirc.org/ - Main lirc documentation</p>
