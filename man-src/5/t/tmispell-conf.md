---
title: "tmispell.conf(5)"
name: "tmispell-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tmispell-conf/"
description: "tmispell.conf – configuration file for tmispell"
---

<p>tmispell.conf – configuration file for tmispell</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the configuration file for <b>tmispell</b>(1).</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tmispell.conf</i></dt> 
<dd>The configuration file that contains spell-checker entries and options.</dd>
</dl>
<p><b>Syntax of configuration file</b></p> <p><i>option</i>=<i>value</i></p>
<p>The <i>value</i> string, if enclosed between quotes, may span multiple lines; “#” is a comment character and everything on a line after it is ignored.</p> <p><b>Options</b></p> <dl> 
<dt><i>ispell</i></dt> 
<dd>The location of the Ispell executable to be called as a fall-back. The full path to the Ispell executable must be given. This option is mandatory.</dd> 
<dt><i>tex-command-filter</i></dt> 
<dd>A list of TeX commands and their parameter lists to use when filtering TeX input. The syntax is &quot;<b>cmdname oOpP</b>, ...&quot;, where <b>oOpP</b> is a string of characters denoting the type of command's parameters. Uppercase letter means that a parameter should be spell-checked, lowercase that it should not. <b>O</b> and <b>o</b> denote optional parameters, <b>P</b> and <b>p</b> normal parameters.</dd> 
<dt><i>tex-environment-filter</i></dt> 
<dd>A list of environments to skip when filtering TeX input.</dd> 
<dt><i>sgml-attributes-to-check</i></dt> 
<dd>A list of SGML or HTML tag attributes to spell-check.</dd>
</dl>
<p>The spell-checker module specification consists of seven strings on the same line, separated by whitespace(s) (i.e. space or tab) and possibly enclosed in double (&quot;) or single (') quotes. Backslash (\) can be used to escape quote characters inside quotes. The meanings of the strings are:</p> <dl> 
<dt>1.</dt> 
<dd>The name by which the dictionary is known, similar to the name of an Ispell hash file name without the extension <i>.hash</i>. This is mandatory.</dd> 
<dt>2.</dt> 
<dd>This option is not used in current version of <b>Tmispell</b>.</dd> 
<dt>3.</dt> 
<dd>This option is not used in current version of <b>Tmispell</b>.</dd> 
<dt>4.</dt> 
<dd>The input encoding this module uses (e.g. UTF-8). This is mandatory.</dd> 
<dt>5.</dt> 
<dd>The value of the locale variable <b>LC_CTYPE</b> that should be used with this module. This determines the default set of characters that are considered to belong to a word. If empty or not given, the value of a suitable environment variable is used.</dd> 
<dt>6.</dt> 
<dd>The set of additional word characters not specified by the locale. If not given, no additional word characters are assumed.</dd> 
<dt>7.</dt> 
<dd>The set of word boundary characters. They are considered to be a part of a word only when occurring inside one. If not given, no boundary characters are assumed.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>Example configuration file</b></p>

<p>ispell=/usr/bin/ispell.real
<br/>
suomi &quot;/dev/null&quot; &quot;/dev/null&quot; &quot;UTF-8&quot; &quot;fi_FI.UTF-8&quot; &quot;.-&quot; &quot;':&quot;
<br/>
tex-command-filter=&quot;begin po, end p, usepackage op, newcommand poOP&quot;
<br/>
tex-environment-filter=&quot;equation $ eqnarray displaymath math&quot;</p>
<p>The first line specifies the location of the fall-back ispell program to use.</p>
<p>The second line defines spell-checking settings for Finnish language. Language is identified by the name “suomi”. Following two options are not used in the current version of <b>Tmispell</b>. The input encoding to use is UTF-8. Only the letters specified by the locale fi_FI.UTF-8 as well as period (.) and dash (-) are considered word characters. Boundary characters are ASCII apostrophe (') and colon (:).</p>
<p>Every time <b>Tmispell</b> is invoked with “-d suomi” or “-d <i>/usr/lib/ispell/suomi.hash</i>” as arguments, the Voikko spell-checking system is used for spell-checking. Otherwise the real Ispell is started.</p>
<p>The third line specifies that in TeX filter mode the parameters to commands begin{}, end{} and usepackage{} should not be spell-checked, whereas the second optional and second obligatory parameters to “newcommand” should.</p>
<p>The fourth line specifies that in TeX filter mode no math environment should be spell-checked.</p> <h2>AUTHORS</h2>
<p>The original <b>Tmispell</b> was programmed by Pauli Virtanen &lt;pauli.virtanen@hut.fi&gt;. <br/> Modifications and integration with Voikko spell-checking system by Harri Pitkänen &lt;hatapitk@iki.fi&gt;.</p> <h2>SEE ALSO</h2>
<p><b>tmispell</b>(1), <b><a href="/docs/linux/man/1-ispell/">ispell</a></b>(1)</p>
<p>Voikko homepage: http://voikko.sourceforge.net/</p>
