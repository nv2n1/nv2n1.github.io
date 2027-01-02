---
title: "fapolicyd-filter.conf(5)"
name: "fapolicyd-filter-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fapolicyd-filter-conf/"
description: "fapolicyd-filter.conf – fapolicyd filter configuration file"
---

<p>fapolicyd-filter.conf – fapolicyd filter configuration file</p> <h2>DESCRIPTION</h2>
<p>The filter controls which files from a trust source are added to the TrustDB. Rules are processed from top to bottom, with indentation narrowing the scope of the parent rule. A matching plus (+) rule causes a file to be included; a minus (-) rule excludes it. If no rule matches, the file is excluded by default. The filter is consulted only when trust data is imported: during system updates and when the daemon starts and rebuilds its database. Runtime policy decisions use the TrustDB itself, not the filter, so changes to the filter affect new or rebuilt trust entries rather than live access checks.</p>
<p>Valid line starts with character '+', '-' or '#' for comments. The rest of the line contains a path specification. Space can be used as indentation to add more specific filters to the previous one. Note, that only one space is required for one level of an indent. If there are multiple specifications on the same indentation level they extend the previous line with lower indentation, usually a directory. The path may be specified using the glob pattern. A directory specification has to end with a slash ‘/’; without it the rule is treated as a file glob and the directory decision from the parent rule remains in effect.</p>
<p>If the result was a plus (+), the respective file from a trust source is imported to the TrustDB. Vice versa, if the result was a minus (-), the respective file is not imported.</p>
<p>From a performance point of view it is better to design an indented filter because in the ideal situation each component of the path is compared only once. In contrast to it, a filter without any indentation has to contain a full path which makes the pattern more complicated and thus slower to process. The motivation behind this is to have a flexible configuration and keep the TrustDB as small as possible to make the look-ups faster.</p>

<pre><b># this is simple allow list</b>
<b>- /usr/bin/some_binary1</b>
<b>- /usr/bin/some_binary2</b>
<b>+ /</b></pre>

<pre><b># this is the same</b>
<b>+ /</b>
<b> + usr/bin/</b>
<b>  - some_binary1</b>
<b>  - some_binary2</b></pre>

<pre><b># this is similar allow list with a wildcard</b>
<b>- /usr/bin/some_binary?</b>
<b>+ /</b></pre>

<pre><b># this is similar with another wildcard</b>
<b>+ /</b>
<b> - usr/bin/some_binary*</b></pre>

<pre><b># keeps everything except usr/share except python and perl files</b>
<b># /usr/bin/ls - result is '+'</b>
<b># /usr/share/something - result is '-'</b>
<b># /usr/share/abcd.py - result is '+'</b>
<b>+ /</b>
<b> - usr/share/</b>
<b>  + *.py</b>
<b>  + *.pl</b></pre>
 <h2>THEORY OF OPERATION</h2>
<p>The filter configuration is parsed into a tree where each node represents a path fragment and whether it is included or excluded. Each level of indentation in the configuration file becomes another depth level in that tree. During evaluation the daemon iteratively walks the tree with an explicit stack rather than recursion, advancing through the path as fragments match. This approach keeps evaluation deterministic and prevents deep call stacks, but it also means filter nesting cannot exceed 64 levels; longer hierarchies are rejected and reported as depth errors.</p>
 <h2>TESTING FILTERS</h2>
<p>Administrators can validate how a change to <i>fapolicyd-filter.conf</i> behaves before rebuilding the trust database. Use <b>fapolicyd-cli --test-filter /path/to/file</b> to trace how the configuration is applied to a specific path and see the final include/exclude decision. When adding or updating trust entries, combine <b>--file add</b> or <b>--file update</b> with <b>--filter</b> so only paths that survive the filter are processed; this is useful when pointing the tool at directories to ensure the filter omits unwanted content while you test.</p>
 <h2>FILES</h2>
<p><b>/etc/fapolicyd/fapolicyd-filter.conf</b></p>
 <h2>SEE ALSO</h2>
<p><b>fapolicyd</b>(8), <b>fapolicyd-cli</b>(1) <b>fapolicy.rules</b>(5) and <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Radovan Sroka</p>
