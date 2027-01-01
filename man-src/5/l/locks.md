---
title: "locks(5)"
name: "locks"
section: "5"
letter: "l"
url: "/docs/linux/man/5-locks/"
description: "locks – libzypp locking file"
---

<p>locks – libzypp locking file</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/zypp/locks</i> is read by libzypp at start-up if <i>zypp.conf</i> allows it. The entries are used for initial locking of packages. Locking a package means not allowing to install or uninstall it.</p>
<p>Valid entries are of the form:</p>
<p><i>attribute</i><b>:</b> <i>value</i></p>
<p>Where attributes and their values are described below.</p>
<p>Locks are separated by an empty lines.</p> <h2>ATTRIBUTES</h2>
<p>All attributes are lower-case.</p>
<p><b>repo</b></p>
<p>specifies repository restriction. Only alias is accepted.
<br/>
By default all repositories match.</p>
<p><b>type</b></p>
<p>resolvable type restriction. The values can be <b>package</b>, <b>patch</b>, <b>pattern</b>, <b>product</b> and <b>srcpackage</b>.
<br/>
By default all types match.</p>
<p><b>case_sensitive</b></p>
<p>if strings are matched case sensitive. The values are <b>true</b>, <b>false</b>, <b>on</b>, <b>off</b>.
<br/>
The default is case insensitive.</p>
<p><b>install_status</b></p>
<p>status of object. Possible states are <b>installed</b>, <b>not-installed</b> and <b>all</b>. If more install statuses are specified then the last one is used. The values are <b>installed</b> for all packages which are installed, <b>non-installed</b> for packages which can be installed or reinstalled and <b>all</b> for both.
<br/>
The default is <b>all</b>.</p>
<p><b>match_type</b></p>
<p>type of string matching in values. Does not affect <b>type</b> and <b>repo</b> which must be specified exactly. The values are <b>exact</b>, <b>substring</b>, <b>regex</b> for regular expressions, <b>glob</b> for matching as on the command line, and <b>word</b>.
<br/>
The default is <b>substring</b>.</p>
<p><b>query_string</b></p>
<p>String to be matched in multiple attributes. Should be restricted by another attribute with empty value (it is recommended, because without restriction expect some performance problems).</p>
<p><b>version</b></p>
<p>Restrict the lock only to some versions. It contains two parts: an optional operator and the version.
<br/>
The operator is <b>==</b>, <b>!=</b>, <b>&lt;</b>, <b>&gt;</b>, <b>⇐</b>, <b>&gt;=</b>. If operator is not specified then <b>==</b> is used.
<br/>
The version has the format [<i>epoch</i><b>:</b>]<i>version</i>[<b>-</b><i>release</i>].
<br/>
Example: <b>version: &lt; 0:0.11.4-2</b></p>
<p><b>solvable_name</b></p>
<p>name of object (e.g. zypper)</p>
<p><b>solvable_summary</b></p>
<p>summary of object</p>
<p><b>solvable_arch</b></p>
<p>architecture of object (e.g. x86_64, i586)</p>
<p><b>solvable_description</b></p>
<p>description of object</p>
<p><b>solvable_eula</b></p>
<p>license text of objects which request accepting license by user</p>
<p><b>solvable_license</b></p>
<p>license of package (only for package) (e.g. GPL2)</p>
<p><b>solvable_keywords</b></p>
<p>keywords which specify package (only for package)</p>
<p><b>solvable_authors</b></p>
<p>authors of package (only for package)</p>
<p><b>solvable_group</b></p>
<p>package group (only for package) (e.g. Development/Tools/Version Control )</p>
<p><b>update_reference_type</b></p>
<p>reference for update (e.g. bugzilla,cve) (only for patches)</p> <h2>EXAMPLES</h2>
<p><b>Exact Package</b></p>
<p>This is the way YaST UI does it. Lock k3b (e.g. you don’t want to update it).</p>
 <pre>-----locks-----
type: package
solvable_name: k3b
match_type: exact
case_sensitive: on</pre> <p><b>Package Wildcard</b></p>
<p>This is the way &quot;zypper addlock cross-*-gcc-icecream-backend&quot; does it.</p>
 <pre>-----locks-----
type: package
solvable_name: cross-*-gcc-icecream-backend
match_type: glob
case_sensitive: on</pre> <p><b>Versioned Lock</b></p>
<p>Do not install new GCC. This format is used when converting from the openSUSE-10.3 lock format.</p>
 <pre>-----locks-----
solvable_name: gcc
match_type: glob
version: &gt; 4.2</pre> <p><b>Anything named KDE</b></p>
<p>Locks everything which contains kde in the name.</p>
 <pre>-----locks-----
solvable_name: kde</pre> <p><b>Anything mentioning KDE</b></p>
<p>Locks everything which contains kde in the name, summary, or description.</p>
 <pre>-----locks-----
query_string: kde
solvable_name:
solvable_summary:
solvable_description:</pre> <h2>HOMEPAGE</h2>
<p>This manual page only covers the most important attributes. The complete list is available at <i></i> &lt;http://en.opensuse.org/Libzypp/Locksfile&gt;</p> <h2>AUTHORS</h2>
<p>Josef Reidinger <i></i> &lt;jreidinger@suse.cz&gt; Manual page contributions by Martin Vidner <i></i> &lt;mvidner@suse.cz&gt;.</p> <h2>SEE ALSO</h2>
<p>zypper(8)</p>
