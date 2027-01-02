---
title: "counterproc(1)"
name: "counterproc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-counterproc/"
description: "counterproc – process a COUNTER report"
---

<p>counterproc – process a COUNTER report</p> <h2>SYNOPSIS</h2>
<p>counterproc [option...] [file...]</p><p>counterproc -h|--help</p><p>counterproc -V|--version</p><h2>DESCRIPTION</h2>
<p><b>counterproc</b> performs common operations on electronic resource reports that conform (more or less) to the COUNTER Codes of Practice, Release 2. These include report validation, correction of many common errors, and extraction of raw usage data.</p>
<p>The action to take is specified as an option, and the file to process is the sole non-option argument. Standard input is processed if no file is specified.</p>
<p>Output includes the (corrected) report, which is printed to standard output, and whatever other output is appropriate for the desired action, which is printed to standard error.</p> <h2>DIAGNOSTICS</h2>
<p>The exit status of counterproc will be 0 if the report is valid, or -1 if the report is <b>not</b> valid.</p> <h2>OPTIONS</h2>
<p><b>Note:</b> If none of <b>-c</b>, <b>--validate</b>, <b>-A</b>, or <b>--atomize</b> is specified, the report will be processed using Biblio::COUNTER::Processor::Simple, which prints verbose diagnostic information to standard error and the (corrected) report to standard output.</p>
<dl> 
<dt><b>-c</b>, <b>--validate</b></dt> 
<dd>Validate the input. <p>Biblio::COUNTER::Processor::Validate will be used to check the report, printing a count of errors and warnings to standard error and the (corrected) output to standard output.</p> </dd> 
<dt><b>-A</b>, <b>--atomize</b></dt> 
<dd>Extract data from the report, producing a single tab-delimited line for each datum. The data lines are preceded by a single line containing column headers. <p>Each line of output has the following elements, which appear in the order listed:</p> </dd>
</dl> <dl> 
<dt><b>code</b></dt> 
<dd>The short code that indicates the type of the report (e.g., &quot;JR1&quot; or &quot;DB3&quot;).</dd> 
<dt><b>file</b></dt> 
<dd>The name of the file containing the report. Set to &quot;-&quot; if processing standard input.</dd> 
<dt><b>processor</b></dt> 
<dd>The &lt;Biblio::COUNTER::Processor::Atomize|Biblio::COUNTER::Processor::Atomize&gt; instance. (Just ignore this.)</dd> 
<dt><b>report</b></dt> 
<dd>The instance of the appropriate subclass of &lt;Biblio::COUNTER::Report|Biblio::COUNTER::Report&gt;. (Ignore this, too.)</dd> 
<dt><b>period</b></dt> 
<dd>A string of the form <i>YYYY-mm</i> denoting the period in question.</dd> 
<dt><b>metric</b></dt> 
<dd>The type of event counted (&quot;requests&quot;, &quot;sessions&quot;, &quot;searches&quot;, or &quot;turnaways&quot;).</dd> 
<dt><b>count</b></dt> 
<dd>The count itself.</dd> 
<dt><b>platform</b></dt> 
<dd>The platform on which the resource was provided.</dd> 
<dt><b>title</b></dt> 
<dd>The resource title.</dd> 
<dt><b>publisher</b></dt> 
<dd>The resource's publisher. May be the empty string.</dd> 
<dt><b>print_issn</b> (journal reports only)</dt> 
<dd>The journal's print ISSN.</dd> 
<dt><b>online_issn</b> (journal reports only)</dt> 
<dd>The journal's online ISSN.</dd> 
<dt><b>isbn</b> (book reports only)</dt> 
<dd>The book's ISBN.</dd>
</dl> 
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose. The effect of this depends on the action to be taken.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help information and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number and exit. If the <b>-v</b> or <b>--verbose</b> option is specified, print out additional information.</dd> 
<dt><b>-M</b>, <b>--manual</b></dt> 
<dd>View the manual page for <b>counterproc</b>.</dd> 
<dt><b>-L</b>, <b>--license</b></dt> 
<dd>View the license under which <b>counterproc</b> is distributed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Hoffman (nkuitse AT nkuitse DOT com)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Paul M. Hoffman.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl:</p>
<dl> 
<dt>a)</dt> 
<dd>the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version; <p><b>or</b></p> </dd> 
<dt>b)</dt> 
<dd>the &quot;Artistic License&quot;. <p>For the full text of these licenses, see the script file itself or enter the command <b>counterproc -L</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Biblio::COUNTER</p>
<p>Biblio::COUNTER::Report</p>
<p>Biblio::COUNTER::Report::Processor::Simple</p>
<p>Biblio::COUNTER::Report::Processor::Validate</p>
<p>Biblio::COUNTER::Report::Processor::Atomize</p>
