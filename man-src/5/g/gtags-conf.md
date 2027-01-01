---
title: "gtags.conf(5)"
name: "gtags-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gtags-conf/"
description: "gtags.conf – configuration data for GNU Global"
---

<p>gtags.conf – configuration data for GNU Global</p> <h2>SYNOPSIS</h2>
<pre><code>´gtags.conf´
´~/.globalrc´</code></pre><h2>DESCRIPTION</h2>
<p>´gtags.conf´ has configuration data for <b><a href="/docs/linux/man/1-global/">global</a></b>(1), <b><a href="/docs/linux/man/1-gozilla/">gozilla</a></b>(1), <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1) and <b><a href="/docs/linux/man/1-htags/">htags</a></b>(1). They look for the following files in this order, and read from the first one that exists and is readable.</p>
<dl> 
<dt>(1) --gtagsconf <i>file</i></dt> 
 
<dt>(2) $GTAGSCONF</dt> 
 
<dt>(3) [project root]/gtags.conf</dt> 
 
<dt>(4) [project root]/[objdir]/gtags.conf</dt> 
 
<dt>(5) $HOME/.globalrc</dt> 
 
<dt>(6) /etc/gtags.conf</dt> 
 
<dt>(7) [sysconfdir]/gtags.conf</dt> 

</dl>
<p>[sysconfdir] is ´/usr/local/etc´ by default; you can change it by the --sysconfdir option of the configure script. [objdir] is ´obj´ by default; you can change it by <b>GTAGSOBJDIR</b> or <b>MAKEOBJDIR</b>.</p>
<p>Its syntax is similar to <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5) except for some extensions described later. A file includes one or more records. You should select a record using a label. Default label is ´default´. If <b>GTAGSLABEL</b> is set, its value is used. Please be aware the meaning of ´default´ is different from that of <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5).</p>
<p>Lines starting with ´#´ are ignored. A record consists of one or more fields separated by ´:´ and ends with a newline. The first field must have a label name. Each field of the rest has a variable definition. There are three types in those variables.</p>
<dl> 
<dt>Boolean: This type has no value; existence of variable means true else false.</dt> 
 
<dt>Number: This type has a number value after ´#´.</dt> 
 
<dt>String: This type has a string value after ´=´.</dt> 
<dd>Most variables are relevant to string type.</dd>
</dl>
<p>If data includes ´:´ or newline, you need to quote it by ´\'. An empty field is permitted, but it doesn't make sense.</p>
<p>When there is more than one definition, the previous one is adopted. Exceptionally, all values of <b>skip</b>, <b>langmap</b> and <b>gtags_parser</b> are adopted and connected respectively.</p> <h2>Variable substitution</h2>
<p>Variable substitution similar to <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) is available. You can refer to any string variable using ´$´ prefix. For example, the following <b>b</b> has a value ´XYZ´.</p>
<pre>:a=Y:b=X${a}Z:</pre> <h2>Including another record</h2>
<p><b>Tc</b> is a special variable; it reads in definitions in another record. It is similar to the <b>tc</b> of <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5). Its syntax is as follows: <br/> <b>tc</b>=<i>label</i>[@<i>file</i>] <br/> If only a <i>label</i> is given, <b>tc</b> is read from a record specified by the <i>label</i> in the same file. If @<i>file</i> is also given, <b>tc</b> is read from a record specified by the <i>label</i> in the specified <i>file</i>. <i>File</i> should be an absolute path, and should not include variables. Different from <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5), you can use <b>tc</b> anytime anywhere.</p> <h2>CONFIGURATION</h2>
<p>About variables for each command, please see each manual.</p>
<p>You can use the following environment variables as a string variable. If these variables are set then environment variables of the same name are set before command execution. <br/> <b>GREP_COLOR</b> <br/> <b>GREP_COLORS</b> <br/> <b>GTAGSBLANKENCODE</b> <br/> <b>GTAGSCACHE</b> <br/> <b>GTAGSFORCECPP</b> <br/> <b>GTAGSGLOBAL</b> <br/> <b>GTAGSGTAGS</b> <br/> <b>GTAGSLIBPATH</b> <br/> <b>GTAGSLOGGING</b> <br/> <b>GTAGSTHROUGH</b> <br/> <b>GTAGS_OPTIONS</b> <br/> <b>HTAGS_OPTIONS</b> <br/> <b>MAKEOBJDIR</b> <br/> <b>MAKEOBJDIRPREFIX</b> <br/> <b>TMPDIR</b> <br/>
</p>
<p>The following variables are also available as a string variable. By default, each of them has a directory path given by the configure script. <br/> <b>bindir</b> <br/> <b>datadir</b> <br/> <b>libdir</b> <br/> <b>localstatedir</b> <br/> <b>sysconfdir</b> <br/>
</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of the commands.</p>
<dl> 
<dt><b>GTAGSCONF</b></dt> 
<dd>If this variable is set, the value is used as a configuration file.</dd> 
<dt><b>GTAGSLABEL</b></dt> 
<dd>If this variable is set, the value is used as a label of the configuration file. The default is <i>default</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-global/">global</a></b>(1), <b><a href="/docs/linux/man/1-gozilla/">gozilla</a></b>(1), <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1), <b><a href="/docs/linux/man/1-htags/">htags</a></b>(1).</p>
<p>GNU Global source code tag system <br/> (http://www.gnu.org/software/global/).</p> <h2>HISTORY</h2>
<p>The <b>gtags.conf</b> file appeared in Global-3.0 (1998).</p>
