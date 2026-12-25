---
title: "paper(1)"
name: "paper"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paper/"
description: "paper – print paper size information"
---

<p>paper – print paper size information</p> <h2>SYNOPSIS</h2>
<pre><code>paper [OPTION...] [PAPER...|--all]</code></pre><h2>DESCRIPTION</h2>
<p>Print paper size information.</p>
<dl> 
<dt><b>--all</b></dt> 
<dd>show information about all known paper sizes</dd> 
<dt><b>--no-size</b></dt> 
<dd>do not show paper sizes (width followed by height)</dd> 
<dt><b>--unit</b> UNIT</dt> 
<dd>unit in which to show sizes [pt, mm, in; default: natural units]</dd> 
<dt><b>--help</b></dt> 
<dd>display this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl>
<p><b>paper</b> prints information about the given paper sizes, which can include the standard form of its name, its width and height. The output is designed to be both human- and machine-readable. The name is matched case-insensitively, and ignoring spaces.</p>
<p>If neither a paper size nor the <b>--all</b> option is given, the current paper size is used.</p>
<p>The current paper size is obtained by looking in order at the following values until a non-empty value is found. If no paper size is configured, paper exits with an error.</p>
<dl> 
<dt>•</dt> 
<dd>The <b>PAPERSIZE</b> environment variable</dd> 
<dt>•</dt> 
<dd>The user's default paper size in <b>$XDG_CONFIG_HOME/papersize</b></dd> 
<dt>•</dt> 
<dd>The current locale's default paper size (if supported by the system)</dd> 
<dt>•</dt> 
<dd>The system default paper size in <b>/etc/papersize</b></dd> 
<dt>•</dt> 
<dd>The first paper size in the system list</dd> 
<dt>•</dt> 
<dd>The first paper size in the user's list</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>PAPERSIZE</b></dt> 
<dd>Paper size to use.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/papersize</b></dt> 
<dd>System default paper size.</dd> 
<dt><b>$XDG_CONFIG_HOME/papersize</b></dt> 
<dd>User's default paper size.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Reuben Thomas.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/rrthomas/libpaper</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2022 Reuben Thomas &lt;rrt@sc3d.org&gt;. paper comes with ABSOLUTELY NO WARRANTY. You may redistribute copies of paper under the terms of the GNU General Public License version 3, or, at your option, any later version.See &lt;https://www.gnu.org/licenses/gpl-3.0.html&gt;.</p> <h2>SEE ALSO</h2>
<p><b>paperspecs</b>(5)</p>
