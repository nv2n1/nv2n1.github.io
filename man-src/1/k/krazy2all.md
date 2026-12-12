---

title: "krazy2all(1)"
name: "krazy2all"
section: "1"
letter: "k"
url: "/docs/linux/man/1-krazy2all/"
description: "krazy2all – Sanity checks KDE source code."
---

<p> krazy2all &#8211; Sanity checks KDE source code. </p>
<h2>SYNOPSIS</h2>
<p> krazy2all [options]</p>
<h2>DESCRIPTION</h2>
<p> krazy2all finds all supported files within the current directory tree and runs the krazy2 checker on all of them, producing 1 concise report in the specified export format.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--help</code></dt>
<dd> Print help message and exit.</dd>
<dt><code>--version</code></dt>
<dd> Print version information and exit.</dd>
<dt><code>--list</code></dt>
<dd> Print a list of all available checker programs and exit.</dd>
<dt><code>--list-types</code></dt>
<dd> Print a list of the support file types and exit.</dd>
<dt><code>--ignorerc</code></dt>
<dd> Ignore .krazy files.</dd>
<dt><code>--config</code> &lt;krazyrc&gt;</dt>
<dd> Read settings from the specified krazyrc configuration file only. All other configuration files will be ignored, including those found in the user&#8217;s home directory or in the current working directory.</dd>
<dt><code>--dry-run</code></dt>
<dd> With this option the checker programs aren&#8217;t run; instead, the command line for each check that would be run is printed.</dd>
<dt><code>--priority</code> &lt;low|normal|high|important|all&gt;</dt>
<dd> Tell each checker program to report issues with the specified priority only. This option is useful to help put issues into &#8220;fix-first&#8221; order. </dd>
<p> Supported priorites are:<br/>
&nbsp;&nbsp;low -&gt;&nbsp;print low priority issues only<br/>
&nbsp;&nbsp;normal -&gt;&nbsp;print normal priority issues only<br/>
&nbsp;&nbsp;high -&gt;&nbsp;print high priority issues only<br/>
&nbsp;&nbsp;important -&gt;&nbsp;print issues with normal or high priority<br/>
&nbsp;&nbsp;all -&gt;&nbsp;print all issues&nbsp;(default)</p>
<dt><code>--strict</code> &lt;normal|super|all&gt;</dt>
<dd> Tell each checker program to report issues match the strictness level only. Use this option to help filter out issues of less importance. </dd>
<p> Support strictness levels are:<br/>
&nbsp;&nbsp;normal -&gt;&nbsp;print non-super strict issues only<br/>
&nbsp;&nbsp;super -&gt;&nbsp;print super strict issues only<br/>
&nbsp;&nbsp;all -&gt;&nbsp;print all issues&nbsp;(default)</p>
<dt><code>--check</code> &lt;prog[,prog1,prog2,&#8230;,progN]&gt;</dt>
<dd> Run the specified checker program(s) only. You may not combine this option with <code>--check-sets</code>. </dd>
<p> Use the <code>--list</code> option to show the list of available checkers.</p>
<dt><code>--check-sets</code> &lt;set[,set1,set2,&#8230;,setN]&gt;</dt>
<dd> Run the checker programs belonging to the specified set(s) only. You may not combine this option with <code>--check</code>. </dd>
<p> Use the <code>--list-sets</code> option to see the list of available check sets and programs.</p>
<dt><code>--exclude</code> &lt;prog[,prog1,prog2,&#8230;,progN]&gt;</dt>
<dd> Do <code>NOT</code> run the specified checker program(s).</dd>
<dt><code>--extra</code> &lt;prog[,prog1,prog2,&#8230;,progN]&gt;</dt>
<dd> Add the specified &#8220;extra&#8221; program(s) to the list of checkers to run. Use the &#8211;list option to show the list of available &#8220;extra&#8221; checkers; they will be marked with the tag [EXTRA] by the checker description line.</dd>
<dt><code>--types</code> &lt;type[,type1,type2,&#8230;,typeN]&gt;</dt>
<dd> Check the specified file type(s) only.</dd>
<dt><code>--exclude-types</code> &lt;type[,type1,type2,&#8230;,typeN]&gt;</dt>
<dd> Do NOT check the specified file type(s).</dd>
<dt><code>--export</code> &lt;text|textlist|textedit|xml&gt;</dt>
<dd> Output in one of the following formats:<br/>
&nbsp;&nbsp;text&nbsp;(default)<br/>
&nbsp;&nbsp;textlist -&gt;&nbsp;plain old text, 1 offending file-per-line<br/>
&nbsp;&nbsp;textedit -&gt;&nbsp;text formatted for IDEs, 1 issue-per-line&nbsp;(file:line:issue)<br/>
&nbsp;&nbsp;xml -&gt;&nbsp;XML&nbsp;formatted</dd>
<dt><code>--title</code></dt>
<dd> Give the output report a project title.</dd>
<dt><code>--cms</code></dt>
<dd> An acronym for &#8220;component/module/subdir&#8221;. Used to write the breadcrumbs line in the XML output. Must be a slash-delimited triple containing the component, module, and subdir which is being scanned.</dd>
<dt><code>--brief</code></dt>
<dd> Only print the output for checkers that have at least 1 issue.</dd>
<dt><code>--quiet</code></dt>
<dd> Suppress all output messages.</dd>
<dt><code>--verbose</code></dt>
<dd> Print the offending content for each file processed</dd></dl>
<h2>ENVIRONMENT</h2>
<p> KRAZY_PLUGIN_PATH &#8211; this is a colon-separated list of paths which is searched when locating plugins. By default, plugins are searched for in the path <i></i>$TOP<i>/lib/krazy2/krazy-plugins:krazy-plugins</i>. </p>
<p> KRAZY_EXTRA_PATH &#8211; this is a colon-separated list of paths which is searched when locating &#8220;extra&#8221; plugins. By default, the &#8220;extras&#8221; are searched for in the path <i></i>$TOP<i>/lib/krazy2/krazy-extras:krazy-extras</i>. </p>
<p> KRAZY_SET_PATH &#8211; this is a colon-separated list of paths which is searched when locating checker sets. By default, the sets are searched for in the path <i></i>$TOP<i>/lib/krazy2/krazy-sets:krazy-sets</i>. </p>
<p> where <tt>$TOP</tt> is the top-level installation directory (eg. <i>/usr/local</i>, <i>/usr/local/Krazy2</i>)</p>
<h2>EXIT STATUS</h2>
<p> In normal operation, krazy2all exits with a status 0. </p>
<p> If a command line option was incorrectly provided, krazy2all exits with status=1. </p>
<p> If krazy2all was envoked with the <code>--help</code>, <code>--version</code> <code>--list</code> or <code>--list-types</code> options it will exit with status=0.</p>
<h2>COPYRIGHT</h2>
<p> Copyright (c) 2005-2010 by Allen Winter &lt;winter [at] kde.org&gt; </p>
<p> This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. </p>
<p> This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details. </p>
<p> You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
<h2>FILES</h2>
<p> <i>.krazy</i> (see <i>krazyrc</i>(5)) </p>
<p> krazy2all looks up the current working directory tree for a <i>.krazy</i> file in the project subdirectory. Only <i>.krazy</i> files found at the project subdirectory level are read. </p>
<p> For example, if the current working dir is <i>/my/kde/trunk/KDE/kdepimlibs/kcal/versit</i>, then krazy2all will look for <i>/my/kde/trunk/KDE/kdepimlibs/kcal/.krazy</i>, since kcal is the project within the kdepimlibs module. </p>
<p> If the current working dir is not within a KDE module, or if the current working dir is above a project subdir, then a <i>.krazy</i> file will not be read.</p>
<h2>SEE ALSO</h2>
<p> <i>krazyrc</i>(5), <i><a href="/docs/linux/man/1-krazy2/">krazy2</a></i>(1), <i><a href="/docs/linux/man/1-krazy2xml/">krazy2xml</a></i>(1)</p>
<h2>AUTHORS</h2>
<p> Allen Winter, &lt;winter [at] kde.org&gt; </p>
