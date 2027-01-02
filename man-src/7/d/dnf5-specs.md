---
title: "dnf5-specs(7)"
name: "dnf5-specs"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-specs/"
description: "dnf5-specs – Patterns Specification"
---

<p>dnf5-specs – Patterns Specification</p> <h2>DESCRIPTION</h2>
<p>Different pattern matching rules for arguments in <b>*-spec</b> form are defined for operation with each entity type in <b>DNF5</b>. In this section all rules are described and explained in detail, with examples.</p> <h2>GLOBS</h2>
<p>Pattern specification supports the same glob pattern matching that shell does. The following patterns are supported:</p> <dl> 
<dt><b><b>*</b></b></dt> 
<dd>Matches any number of characters.</dd> 
<dt><b><b>?</b></b></dt> 
<dd>Matches any single character.</dd> 
<dt><b><b>[]</b></b></dt> 
<dd>Matches any one of the enclosed characters. A pair of characters separated by a hyphen denotes a range expression; any character that falls between those two characters, inclusive, is matched. If the first character following the <b>[</b> is a <b>!</b> or a <b>^</b> then any character not enclosed is matched.</dd>
</dl><p>Note: Curly brackets (<b>{}</b>) are not supported. You can still use them in shells that support them and let the shell do the expansion, but if quoted or escaped, <b>DNF5</b> will not expand them.</p> <h2>PACKAGES</h2>
<p>Many commands take a <b>&lt;package-spec*&gt;</b> parameter that selects a package for the operation. Depending on the command the <b>&lt;package-spec*&gt;</b> argument is matched against:</p> <ul> <li>NEVRA [N] or case Insensitive NEVRA [NI]</li> <li>Provides [P]</li> <li>File provides [F]</li> <li>Binaries [B]</li>
</ul><p>sequentially until a match is found.</p>
<p>For example <b>&lt;package-spec-NP&gt;</b> is first matched against NEVRAs and if no matching NEVRA is found it is matched against Provides.</p>
<p>When filtering by Provides [P], the user can specify additional restriction rules for matching the arguments. Basic version comparisons can be used for this purpose (=, &gt;, &lt;, &gt;=, &lt;=), like this <b>&lt;provide&gt; &gt;= &lt;version&gt;</b>, where the <b>&lt;version&gt;</b> argument is in a <b>[EPOCH:]VERSION[-RELEASE]</b> format as specified in the NEVRA matching section.</p>
<p>To build more complex provides expressions, a rich dependency feature is supported. It is always enclosed in parentheses and boolean operators and nesting can be used, f.e. <b>(&lt;provide1&gt; or (&lt;provide2&gt; and &lt;provide3&gt;))</b>. For more information, please see RPM boolean dependencies.</p> <h3>NEVRA matching</h3>
<p>Each package can be uniquely identified by the <i>NEVRA</i> string. It consists of 5 parts of information:</p> <dl> 
<dt><b><i>Name</i></b></dt> 
<dd> <pre>Package name.</pre>  </dd> 
<dt><b><i>Epoch</i></b></dt> 
<dd> <pre>Epoch number.
It is not always included.</pre>  <p>The epoch number overrides other version checking, so it can be used to force the package upgrade over some other one.</p> </dd> 
<dt><b><i>Version</i></b></dt> 
<dd> <pre>Version string.
It is not strictly numeric.
It is intended to match the upstream software version.</pre>  </dd> 
<dt><b><i>Release</i></b></dt> 
<dd> <pre>Edition string.</pre>  <p>It is an information about the particular package build, usually a number increased with the newer build. It is not connected with the upstream software.</p> </dd> 
<dt><b><i>Architecture</i></b></dt> 
<dd> <pre>Target architecture string.
Defines the processor type the package is intended to be installed on.</pre>  <p>It can be also a package containing source files (<b>src</b>) or architecture-independent package (<b>noarch</b>).</p> </dd>
</dl><p>When matching against NEVRAs, partial matching is supported. <b>DNF5</b> tries to match the spec against the following list of NEVRA forms (in decreasing order of priority):</p> <pre><b>NAME-[EPOCH:]VERSION-RELEASE.ARCH</b>
<b>NAME.ARCH</b>
<b>NAME</b>
<b>NAME-[EPOCH:]VERSION-RELEASE</b>
<b>NAME-[EPOCH:]VERSION</b>
</pre>

<p>Note that <i>name</i> can in general contain dashes (e.g. <b>package-with-dashes</b>).</p>
<p>The first form that matches any packages is used and the remaining forms are not tried. If none of the forms match any packages, an attempt is made to match the <b>&lt;package-spec&gt;</b> against full package NEVRAs. This is only relevant if globs are present in the <b>&lt;package-spec&gt;</b>.</p>
<p>You can specify globs as part of any of the five NEVRA components. You can also specify a glob pattern to match over multiple NEVRA components (in other words, to match across the NEVRA separators). In that case, however, you need to write the spec to match against full package NEVRAs, as it is not possible to split such spec into NEVRA forms.</p> <h3>File Provides matching</h3>
<p>If a <b>spec</b> starts with either <b>/</b> or <b>*/</b>, it is considered as a potential file provide.</p> <h3>Binaries matching</h3>
<p>Whether to consider package binaries during matching. Checks if given <b>spec</b> is a binary in <b>/usr/bin/</b> or <b>/usr/sbin/</b>.</p> <h2>COMPS</h2>
<p><b>&lt;group-spec&gt;``|``&lt;environment-spec&gt;</b> allows one to select groups|environments a particular operation should work on. It is a case insensitive string (supporting globbing characters) that is matched against a group's|environment's ID, canonical name and name translated into the current <b>LC_MESSAGES</b> locale (if possible).</p>
<p>Comps <b>specs</b> are prefixed by <b>@</b> for commands that also accept package <b>specs</b>. For example see <b>dnf5-install(8)</b>, Install Command.</p>
<p>The group and environment commands accept both <b>&lt;group-spec&gt;</b> and <b>&lt;environment-spec&gt;</b>, but prefer only their corresponding type in case both groups and environments match the given argument. Other commands that accept both types affect both groups and environments.</p> <h2>MODULES</h2>
<p><b>&lt;module-spec&gt;</b> allows one to select modules or profiles a particular operation should work on.</p>
<p>Since <i>NEVRA</i> matching form is insufficient for modules, they are uniquely identified by the <i>NSVCA</i> format (<b>NAME:STREAM:VERSION:CONTEXT:ARCH/PROFILE</b>). Supported partial forms are the following:</p> <pre><b>NAME</b>
<b>NAME:STREAM</b>
<b>NAME:STREAM:VERSION</b>
<b>NAME:STREAM:VERSION:CONTEXT</b>
All above combinations with <b>::ARCH</b> (e.g. <b>NAME::ARCH</b>)
<b>NAME:STREAM:VERSION:CONTEXT:ARCH</b>
All above combinations with <b>/PROFILE</b> (e.g. <b>NAME/PROFILE</b>)
</pre>

<p>In case stream is not specified, the enabled or the default stream is used, in this order. In case profile is not specified, the system default profile or the 'default' profile is used.</p> <h2>TRANSACTIONS</h2>
<p><b>&lt;transaction-spec&gt;</b> can be in one of several forms. If it is an integer, it specifies a transaction ID. Specifying <b>last</b> is the same as specifying the ID of the most recent transaction. The last form is <b>last-&lt;offset&gt;</b>, where <b>&lt;offset&gt;</b> is a positive integer. It specifies offset-th transaction preceding the most recent transaction.</p> <h2>SEE ALSO</h2> <dl> 
<dt><b>RPM boolean dependencies:</b></dt> 
<dd> <pre>&lt;https://rpm-software-management.github.io/rpm/manual/boolean_dependencies.html&gt;</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
