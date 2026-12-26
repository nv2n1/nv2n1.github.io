---
title: "deb-substvars(5)"
name: "deb-substvars"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-substvars/"
description: "deb-substvars – Debian source substitution variables"
---

<p>deb-substvars – Debian source substitution variables</p> <h2>SYNOPSIS</h2>
<pre><code>debian/substvars, debian/binary-package.substvars, variables</code></pre><h2>DESCRIPTION</h2>
<p>Before <b>dpkg-source</b>, <b>dpkg-gencontrol</b> and <b>dpkg-genchanges</b> write their control information (to the source control file <b>.dsc</b> for <b>dpkg-source</b> and to standard output for <b>dpkg-gencontrol</b> and <b>dpkg-genchanges</b>) they perform some variable substitutions on the output file.</p> <h3>Variable Syntax</h3>
<p>A variable substitution has the form <b>${</b><i>variable-name</i><b>}</b>. Variable names consist of alphanumerics (a-zA-Z0-9), hyphens (-) and colons (:) and start with an alphanumeric, and are case-sensitive, even though they might refer to other entities which are case-preserving. Variable substitutions are performed repeatedly until none are left; the full text of the field after the substitution is rescanned to look for more substitutions.</p> <h3>File Syntax</h3>
<p>Substitution variables can be specified in a file. These files consist of lines with variable assignments, that start with the variable name, immediately followed by an assignment operator, and then the value. Each operator gives the variable specific attributes. Trailing whitespace on each line, blank lines, and lines starting with a <b>#</b> symbol (comments) are ignored.</p>
<p>The following operators are supported:</p>
<dl> 
<dt><b>=</b></dt> 
<dd>Assigns a normal substitution variable.</dd> 
<dt><b>?=</b></dt> 
<dd>Assigns an optional substitution variable which will emit no warnings even if unused. <p>Supported since dpkg 1.21.8.</p> </dd> 
<dt><b>!=</b></dt> 
<dd>Assigns a required substitution variable which will error out if unused. <p>Supported since dpkg 1.22.7.</p> </dd> 
<dt><b>$=</b></dt> 
<dd>Assigns an implicit substitution variable which will get automatically instantiated as a field, if that field is not defined for <b>.dsc</b> and <b>.deb</b> control files. <p>The variable name needs to be formed as a namespace followed by a colon (‘<b>:</b>’) and then the field name, such as <b>tool:Depends</b>. All implicit variables for any namespace matching the same field will get concatenated using a known field separator, or a space if the field separator is unknown.</p> <p>Supported since dpkg 1.23.0.</p> </dd>
</dl>
<p>For example &quot;some-package:Depends?=other-package (= 1.0), the-package&quot;.</p> <h3>Substitution</h3>
<p>Variables can be set using the <b>-V</b> common option. They can be also specified in the file <b>debian/substvars</b> (or whatever other file is specified using the <b>-T</b> common option).</p>
<p>After all the substitutions have been done each occurrence of the string <b>${}</b> (which is not an actual substitution variable) is replaced with a <b>$</b> sign. This can be used as an escape sequence such as <b>${}{</b><i>VARIABLE</i><b>}</b> which will end up as <b>${</b><i>VARIABLE</i><b>}</b> on the output.</p>
<p>If a variable is referred to but not defined it generates a warning and an empty value is assumed.</p>
<p>While variable substitution is done on all control fields, some of those fields are used and needed during the build when the substitution did not yet occur. That's why you can't use variables in the <b>Package</b>, <b>Source</b> and <b>Architecture</b> fields.</p>
<p>Variable substitution happens on the content of the fields after they have been parsed, thus if you want a variable to expand over multiple lines you do not have to include a space after the newline. This is done implicitly when the field is output. For example, if the variable <b>${Description}</b> is set to &quot;foo is bar.${Newline}foo is great.&quot; and if you have the following field:</p>

<pre> Description: foo application
  ${Description}
  .
  More text.
</pre>
<p>It will result in:</p>

<pre> Description: foo application
  foo is bar.
  foo is great.
  .
  More text.
</pre> <h3>Built-in Variable</h3>
<p>Additionally, the following standard variables are always available:</p>
<dl> 
<dt><b>Arch</b></dt> 
<dd>The current host architecture (i.e. the architecture the package is being built for, the equivalent of <b>DEB_HOST_ARCH</b>).</dd> 
<dt><b>vendor:Name</b></dt> 
<dd>The current vendor name (since dpkg 1.20.0). This value comes from the <b>Vendor</b> field for the current vendor's origin file, as <b><a href="/docs/linux/man/1-dpkg-vendor/">dpkg-vendor</a></b>(1) would retrieve it.</dd> 
<dt><b>vendor:Id</b></dt> 
<dd>The current vendor ID (since dpkg 1.20.0). This is just the lowercase variant of <b>vendor:Name</b>.</dd> 
<dt><b>source:Version</b></dt> 
<dd>The source package version (since dpkg 1.13.19).</dd> 
<dt><b>source:Upstream-Version</b></dt> 
<dd>The upstream source package version, including the Debian version epoch if any (since dpkg 1.13.19).</dd> 
<dt><b>binary:Version</b></dt> 
<dd>The binary package version (which may differ from <b>source:Version</b> in a binNMU for example; since dpkg 1.13.19).</dd> 
<dt><b>Source-Version</b></dt> 
<dd>The source package version (from the changelog file). This variable is now <b>obsolete</b> and emits an error when used as its meaning is different from its function, please use the <b>source:Version</b> or <b>binary:Version</b> as appropriate.</dd> 
<dt><b>source:Synopsis</b></dt> 
<dd>The source package synopsis, extracted from the source stanza <b>Description</b> field, if it exists (since dpkg 1.19.0).</dd> 
<dt><b>source:Extended-Description</b></dt> 
<dd>The source package extended description, extracted from the source stanza <b>Description</b> field, if it exists (since dpkg 1.19.0).</dd> 
<dt><b>Installed-Size</b></dt> 
<dd>The approximate total size of the package's installed files. This value is copied into the corresponding control file field; setting it will modify the value of that field. If this variable is not set <b>dpkg-gencontrol</b> will compute the default value by accumulating the size of each regular file and symlink rounded to 1 KiB used units, and a baseline of 1 KiB for any other filesystem object type. With hardlinks only being counted once as a regular file. <p><b>Note</b>: Take into account that this can only ever be an approximation, as the actual size used on the installed system will depend greatly on the filesystem used and its parameters, which might end up using either more or less space than the specified in this field.</p> </dd> 
<dt><b>Extra-Size</b></dt> 
<dd>Additional disk space used when the package is installed. If this variable is set its value is added to that of the <b>Installed-Size</b> variable (whether set explicitly or using the default value) before it is copied into the <b>Installed-Size</b> control file field.</dd> 
<dt><b>S:</b><i>field-name</i></dt> 
<dd>The value of the source stanza field <i>field-name</i> (which must be given in the canonical capitalization; since dpkg 1.18.11). Setting these variables has no effect other than on places where they are expanded explicitly. These variables are only available when generating binary control files.</dd> 
<dt><b>F:</b><i>field-name</i></dt> 
<dd>The value of the output field <i>field-name</i> (which must be given in the canonical capitalization). Setting these variables has no effect other than on places where they are expanded explicitly.</dd> 
<dt><b>Format</b></dt> 
<dd>The <b>.changes</b> file format version generated by this version of the source packaging scripts. If you set this variable the contents of the <b>Format</b> field in the <b>.changes</b> file will change too.</dd> 
<dt><b>Newline</b>, <b>Space</b>, <b>Tab</b></dt> 
<dd>These variables each hold the corresponding character.</dd> 
<dt><b>shlibs:</b><i>dependencyfield</i></dt> 
<dd>Variable settings with names of this form are generated by <b>dpkg-shlibdeps</b>.</dd> 
<dt><b>dpkg:Upstream-Version</b></dt> 
<dd>The upstream version of dpkg (since dpkg 1.13.19).</dd> 
<dt><b>dpkg:Version</b></dt> 
<dd>The full version of dpkg (since dpkg 1.13.19).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>debian/substvars</b></dt> 
<dd>List of substitution variables and values.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-vendor/">dpkg-vendor</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-genchanges/">dpkg-genchanges</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-gencontrol/">dpkg-gencontrol</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1).</p>
