---
title: "Carp::Datum::Strip(3)"
name: "carp-datum-strip"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-datum-strip/"
description: "Carp::Datum::Strip – strips most Carp::Datum calls lexically"
---

<p>Carp::Datum::Strip – strips most Carp::Datum calls lexically</p> <h2>SYNOPSIS</h2>
<pre><code> use Carp::Datum::Strip qw(datum_strip);
 datum_strip("-", "-");
 datum_strip($file, "$file.new", ".bak");</code></pre><h2>DESCRIPTION</h2>
<p>This module exports a single routine, <b>datum_strip()</b>, whose purpose is to remove calls to &quot;Carp::Datum&quot; routines lexically.</p>
<p>Because stripping is done lexically, there are some restrictions about what is actually supported. Unless the conventions documented in Carp::Datum are followed, stripping will be incorrect.</p>
<p>The general guidelines are:</p>
<ul> <li>Do not use here documents or generalized quotes (qq) within assertion expression or tags. Write assertions using '' or &quot;&quot;, as appropriate.</li> <li>Assertions can be safely put on several lines, but must end with a semi-colon, outside any string.</li>
</ul>
<p>There are two calls that will never be stripped: <b>VERIFY()</b> and <b>DTRACE()</b>. The <b>VERIFY()</b> is meant to be preserved (or &quot;DREQUIRE&quot; would have been used). &quot;DTRACE&quot;, when called, will be remapped dynamically to some &quot;Log::Agent&quot; routine, depending on the trace level. See Carp::Datum for details.</p> <h2>INTERFACE</h2>
<p>The interface of the <b>datum_strip()</b> routine is:</p>
<dl> 
<dt>&quot;datum_strip&quot; <i>old_file</i>, <i>new_file</i>, [<i>ext</i>]</dt> 
<dd>The <i>old_file</i> specifies the old file path, the one to be stripped. The stripped version will be written to <i>new_file</i>. <p>If the optional third argument <i>ext</i> is given (e.g. &quot;.bak&quot;), then <i>old_file</i> will be renamed with the supplied extension, and <i>new_file</i> will be renamed <i>old_file</i>. Renaming only occurs if stripping was successful (i.e. the new file was correctly written to disk).</p> <p>The lowest nine &quot;rwx&quot; mode bits from <i>old_file</i> are preserved when creating <i>new_file</i>.</p> <p>Both <i>old_file</i> and <i>new_file</i> can be set to &quot;-&quot;, in which case STDIN and STDOUT are used, respectively, and no renaming can occur, nor any mode bit propagation.</p> <p>Returns true on success, &quot;undef&quot; on error.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Christophe Dehaudt and Raphael Manfredi are the original authors.</p>
<p>Send bug reports, hints, tips, suggestions to Dave Hoover at &lt;squirrel@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>Carp::Datum</b>(3).</p>
