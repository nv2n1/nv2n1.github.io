---

title: "byobu-disable-prompt(1)"
name: "byobu-disable-prompt"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byobu-disable-prompt/"
description: "byobu-prompt, byobu-enable-prompt, byobu-disable-prompt – add and remove a nice color prompt with a previous command timer to your shell configuration"
---

<p>byobu-prompt, byobu-enable-prompt, byobu-disable-prompt – add and remove a nice color prompt with a previous command timer to your shell configuration</p>
 <h2>SYNOPSIS</h2>
<p>byobu-prompt</p><dl> 
<dt><b>byobu-enable-prompt</b></dt> 
 
<dt><b>byobu-disable-prompt</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Byobu provides a special PS0 and PS1 prompt command, compatible with Bash shells. It will display the previous command's total runtime and exit code, if it's not zero. It will use 3 separate colors for the local username, hostname, and the current working directory.</p>
<p><b>byobu-enable-prompt</b> will add one line to your <i>~/.bashrc</i>.</p>
<p>You can safely remove the line from your <i>~/.bashrc</i>, which ends in <b>#byobu-prompt</b>.</p>
<p><b>byobu-disable-prompt</b> will remove its color configuration from <i>~/.bashrc</i>.</p>
<p><b>byobu-prompt</b> is an interactive wrapper of the previous two tools.</p>
 <h2>BUGS</h2>
<p>This is currently only compatible with <b><a href="/docs/linux/man/1-bash/">bash</a>(1)</b>.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1)</dt> 
 
<dt><b>https://byobu.org</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage and the utility were written by Dustin Kirkland &lt;kirkland@byobu.org&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>The complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i> on Debian/Ubuntu systems, or in <i>/usr/share/doc/fedora-release-*/GPL</i> on Fedora systems, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
