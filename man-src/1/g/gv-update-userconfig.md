---

title: "gv-update-userconfig(1)"
name: "gv-update-userconfig"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gv-update-userconfig/"
description: "gv-update-userconfig – update ~/.gv config file"
---

<p>gv-update-userconfig – update ~/.gv config file</p> <h2>SYNOPSIS</h2>
<pre><code>gv-update-userconfig [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>gv-update-userconfig</b> is a simple script to update an <b>.gv</b> config file to the current version of <b><a href="/docs/linux/man/1-gv/">gv</a></b>(1).</p>
<p>You can specify a file which is used instead of <b>.gv</b> by using the optional filename argument. This is useful if the environment variable XUSERSEARCHPATH is used.</p>
<p>This is done by removing all entries known to cause problems with the current version of GNU gv (i.e. the one the version of this program belongs to) and updating the version information in that file. This resets all problematic items back to the default values.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b>, <b>--usage</b></dt> 
<dd>displays a short help message</dd> 
<dt><b>-r</b></dt> 
<dd>removes all resources from <i>~</i><b>/.gv</b> that equal the default resources being shipped with GNU gv (ignoring whitespaces).</dd> 
<dt><b>-n</b></dt> 
<dd>switches to alternative navigation by adding resp. updating navigation resources to <i>~</i><b>/.gv</b>, i. e. after each page switch (except if selected by the page number) the page is scrolled to top (if switching forward) resp. to the bottom (if switching backward).</dd> 
<dt><b>-N</b></dt> 
<dd>switches to standard navigation by adding resp. updating navigation resources to <i>~</i><b>/.gv</b>.</dd> 
<dt><b>-s</b></dt> 
<dd>removes navigation resources from <i>~</i><b>/.gv</b> and therefore enables standard navigation.</dd> 
<dt><b>-i</b></dt> 
<dd>updates translation file. Using the optional filename parameter is strongly recommended for using this option. This option cannot be used together with any of the other options.   </dd>
</dl> <h2>BACKGROUND</h2>
<p>The <i>$(HOME)</i><b>/.gv</b> file is written by GNU gv when activating the <b>Save</b> button in one of the configuration dialogs.</p>
<p>The values in there are used, if there is no display-specific resource value (loaded from <i>$(HOME)</i><b>/.Xresources</b> at login time or manually <b><a href="/docs/linux/man/1-xrdb/">xrdb</a></b>(1)).</p>
<p>Sometimes older values miss things needed by the new GNU gv to work properly. This GNU gv will notice old (or missing) version information in this file and refuse to start until fixed.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gv/">gv</a></b>(1), <b><a href="/docs/linux/man/1-xrdb/">xrdb</a></b>(1).</p>
 <h2>COPYRIGHT</h2>
<p>This manpage is Copyright © 2008 Bernhard R. Link and can be used, copied, distributed and/or modified without restrictions. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
