---
title: "Devel::Cover::Report::Html_minimal(3)"
name: "devel-cover-report-html_minimal"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-report-html_minimal/"
description: "Devel::Cover::Report::Html_minimal – HTML backend for Devel::Cover"
---

<p>Devel::Cover::Report::Html_minimal – HTML backend for Devel::Cover</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> cover -report html_minimal</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a HTML reporting mechanism for coverage data. It is designed to be called from the &quot;cover&quot; program.</p>
<p>Based on an original by Paul Johnson, the output was greatly improved by Michael Carman (mjcarman@mchsi.com).</p> <h2>OPTIONS</h2>
<p>Options are specified by adding the appropriate flags to the &quot;cover&quot; program. This report format supports the following:</p>
<dl> 
<dt>outputfile</dt> 
<dd>Specifies the filename of the main output file. The default is <i>coverage.html</i>. Specify <i>index.html</i> if you just want to publish the whole directory.</dd> 
<dt>pod</dt> 
<dd>Includes POD (and blank lines) in the file report. This is on by default. It may be turned off with -nopod.</dd> 
<dt>data</dt> 
<dd>Includes text after the &quot;__DATA__&quot; or &quot;__END__&quot; tokens in the file report. By default, this text is trimmed. <p>Note: If your POD is after an &quot;__END__&quot;, you have to specify 'data' to include it, not 'pod'. The 'pod' option only applies to POD before the &quot;__END__&quot;.</p> </dd> 
<dt>unified</dt> 
<dd>Generates a &quot;unified&quot; report for each file. The detailed data that normally appears in the auxiliary reports (branch, condition, etc.) are placed in the file report, and the auxiliary reports are not generated.</dd> 
<dt>summarytitle</dt> 
<dd>Specify the title of the summary. The default is &quot;Coverage Summary&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Devel::Cover</p> <h2>LICENCE</h2>
<p>Copyright 2001-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
