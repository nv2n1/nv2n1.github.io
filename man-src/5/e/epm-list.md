---
title: "epm.list(5)"
name: "epm-list"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epm-list/"
description: "epm.list – epm list file format."
---

<p>epm.list – epm list file format.</p> <h2>DESCRIPTION</h2>
<p>Each <b><a href="/docs/linux/man/1-epm/">epm</a></b>(1) product has an associated list file that describes the files to include with the product. Comment lines begin with the &quot;#&quot; character and are ignored. All other non-blank lines must begin with a letter, dollar sign (&quot;$&quot;), or the percent sign (&quot;%&quot;) as follows:</p>
<dl> 
<dt>$name=value</dt> 
<dd>Sets the named variable to <i>value</i>. <b>Note:</b> Variables set in the list file are overridden by variables specified on the command-line or in the current environment.</dd> 
<dt>%arch all</dt> 
<dd>Uses following files and directives on all processor architectures.</dd> 
<dt>%arch <i>architecture [... architecture]</i></dt> 
<dd>Uses following files and directives on the named processor architectures.</dd> 
<dt>%arch !<i>architecture [... architecture]</i></dt> 
<dd>Uses following files and directives on all but the named processor architectures.</dd> 
<dt>%copyright <i>copyright notice</i></dt> 
<dd>Sets the copyright notice for the file.</dd> 
<dt>%description <i>description text</i></dt> 
<dd>Adds a line of descriptive text to the distribution. Multiple lines are supported.</dd> 
<dt>%format <i>format [... format]</i></dt> 
<dd>Uses following files and directives only if the distribution format is the same as <i>format</i>.</dd> 
<dt>%format !<i>format [... format]</i></dt> 
<dd>Uses following files and directives only if the distribution format is not the same as <i>format</i>.</dd> 
<dt>%if <i>variable</i> [... variable]</dt> 
 
<dt>%if !<i>variable</i> [... variable]</dt> 
 
<dt>%ifdef <i>variable</i> [... variable]</dt> 
 
<dt>%ifdef !<i>variable</i> [... variable]</dt> 
 
<dt>%elseif <i>variable</i> [... variable]</dt> 
 
<dt>%elseif !<i>variable</i> [... variable]</dt> 
 
<dt>%elseifdef <i>variable</i> [... variable]</dt> 
 
<dt>%elseifdef !<i>variable</i> [... variable]</dt> 
 
<dt>%else</dt> 
 
<dt>%endif</dt> 
<dd>Conditionally includes lines in the list file. The <i>%if</i> lines include the lines that follow if the named variables are (not) defined with a value. The <i>%ifdef</i> lines include the lines that follow if the named variables are (not) defined with any value. These conditional lines cannot be nested.</dd> 
<dt>%include <i>filename</i></dt> 
<dd>Includes files listed in <i>filename</i>.</dd> 
<dt>%incompat <i>product</i></dt> 
 
<dt>%incompat <i>filename</i></dt> 
<dd>Indicates that this product is incompatible with the named product or file.</dd> 
<dt>%install <i>script or program</i></dt> 
<dd>Specifies a script or program to be run after all files are installed. (This has been obsoleted by the %postinstall directive)</dd> 
<dt>%license <i>license file</i></dt> 
<dd>Specifies the file to display as the software license.</dd> 
<dt>%literal(section) <i>line</i></dt> 
 
<dt>%literal(section) &lt;<i>file</i></dt> 
 
<dt>%literal(section) &lt;&lt;<i>string</i></dt> 
<dd>Specifies format-specific literal data for packaging. Currently only supported for RPM and PKG packages.</dd> 
<dt>%packager <i>name of packager</i></dt> 
<dd>Specifies the name of the packager.</dd> 
<dt>%patch <i>script or program</i></dt> 
<dd>Specifies a script or program to be run after all files are patched. (This has been obsoleted by the %postpatch directive)</dd> 
<dt>%postinstall <i>script or program</i></dt> 
 
<dt>%postinstall &lt;<i>scriptfile</i></dt> 
 
<dt>%postinstall &lt;&lt;<i>string</i></dt> 
<dd>Specifies a script or program to be run after all files are installed.</dd> 
<dt>%postpatch <i>script or program</i></dt> 
 
<dt>%postpatch &lt;<i>scriptfile</i></dt> 
 
<dt>%postpatch &lt;&lt;<i>string</i></dt> 
<dd>Specifies a script or program to be run after all files are patched.</dd> 
<dt>%postremove <i>script or program</i></dt> 
 
<dt>%postremove &lt;<i>scriptfile</i></dt> 
 
<dt>%postremove &lt;&lt;<i>string</i></dt> 
<dd>Specifies a script or program to be run after removing files.</dd> 
<dt>%preinstall <i>script or program</i></dt> 
 
<dt>%preinstall &lt;<i>scriptfile</i></dt> 
 
<dt>%preinstall &lt;&lt;<i>string</i></dt> 
<dd>Specifies a script or program to be run before all files are installed.</dd> 
<dt>%prepatch <i>script or program</i></dt> 
 
<dt>%prepatch &lt;<i>scriptfile</i></dt> 
 
<dt>%prepatch &lt;&lt;<i>string</i></dt> 
<dd>Specifies a script or program to be run before all files are patched.</dd> 
<dt>%preremove <i>script or program</i></dt> 
 
<dt>%preremove &lt;<i>scriptfile</i></dt> 
 
<dt>%preremove &lt;&lt;<i>string</i></dt> 
<dd>Specifies a script or program to be run before removing files.</dd> 
<dt>%product <i>product name</i></dt> 
<dd>Specifies the product name.</dd> 
<dt>%readme <i>readme file</i></dt> 
<dd>Specifies a README file to be included in the distribution.</dd> 
<dt>%remove <i>script or program</i></dt> 
<dd>Specifies a script or program to be run before removing files. (This has been obsoleted by the %preremove directive)</dd> 
<dt>%release <i>number</i></dt> 
<dd>Specifies the release or build number of a product (defaults to 0).</dd> 
<dt>%replaces <i>product</i></dt> 
<dd>Indicates that this product replaces the named product.</dd> 
<dt>%requires <i>product</i></dt> 
 
<dt>%requires <i>filename</i></dt> 
<dd>Indicates that this product requires the named product or file.</dd> 
<dt>%subpackage</dt> 
 
<dt>%subpackage <i>name</i></dt> 
<dd>Selects the named subpackage; if no name is given, selects the main (parent) package.</dd> 
<dt>%vendor <i>vendor or author name</i></dt> 
<dd>Specifies the vendor or author of the product.</dd> 
<dt>%version <i>version number</i></dt> 
<dd>Specifies the version number of the product.</dd> 
<dt>%system <i>system[-release] [... system[-release]]</i></dt> 
<dd>Specifies that the following files should only be used for the specified operating systems and releases.</dd> 
<dt>%system !<i>system[-release] [... system[-release]]</i></dt> 
<dd>Specifies that the following files should not be used for the specified operating systems and releases.</dd> 
<dt>%system all</dt> 
<dd>Specifies that the following files are applicable to all operating systems.</dd> 
<dt>c <i>mode user group destination source</i></dt> 
 
<dt>C <i>mode user group destination source</i></dt> 
<dd>Specifies a configuration file for installation. The second form specifies that the file has changed or is new and should be included as part of a patch. Configuration files are installed as &quot;destination.N&quot; if the destination already exists.</dd> 
<dt>d <i>mode user group destination -</i></dt> 
 
<dt>D <i>mode user group destination -</i></dt> 
<dd>Specifies a directory should be created when installing the software. The second form specifies that the directory is new and should be included as part of a patch.</dd> 
<dt>f <i>mode user group destination source [nostrip()]</i></dt> 
 
<dt>F <i>mode user group destination source [nostrip()]</i></dt> 
<dd>Specifies a file for installation. The second form specifies that the file has changed or is new and should be included as part of a patch. If the &quot;nostrip()&quot; option is included, the file will not be stripped before the installation is created.</dd> 
<dt>f <i>mode user group destination source/pattern [nostrip()]</i></dt> 
 
<dt>F <i>mode user group destination source/pattern [nostrip()]</i></dt> 
<dd>Specifies one or more files for installation using shell wildcard patterns. The second form specifies that the files have changed or are new and should be included as part of a patch. If the &quot;nostrip()&quot; option is included, the file will not be stripped before the installation is created.</dd> 
<dt>i <i>mode user group service-name source [&quot;options&quot;]</i></dt> 
 
<dt>I <i>mode user group service-name source [&quot;options&quot;]</i></dt> 
<dd>Specifies an initialization script for installation. The second form specifies that the file has changed or is new and should be included as part of a patch. Initialization scripts are stored in /etc/software/init.d and are linked to the appropriate system-specific directories for run levels 0, 2, 3, and 5. Initialization scripts <b>must</b> accept at least the <i>start</i> and <i>stop</i> commands. The optional <i>options</i> following the source filename can be any of the following:</dd> 
<dt> <br/> order(<i>string</i>)</dt> 
<dd>Specifies the relative startup order compared to the required and used system functions. Supported values include First, Early, None, Late, and Last (macOS only).</dd> 
<dt> <br/> provides(<i>name(s)</i>)</dt> 
<dd>Specifies names of system functions that are provided by this startup item (macOS only).</dd> 
<dt> <br/> requires(<i>name(s)</i>)</dt> 
<dd>Specifies names of system functions that are required by this startup item (macOS only).</dd> 
<dt> <br/> runlevel(<i>levels</i>)</dt> 
<dd>Specifies the run levels to use.</dd> 
<dt> <br/> start(<i>number</i>)</dt> 
<dd>Specifies the starting sequence number from 00 to 99.</dd> 
<dt> <br/> stop(<i>number</i>)</dt> 
<dd>Specifies the ending sequence number from 00 to 99.</dd> 
<dt> <br/> uses(<i>name(s)</i>)</dt> 
<dd>Specifies names of system functions that are used by this startup item (macOS only).  </dd> 
<dt>l <i>mode user group destination source</i></dt> 
 
<dt>L <i>mode user group destination source</i></dt> 
<dd>Specifies a symbolic link in the installation. The second form specifies that the link has changed or is new and should be included as part of a patch.</dd> 
<dt>R <i>mode user group destination</i></dt> 
<dd>Specifies that the file is to be removed upon patching. The <i>user</i> and <i>group</i> fields are ignored. The <i>mode</i> field is only used to determine if a check should be made for a previous version of the file.</dd>
</dl> <h2>LIST VARIABLES</h2>
<p><i>EPM</i> maintains a list of variables and their values which can be used to substitute values in the list file. These variables are imported from the current environment and taken from the command-line and list file as provided. Substitutions occur when the variable name is referenced with the dollar sign ($):</p>
<pre>
    %postinstall &lt;&lt;EOF
    echo What is your name:
    read $$name
    Your name is $$name
    EOF
    f 0555 root sys ${bindir}/foo foo
    f 0555 root sys $datadir/foo/foo.dat foo.dat</pre>
<p>Variable names can be surrounded by curley brackets (${name}) or alone ($name); without brackets the name is terminated by the first slash (/), dash (-), or whitespace. The dollar sign can be inserted using $$.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-epm/">epm</a></b>(1), <b><a href="/docs/linux/man/1-epminstall/">epminstall</a></b>(1), <b><a href="/docs/linux/man/1-mkepmlist/">mkepmlist</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2020 by Michael R Sweet, All Rights Reserved. Copyright © 2020 by Jim Jagielski, All Rights Reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<p> <br/> http://www.apache.org/licenses/LICENSE-2.0</p>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p>
