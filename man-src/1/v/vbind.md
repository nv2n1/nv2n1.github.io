---
title: "vbind(1)"
name: "vbind"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vbind/"
description: "vbind – bind name to version"
---

<p>vbind – bind name to version</p> <h2>SYNOPSIS</h2>
<p>vbind [ options ] filenames ..</p><dl> 
<dt><i>General version binding options:</i></dt> 
<dd>[ <b>-bind</b> <i>version binding</i> ] [ <b>-before</b> <i>baseline</i> ] [ <b>-since</b> <i>baseline</i> ] [ <b>-last</b> ] [ <b>-lastsaved</b> ] [ <b>-uniq</b> ] [ <b>-nonuniq</b> ] [ <b>-rule</b> <i>rulebody</i> | <i>rulename</i> ] [ <b>-rulefile</b> <i>filename</i> ] [ <b>-trace</b> ]</dd> 
<dt><i>vbind command specific options:</i></dt> 
<dd>[ <b>-?</b> (or <b>-help</b>) ] [ <b>-alias</b> <i>version alias</i> ] [ <b>-date</b> <i>date</i> ] [ <b>-vnum</b> <i>version number</i> ] [ <b>-nomsg</b> ] [ <b>-ruledump</b> ] [ <b>-ruleerr</b> ] [ <b>-rulelist</b> ] [ <b>-ruletest</b> ] [ <b>-version</b> ]</dd>
</dl><h2>OVERVIEW</h2>
<p>This manual page describes the <i>ShapeTools Version Binding</i> mechanism, available in most commands of the toolkit. The general version binding options described on this page are available in many commands such like vl(1), vcat(1), vadm(1), save(1) and retrv(1) (just to name the most important ones). The vbind command specific options are private to the vbind command (see below).</p>
<p>Version binding is the process of selecting one or more versions from a filenames history in order to provides access to these version(s). This is conducted by version bind directives (or just <i>version bindings</i>), which may be one of the following:</p>
<dl> 
<dt>version numbers</dt> 
<dd>&quot;1.2<i>&quot; (version), &quot;1.</i>&quot; (generation), &quot;.2<i>&quot; (revision)</i></dd> 
<dt>version alias names</dt> 
<dd>&quot;ShapeTools-1.4<i>&quot;, or &quot;AtFS-2.0</i>&quot; <br/> Version alias names are symbolic names tagged to single versions. They must be unique throughout a history.</dd> 
<dt>date specifications</dt> 
<dd>&quot;10.2.93<i>&quot; or &quot;4.3.</i>&quot; (European), &quot;Feb 10, 1993<i>&quot; or &quot;Mar</i> <i>4</i>{ (American) <br/> A date may additionally contain a time in the form <i>hh:mm</i> or <i>hh:mm:ss</i>. See sttime(3) for a complete list of recognized date formats.</dd> 
<dt>bind rule names</dt> 
<dd>&quot;most_recent:<i>&quot; (plain), &quot;from_release(VC-4.0):</i>&quot; (with argument) <br/> The colon is not part of the rule name. See the bindrules(7) manual page for a description on how to define version bind rules.</dd>
</dl>
<p>By default, version binding selects all versions fulfilling the given version bind requirements. The <i>-uniq</i> option changes this behavior and treats only unique identification as success. With this option given, version bind ignores all histories with more than one selected version. The <i>-last</i> and <i>-lastsaved</i> options unify a non unique selection by choosing the last version (modification/saving time) or the last saved version (saving time) from the bind hit set of each name.</p>
<p>The file <i>$SHAPETOOLS/lib/shape/BindRules</i> contains predefined rules for various cases. You may also define your own rule file and invoke this by either the <i>-rulefile</i> option or by extending the search space defined by the SHAPETOOLS environment variable. For information on how to write version bind rules, see the bindrules(7) manual page.</p> <h2>VERSION BINDING IN ACTION</h2>
<p>Version bind directives can be given either in brackets, directly following the name to be bound, or as option arguments. Options may be user to set version bindings to be applied to all name arguments (<i>-bind</i> and <i>-rule</i> options) or to define version ranges (<i>-since</i> and <i>-before</i> options).</p>
<p><i>Version identification by version number</i> or <i>version alias</i> either results in a unique selection or fails, when no appropriate version was found.</p>
<dl> 
<dt>foo[1.2]<i></i></dt> 
<dd>Identifies a specific version by it's version number.</dd> 
<dt>foo[release-2]<i></i></dt> 
<dd>Is interpreted as identification by version alias name.</dd>
</dl>
<p><i>Version identification by date</i> selects the versions from a history that have been the most recently saved versions at the given date. Identification by date may lead to multiple versions when development work in multiple generations happened simultaneously at the given date. Vbind understands various date formats such as in the list below. The sttime(3) manual page lists all recognized date formats.</p>
<dl> 
<dt>foo[Jan 31, 1992]<i></i></dt> 
 
<dt>foo[92/01/31]<i></i></dt> 
 
<dt>foo[10.5.92 7:00:00]<i></i></dt> 

</dl>
<p><i>Version bind rules</i> describe general version binding policies. They are usually not dependent on particular file histories and may be applied to all histories. Version bind rules may have arguments enclosed in parentheses following the name.</p>
<dl> 
<dt>foo[bind_rule:]<i></i></dt> 
 
<dt>foo[bind_rule(arg1,arg2,...argN):]<i></i></dt> 

</dl>
<p>When the colon at the end of the rule name in brackets is omitted, vbind first interprets the given string as version alias. When no version with this alias name was found, vbind treats the string as rule name and gives it a second try.</p>
<p><i>Plain filenames</i> are those not followed by any version bind directive in square brackets. Without a rule given with the -rule option on the command line, plain filenames are bound using the <i>default</i> <i>version bind rule</i>. It selects the busy version if there is one, or the most recent non busy version otherwise.</p>
<dl> 
<dt>eq (state, busy); max (version).<i></i></dt> 

</dl>
<p>The <i>default version binding</i> may also be indicated by an empty pair of brackets: foo[]<i></i></p> <h2>NAME PATTERNS</h2>
<p>The ShapeTools version binding mechanism performs filename substitution for given name patterns similar to <a href="/docs/linux/man/1-sh/">sh</a>(1). This is necessary, as shell filename substitution does not recognize the names of saved versions. Magic cookies are are:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>matching any string, including the empty string,</dd> 
<dt><b>?</b></dt> 
<dd>matching any single character,</dd> 
<dt><b>[c...]</b></dt> 
<dd>matching any one of the characters enclosed in the square brackets,</dd> 
<dt><b>[l-r]</b></dt> 
<dd>matching any character lexically between the left (<b>l</b>) and the right (<b>r</b>) character, inclusive, and</dd> 
<dt><b>[!c...]</b></dt> 
 
<dt><b>[!l-r]</b></dt> 
<dd>matching any character not recognized by their counterparts above.</dd>
</dl>
<p>As square brackets on the command line may either be part of a pattern (e.g. *.[ch]<b>) or a version binding (e.g. *[release-2]</b>), this may lead to some confusion. The leftmost pair of brackets is <i>always</i> interpreted as version binding. Hence, in the first case, the string will be misinterpreted and you must add an explicit version binding to avoid this (e.g. *.[ch][]<i>, default version binding</i> <i>added).</i></p> <h2>GENERAL VERSION BINDING OPTIONS</h2>
<dl> 
<dt><b>-before</b> <i>baseline</i></dt> 
<dd>Define the lower boundary of a time interval for selecting all versions evolved in this interval. <i>Baseline</i> can be any version bind directive uniquely selecting a version (e.g. version number, version alias, or date). The saving date of the baseline version is the interval start time. The boundary version (exactly matching the time given) is <i>not</i> included in the result set.</dd> 
<dt><b>-bind</b> <i>version binding</i></dt> 
<dd>Use <i>version binding</i> for binding each name on the command line, that has no explicit version binding in brackets.</dd> 
<dt><b>-last</b></dt> 
<dd>Select the last (modification/saving time) version of each nonunique selection. This causes the resulting version list to contain at most one version of each history. <i>-last</i> may be combined with other version bindings.</dd> 
<dt><b>-lastsaved</b></dt> 
<dd>Like <i>-last</i>, but busy versions are ignored.</dd> 
<dt><b>-nonuniq</b></dt> 
<dd>Force non-unique version identification. This option can be used to swich off the default behavior of some commands (e.g. vadm) that suggests unique version identification.</dd> 
<dt><b>-rule</b> <i>rulename</i> | <i>rulebody</i></dt> 
<dd>With a name argument, this option sets the named rule as default rule for binding all names on the command line. Alternatively, a rule body (a version selection rule without a name) may be given as argument, which will be evaluated for each name on the command line. This option disables any previous -bind or -rule definition. It does not affect names with a version binding in brackets.</dd> 
<dt><b>-rulefile</b> <i>filename</i></dt> 
<dd>Read in the named rule file and add all contained rules to the list of known rules. A syntactical error, detected while parsing a rule causes the according rule to be skipped. Use vbind(1) with the <i>-ruleerr</i> option for inspecting bind rule files. Multiple rule files may be specified on the command line.</dd> 
<dt><b>-since</b> <i>baseline</i></dt> 
<dd>Define the upper boundary of a time interval for selecting all versions evolved in this interval. <i>Baseline</i> can be any version bind directive uniquely selecting a version (e.g. version number, version alias, or date. The saving date of the baseline version is the interval end time. The boundary version (exactly matching the time given) is <i>not</i> included in the result set.</dd> 
<dt><b>-trace</b></dt> 
<dd>Trace the evaluation. Each evaluated predicate is reported to standard output. Additionally, the set of versions fulfilling the expressed (the <i>hits set</i>) is displayed after evaluation of each predicate.</dd> 
<dt><b>-uniq</b></dt> 
<dd>Require unique version identification. All history names on the command line, where multiple versions meet the version bind requirements are ignored.</dd>
</dl> <h2>THE VBIND COMMAND</h2>
<p><i>Vbind</i> performs a version binding and returns a <i>bound</i> <i>filename</i> for each selected version. A bound filename is a filename followed by a version number enclosed in brackets (e.g. foo[1.2]).</p>
<dl> 
<dt><b>-?, -help</b></dt> 
<dd>Display a short usage description.</dd> 
<dt><b>-alias</b> <i>version alias</i></dt> 
<dd>Use version alias for binding all names on the command line. This disables any previous -alias, -bind, -date, -rule or -vnum definition. It does not affect names in pseudo bound version notation.</dd> 
<dt><b>-date</b> <i>date</i></dt> 
<dd>Use date for binding all names occurring on the command line. This disables any previous -alias, -bind, date, -rule or -vnum definition. It does not affect names in pseudo bound version notation.</dd> 
<dt><b>-nomsg</b>Suppress output produced by version bind rules.</dt> 
 
<dt><b>-ruledump</b></dt> 
<dd>The -ruledump option causes all known version bind rules to be written to standard output. The generated output contains all rule definitions in regular format and may be used as input rulefile for subsequent calls of vbind.</dd> 
<dt><b>-ruleerr</b></dt> 
<dd>This option makes sense, when testing a new, hand written file containing bind rules. The -ruleerr option causes syntax errors detected in the rule file to be reported to standard error. Make sure, that this option occurs on the command line prior to the rulefile to be inspected.</dd> 
<dt><b>-rulelist</b></dt> 
<dd>Write a list of all known rule names to standard output.</dd> 
<dt><b>-ruletest</b></dt> 
<dd>Interpret all names on the command line as rule names and test the existence of equally named rules in the list of known rules.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version identification of vbind command and used libraries.</dd> 
<dt><b>-vnum</b> <i>version number</i></dt> 
<dd>Use version number for binding all names on the command line. This disables any previous -alias, -bind, -date, -rule or -vnum definition. It does not affect names in pseudo bound version notation.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><i>SHAPETOOLS</i> - list of path names as search space for files containing version bind rules. The bind rule files must be named <i>BindRules</i>. Default path is <i>/usr/local/lib/shape</i>.</p> <h2>FILES</h2>
<p>$SHAPETOOLS/lib/shape/BindRules</p> <h2>SEE ALSO</h2>
<p>vl(1), sttime(3), bindrules(7)</p> <h2>AUTHOR</h2>
<p>Andreas.Lampen@cs.tu-berlin.de</p>
