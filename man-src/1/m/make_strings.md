---

title: "make_strings(1)"
name: "make_strings"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_strings/"
description: "make_strings – tool to build lists of localizable strings from Objective-C files"
---

<p>make_strings – tool to build lists of localizable strings from Objective-C files</p>
 <h2>SYNOPSIS</h2>
<pre><code>make_strings [--help] [--verbose] [--aggresive-import] [--aggressive-match] [--aggressive-remove] [-L languages] files.[hmc...]</code></pre><h2>DESCRIPTION</h2>
<p><b>make_strings</b> parses Objective-C files and builds lists of localizable strings. It then creates new <i>.strings</i> files or merges the strings with existing <i>.strings</i> files. It's fairly intelligent when matching old and new strings, and produces <i>.strings</i> files that are (supposed to be) easy for a translator to work with.</p>
<p><b>make_strings</b> accepts the following options:</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints a short list of available options.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Prints additional information while processing.</dd> 
<dt><b>-L</b><i> languages</i></dt> 
<dd>Specify which languages to process. Multuple <b>-L</b> options are accepted, or multiple <i>languages</i> defined in one <b>-L</b> flag.</dd> 
<dt><b>--aggressive-import</b></dt> 
<dd>Activates <b>--aggresive-match</b> and automatically removes &quot;dummy&quot; entries that are added by importing <i>.strings</i> files which were not created by <b>make_strings</b> program. This option is suitable when <b>make_strings</b> is run for the first time and there is an existing <i>.strings</i> file which contains a fairly accurate translation.</dd> 
<dt><b>--aggressive-match</b></dt> 
<dd>This option will make <b>make_strings</b> assume that matching keys should have matching translations. This can save lots of work, but it increases the risk of erroneous translation.</dd> 
<dt><b>--aggressive-remove</b></dt> 
<dd>Removes obsolete strings/keys.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>make_strings -L &quot;English Swedish Russian&quot; *.[hm]</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7).</p>
 <h2>AUTHORS</h2>
<p><b>make_strings</b> was written Alexander Malmberg &lt;alexander@malmberg.org&gt;.</p>
<p>This manual page was added by Yavor Doganov &lt;yavor@gnu.org&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
