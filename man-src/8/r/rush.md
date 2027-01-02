---
title: "rush(8)"
name: "rush"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rush/"
description: "rush – restricted user shell"
---

<p>rush – restricted user shell</p> <h2>SYNOPSIS</h2>
<pre><code>rush [-htTx] [-C CHECK] [-D ATTR[,ATTR...]] [-c COMMAND] [-d NUMBER] [-i] [-u USER] [--debug NUMBER] [--dump=ATTR[,ATTR...]] [--help] [--show-default] [--trace] [--usage] [--version] [FILE]</code></pre><h2>NOTE</h2>
<p>This manpage is a short description of GNU <b>rush</b>. For a detailed discussion, including examples and usage recommendations, refer to the manual <b>GNU Rush -- a restricted user shell</b>, available in texinfo format. If the <b>info</b> reader and the rush documentation are properly installed on your system, the command</p>

<p><b>info rush</b></p>
<p>should give you access to the complete manual.</p>
<p>You can also view the manual using the info mode in <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1), or find it in various formats online at</p>

<p><b>http://www.gnu.org.ua/software/rush/manual</b></p>
<p>If any discrepancies occur between this manpage and the <b>Manual</b>, the later shall be considered the authoritative source.</p> <h2>DESCRIPTION</h2>
<p>GNU <b>rush</b> is a restricted user shell, designed for sites that provide limited remote access to their resources, such as svn or git repositories, scp, or the like.</p>
<p>Upon startup <b>rush</b> analyzes its command line and examines the set of configuration rules to determine what kind of access the user is to be granted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i>.</dd> 
<dt><b>-C</b>, <b>--security-check=</b><i>CHECK</i></dt> 
<dd>Add or remove configuration security check. The argument is one of the following:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Enable all checks.</dd> 
<dt><b>owner</b></dt> 
<dd>Check if the file is owned by root.</dd> 
<dt><b>iwgrp</b>, <b>groupwritablefile</b></dt> 
<dd>Check if the file is not group writable.</dd> 
<dt><b>iwoth</b>, <b>worldwritablefile</b></dt> 
<dd>Check if the file is not world writable.</dd> 
<dt><b>dir_iwgrp</b>, <b>groupwritabledir</b></dt> 
<dd>Check if the directory where the file resides is not group writable.</dd> 
<dt><b>dir_iwoth</b>, <b>worldwritabledir</b></dt> 
<dd>Check if the directory where the file resides is not world writable.</dd> 
<dt><b>link</b></dt> 
<dd>Check if the file is not a symbolic link to a file residing in a group or world writable directory.</dd>
</dl> <dl> 
<dt><b>-d</b>, <b>--debug=</b><i>NUMBER</i></dt> 
<dd>Set debugging level. The greater is the <i>NUMBER</i>, the more verbose is the logging. The debugging information is reported via <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) using <b>authpriv,</b> priority <b>debug</b>. Maximum meaningful value for <i>NUMBER</i> is <b>3</b>.</dd> 
<dt><b>-D</b>, <b>--dump=</b><i>ATTR</i>[<b>,</b><i>ATTR</i>...]</dt> 
<dd>Request dump mode. Arguments are the names of the attributes to be dumped, or the word <b>all</b> standing for all attributes. Refer to the GNU Rush manual for a detailed description.</dd> 
<dt><b>-i</b></dt> 
<dd>Emulate interactive access. Use this option to test whether and how does your configuration allow interactive access.</dd> 
<dt><b>--show-default</b></dt> 
<dd>Show default configuration.</dd> 
<dt><b>-t</b>, <b>--test</b>, <b>--lint</b></dt> 
<dd>Run in test mode. When this option is given, the following occurs:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>All diagnostic messages are redirected to standard error, instead of syslog.</dd> 
<dt>2.</dt> 
<dd>If a single non-option argument is present, it is taken as a name of the configuration file to use.</dd> 
<dt>3.</dt> 
<dd>The configuration file is parsed. If parsing fails, the program exits with the code 1.</dd> 
<dt>4.</dt> 
<dd>If the <b>-c</b> option is present, <b>rush</b> processes its argument as usual, except that the command itself is not executed.</dd>
</dl> <dl> 
<dt><b>-T</b></dt> 
<dd>Test scanner mode. This option is used by the <b>rush</b> testsuite.</dd> 
<dt><b>-u</b>, <b>--user=</b><i>NAME</i></dt> 
<dd>Supplies user name for use with <b>--test</b>.</dd> 
<dt><b>-x</b>, <b>--trace</b></dt> 
<dd>Print parser traces. When used twice, print lexical scanner traces as well. This option is intended for debugging.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rush.rc</b>(5), <b>rushlast</b>(1), <b>rushwho</b>(1).</p> <h2>AUTHORS</h2>
<p>Sergey Poznyakoff</p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-rush@gnu.org.ua&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2019 Sergey Poznyakoff <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
