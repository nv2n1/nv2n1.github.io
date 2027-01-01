---
title: "rc-alert(1)"
name: "rc-alert"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rc-alert/"
description: "rc-alert – check for installed packages with release-critical bugs"
---

<p>rc-alert – check for installed packages with release-critical bugs</p> <h2>SYNOPSIS</h2>
<pre><code>rc-alert [inclusion options] [--debtags [tag[,tag ...]]] [--popcon] [package ...]
rc-alert --help|--version</code></pre><h2>DESCRIPTION</h2>
<p><b>rc-alert</b> downloads the list of release-critical bugs from the Debian BTS webpages, and then outputs a list of packages installed on the system, or given on the command-line, which are in that list.</p>
<p>If the directory <i>$XDG_CACHE_HOME/devscripts/rc-alert</i> exists or the <b>--cache</b> option is given, then the (sizable) downloaded list will be cached, and will only be downloaded again on a second invocation if it has changed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cache</b></dt> 
<dd>Force the creation of the <i>$XDG_CACHE_HOME/devscripts/rc-alert</i> cache directory.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Show version and copyright information.</dd>
</dl>
<p>It is also possible to filter the list of bugs reported based on the tags and distributions associated with the package. The filtering options are:</p>
<dl> 
<dt><b>--include-tags</b>, <b>-f</b></dt> 
<dd>A list of tags which the bug must have, in the format used for output. For example, to include bugs tagged security or help wanted, use &quot;SH&quot;.</dd> 
<dt><b>--include-tag-op</b>, <b>-t</b></dt> 
<dd>If set to <i>and</i>, a bug must have all of the tags specified by <b>--include-tags</b>.</dd> 
<dt><b>--exclude-tags</b></dt> 
<dd>A list of tags which the bug must not have, in the same format as <b>--include-tags</b>.</dd> 
<dt><b>--exclude-tag-op</b></dt> 
<dd>If set to <i>and</i>, a bug must have none of the tags specified by <b>--exclude-tags</b>. By default, the bug will be excluded if any tag matches.</dd> 
<dt><b>--include-dists</b>, <b>-d</b></dt> 
<dd>A list of distributions which the bug must apply to, in the format used for output. For example, to include bugs affecting testing or unstable, use &quot;TU&quot;.</dd> 
<dt><b>--include-dist-op</b>, <b>-o</b></dt> 
<dd>If set to <i>and</i>, a bug must apply to all of the specified distributions in order to be included.</dd> 
<dt><b>--exclude-dists</b></dt> 
<dd>A list of distributions to which the bug must not apply, in the same format as <b>--include-dists</b>.</dd> 
<dt><b>--exclude-dist-op</b></dt> 
<dd>If set to <i>and</i>, a bug must apply to all of the specified distributions in order to be excluded. By default the bug will be excluded if it applies to any of the listed distributions.</dd>
</dl>
<p>It is also possible to only list bugs which have specific debtags set. Note that you need to have debtags installed and also that it's not mandatory for maintainers to set proper debtags. The produced list will thus probably be incomplete.</p>
<dl> 
<dt><b>--debtags</b></dt> 
<dd>Match packages based on the listed tags. Each package is matched only if it has all the listed tags; in the case of multiple tags within the same facet, a package is matched if it has any of the listed tags within the facet.</dd> 
<dt><b>--debtags-database</b></dt> 
<dd>Use a non-standard debtags database. The default is <i>/var/lib/debtags/packages-tags</i>.</dd>
</dl>
<p>Popularity-contest collects data about installation and usage of Debian packages. You can additionally sort the bugs by the popcon rank of the related packages.</p>
<dl> 
<dt><b>--popcon</b></dt> 
<dd>Sort bugs by the popcon rank of the package the bug belongs to.</dd> 
<dt><b>--pc-vote</b></dt> 
<dd>By default, packages are sorted according to the number of people who have the package installed. This option enables sorting by the number of people regularly using the package instead. This option has no effect in combination with --pc-local.</dd> 
<dt><b>--pc-local</b></dt> 
<dd>Instead of requesting remote data the information from the last popcon run is used (<i>/var/log/popularity-contest</i>).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>--include-dists</b> OS</dt> 
<dd>The bug must apply to at least one of oldstable or stable</dd> 
<dt><b>--include-dists</b> TU<b> --include-dist-op</b> and</dt> 
<dd>The bug must apply to both testing and unstable</dd> 
<dt><b>--include-dists</b> O<b> --include-tags</b> S<b> --exclude-tags</b> +</dt> 
<dd>The bug must apply to oldstable and be tagged security but not patch</dd> 
<dt><b>--exclude-dists</b> SOT<b> --include-tags</b> R</dt> 
<dd>The bug must apply to only unstable or experimental (or both) and be tagged unreproducible</dd> 
<dt><b>--debtags</b> implemented-in::perl,role::plugin,implemented-in::python</dt> 
<dd>The bug must apply to packages matching the specified debtags, i.e. the match will only include packages that have the 'role::plugin' tag and that have either of the tags 'implemented-in::perl' or 'implemented-in::python'.</dd> 
<dt><b>--popcon</b> <b>--pc-local</b></dt> 
<dd>Read <i>/var/log/popularity-contest</i> and sort bugs by your personal popcon ranking (which is basically the atime of your packages' binaries).</dd>
</dl> <h2>BUGS</h2>
<p>It is not possible to say &quot;does not apply only to unstable&quot;</p> <h2>SEE ALSO</h2>
<p><b>debtags(1)</b> <b>popbugs(1)</b> <b><a href="/docs/linux/man/8-popularity-contest/">popularity-contest</a>(8)</b></p> <h2>AUTHOR</h2>
<p><b>rc-alert</b> was written by Anthony DeRobertis and modified by Julian Gilbey &lt;jdg@debian.org&gt; and Adam D. Barratt &lt;adam@adam-barratt.org.uk&gt; for the devscripts package. Debtags and popcon functionality was added by Jan Hauke Rahm &lt;info@jhr-online.de&gt;.</p>
