---
title: "Bio::SearchIO::SearchWriterI(3)"
name: "bio-searchio-searchwriteri"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-searchwriteri/"
description: "Bio::SearchIO::SearchWriterI – Interface for outputting parsed Search results"
---

<p>Bio::SearchIO::SearchWriterI – Interface for outputting parsed Search results</p> <h2>SYNOPSIS</h2>
<p>Bio::SearchIO::SearchWriterI objects cannot be instantiated since this module defines a pure interface.</p><p>Given an object that implements the Bio::SearchIO::SearchWriterI interface, you can do the following things with it:</p><pre><code>    print $writer-&gt;to_string( $result_obj, @args );</code></pre><h2>DESCRIPTION</h2>
<p>This module defines abstract methods that all subclasses must implement to be used for outputting results from Bio::Search::Result::ResultI objects.</p> <h2>AUTHOR</h2>
<p>Steve Chervitz &lt;sac-at-bioperl.org&gt;</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods.</p> <h3>to_string</h3>
<pre> Purpose   : Produces data for each Search::Result::ResultI in a string.
           : This is an abstract method. For some useful implementations,
           : see ResultTableWriter.pm, HitTableWriter.pm, 
           : and HSPTableWriter.pm.
 Usage     : print $writer-&gt;to_string( $result_obj, @args );
 Argument  : $result_obj = A Bio::Search::Result::ResultI object
           : @args = any additional arguments used by your implementation.
 Returns   : String containing data for each search Result or any of its
           : sub-objects (Hits and HSPs).
 Throws    : n/a
</pre> <h3>start_report</h3>
<pre> Title   : start_report
 Usage   : $self-&gt;start_report()
 Function: The method to call when starting a report. You can override it
           to make a custom header
 Returns : string
 Args    : none
</pre> <h3>end_report</h3>
<pre> Title   : end_report
 Usage   : $self-&gt;end_report()
 Function: The method to call when ending a report, this is
           mostly for cleanup for formats which require you to 
           have something at the end of the document (&lt;/BODY&gt;&lt;/HTML&gt;)
           for HTML
 Returns : string
 Args    : none
</pre> <h3>filter</h3>
<pre> Title   : filter
 Usage   : $writer-&gt;filter('hsp', \&amp;hsp_filter);
 Function: Filter out either at HSP,Hit,or Result level
 Returns : none
 Args    : string =&gt; data type,
           CODE reference
</pre>
