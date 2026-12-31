---
title: "im-config(8)"
name: "im-config"
section: "8"
letter: "i"
url: "/docs/linux/man/8-im-config/"
description: "im-config – set up input method framework configuration"
---

<p>im-config – set up input method framework configuration</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>im-config [OPTION]</b></dt> 

</dl><h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>List all possible input method frameworks to STDOUT even if any associated packages are not installed on the system.</dd> 
<dt><b>-i</b></dt> 
<dd>List all installed input method frameworks to STDOUT.</dd> 
<dt><b>-d</b></dt> 
<dd>List default values to STDOUT.</dd> 
<dt><b>-r</b></dt> 
<dd>Report configuration values to STDOUT.</dd> 
<dt><b>-w</b></dt> 
<dd><i>&lt;input_method_name&gt;</i> <p>Wite the IM framework <i>&lt;input_method_name&gt;</i></p> </dd> 
<dt><b>-c</b></dt> 
<dd>Use console terminal dialog <b>-q</b> Quiet logging</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose logging</dd> 
<dt><b>-t</b></dt> 
<dd><i>&lt;function_name&gt;</i> <p>Test execute <i>&lt;function_name&gt;</i></p> </dd> 
<dt><b>-h</b></dt> 
<dd>Print this message <p>This program is normally invoked without options.</p> <p>Most of the options above are for debugging and self testing.</p>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>im-config</b> provides the framework to configure the input method framework on X11 system (i.e., for original X Window).</p>
 <h2>TROUBLESHOOT</h2>
<p>If you have any problem, see the output of:</p>
<p> <br/> journalctl -b -t im-config</p>
<p>If you experience problem around keyboard input, please file a bug report to the im-config package using reportbug(1) which automatically adds above output.</p>
<p>You can disable <b>im-config</b> as:</p>
<p> <br/> im-config -n none</p>
 <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/im-config/README.Debian</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Osamu Aoki &lt;osamu@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
