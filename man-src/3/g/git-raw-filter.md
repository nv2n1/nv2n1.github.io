---
title: "Git::Raw::Filter(3)"
name: "git-raw-filter"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-filter/"
description: "Git::Raw::Filter – Git filter class"
---

<p>Git::Raw::Filter – Git filter class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Filter represents a Git filter.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>create( $name, $attributes )</h3>
<p>Create a filter. $name is a name by which the filter can be referenced. $attributes is a whitespace-separated list of attribute names to check for this filter (e.g. &quot;eol crlf text&quot;). If the attribute name is bare, it will simply be loaded and passed to the &quot;check&quot; callback. If it has a value (i.e. &quot;name=value&quot;), the attribute must match that value for the filter to be applied.</p> <h3>callbacks( \%callbacks )</h3>
<p>Set the callbacks for the filter. %callbacks may specify the following callbacks.</p>
<ul> <li>&quot;initialize&quot; <p>Optional callback to be invoked before a filter is first used. It will be called once at most.</p> </li> <li>&quot;shutdown&quot; <p>Optional callback to be invoked when the filter is unregistered or when the library is shutting down. It will be called once at most. This may be called even if &quot;initialize&quot; has never been called.</p> </li> <li>&quot;check&quot; <p>Optional callback that checks if filtering is needed for a given source. The callback receives the following parameters: The filter source, a Git::Raw::Filter::Source object.</p> <p>If the filter should be applied, &quot;Git::Raw::Error-&gt;OK&quot; should be returned. If the filter should be skipped, &quot;Git::Raw::Error-&gt;PASSTHROUGH&quot; should be returned.</p> </li> <li>&quot;apply&quot; <p>Callback that actually filters data.</p> <p>The callback receives the following parameters: The filter source, a Git::Raw::Filter::Source object, $from the source data and $to, a scalar reference where the output should be written to.</p> <p>If the filter successfully writes the output, &quot;Git::Raw::Error-&gt;OK&quot; should be returned. If the filter failed, &quot;Git::Raw::Error-&gt;ERROR&quot; should be returned. If the filter does not want to run, &quot;Git::Raw::Error-&gt;PASSTHROUGH&quot; should be returned.</p> </li> <li>&quot;cleanup&quot; <p>Optional callback to clean up after filtering has been applied.</p> </li>
</ul> <h3>register( $priority )</h3>
<p>Register the filter with priority $priority.</p> <h3>unregister( )</h3>
<p>Remove the filter.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
