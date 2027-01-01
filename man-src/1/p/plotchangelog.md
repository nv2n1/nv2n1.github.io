---
title: "plotchangelog(1)"
name: "plotchangelog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plotchangelog/"
description: "plotchangelog – graph Debian changelogs"
---

<p>plotchangelog – graph Debian changelogs</p> <h2>SYNOPSIS</h2>
<pre><code>plotchangelog [options] changelog ...</code></pre><h2>DESCRIPTION</h2>
<p><b>plotchangelog</b> is a tool to aid in visualizing a Debian <i>changelog</i>. The changelogs are graphed with <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1) , with the X axis of the graph denoting time of release and the Y axis denoting the Debian version number of the package. Each individual release of the package is represented by a point, and the points are color coded to indicate who released that version of the package. The upstream version number of the package can also be labeled on the graph.</p>
<p>Alternatively, the Y axis can be configured to display the size of the changelog entry for each new version. Or it can be configured to display approximately how many bugs were fixed for each new version.</p>
<p>Note that if the package is a Debian-specific package, the entire package version will be used for the Y axis. This does not always work perfectly.</p> <h2>READING THE GRAPH</h2>
<p>The general outline of a package's graph is typically a series of peaks, starting at 1, going up to n, and then returning abruptly to 1. The higher the peaks, the more releases the maintainer made between new upstream versions of the package. If a package is Debian-only, it's graph will just grow upwards without ever falling (although a bug in this program may cause it to fall sometimes, if the version number goes from say, 0.9 to say, 0.10 - this is interpreted wrong...)</p>
<p>If the graph dips below 1, someone made a NMU of the package and upgraded it to a new upstream version, thus setting the Debian version to 0. NMU's in general appear as fractional points like 1.1, 2.1, etc. A NMU can also be easily detected by looking at the points that represent which maintainer uploaded the package -- a solitary point of a different type than the points before and after it is typically a NMU.</p>
<p>It's also easy to tell by looking at the points when a package changes maintainers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l, --linecount</b></dt> 
<dd>Instead of using the Debian version number as the Y axis, use the number of lines in the changelog entry for each version. Cannot be used together with <b>--bugcount</b>.</dd> 
<dt><b>-b, --bugcount</b></dt> 
<dd>Instead of using the Debian version number as the Y axis, use the number of bugs that were closed by each changelog entry. Note that this number is obtained by searching for &quot;#dddd&quot; in the changelog, and so it may be inaccurate. Cannot be used together with <b>--linecount</b>.</dd> 
<dt><b>-c, --cumulative</b></dt> 
<dd>When used together with either <b>--bugcount</b> or <b>--linecount</b>, graphs the cumulative count rather than the count in each individual changelog entry.</dd> 
<dt><b>-v, --no-version</b></dt> 
<dd>Do not show upstream version labels. Useful if the graph gets too crowded.</dd> 
<dt><b>-m, --no-maint</b></dt> 
<dd>Do not differentiate between different maintainers of the package.</dd> 
<dt><b>-s file, --save=<i>file</i></b></dt> 
<dd>Save the graph to <i>file</i> in PostScript format instead of immediately displaying it.</dd> 
<dt><b>-u, --urgency</b></dt> 
<dd>Use larger points when displaying higher-urgency package uploads.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Output the gnuplot script that is fed into gnuplot (for debugging purposes).</dd> 
<dt><b>-g<i>commands</i>, <b>--gnuplot=</b><i>commands</i></b></dt> 
<dd>This allows you to insert <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1) commands into the gnuplot script that is used to generate the graph. The commands are placed after all initialization but before the final <b>plot</b> command. This can be used to override the default look provided by this program in arbitrary ways. You can also use things like &quot;set terminal png color&quot; to change the output file type, which is useful in conjunction with the -s option.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a usage summary.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version, author and copyright information.</dd> 
<dt><b>--noconf, --no-conf</b></dt> 
<dd>Do not read any configuration files (see below).</dd> 
<dt><i>changelog ...</i></dt> 
<dd>The <i>changelog</i> files to graph. If multiple files are specified they will all be displayed on the same graph. The files may be compressed with gzip. Any text in them that is not in Debian changelog format will be ignored.</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced by a shell in that order to set configuration variables. The <b>--no-conf</b> option can be used to prevent reading these files. Environment variable settings are ignored when these configuration files are read. The currently recognised variables are:</p>
<dl> 
<dt><b>PLOTCHANGELOG_OPTIONS</b></dt> 
<dd>This is a space-separated list of options to always use, for example <b>-l -b</b>. Do not include <b>-g</b> or <b>--gnuplot</b> among this list as it may be ignored; see the next variable instead.</dd> 
<dt><b>PLOTCHANGELOG_GNUPLOT</b></dt> 
<dd>These are <b>gnuplot</b> commands which will be prepended to any such commands given on the command line.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>devscripts.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@kitenet.net&gt;</p>
