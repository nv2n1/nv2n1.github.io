---
title: "Biblio::COUNTER(3)"
name: "biblio-counter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-counter/"
description: "Biblio::COUNTER – COUNTER Codes of Practice report processing"
---

<p>Biblio::COUNTER – COUNTER Codes of Practice report processing</p> <h2>SYNOPSIS</h2>
<pre><code>    # --- Process a report
    
    # (1) Using Biblio::COUNTER
    $report = Biblio::COUNTER-&gt;report(\*STDIN)-&gt;process;
    $report = Biblio::COUNTER-&gt;report($file)-&gt;process;
    
    # (2) Using Biblio::COUNTER::Processor or a subclass
    $processor = Biblio::COUNTER::Processor::Default-&gt;new;\
    $report = $processor-&gt;run(\*STDIN);
    $report = $processor-&gt;run($file);
    $report = $processor-&gt;run(Biblio::COUNTER-&gt;new(\*STDIN));
    
    # --- Access information in a processed report
    
    warn "Invalid report" unless $report-&gt;is_valid;
    
    # Access data in the report
    $name      = $report-&gt;name;
                   # e.g., "Database Report 2 (R2)"
    $descrip   = $report-&gt;description;
                   # e.g., "Turnaways by Month and Database"
    $date_run  = $report-&gt;date_run;
                   # e.g., "2008-04-11"
    $criteria  = $report-&gt;criteria;
    $publisher = $report-&gt;publisher;
    $platform  = $report-&gt;platform;
    $periods   = $report-&gt;periods;
                   # e.g., [ "2008-01", "2008-02", "2008-03" ]
    
    foreach $rec ($report-&gt;records) {
        $title     = $rec-&gt;{title};
        $publisher = $rec-&gt;{publisher};
        $platform  = $rec-&gt;{platform};
        $count     = $rec-&gt;{count};
        foreach $period (@periods) {
            $period_count = $count-&gt;{$period};
            while (($metric, $n) = each %$period_count) {
                # e.g., ("turnaways", 3)
            }
        }
    }</code></pre><h2>NOTE</h2>
<p>Because the COUNTER Codes of Practice are so poorly written and documented, with incomplete specifications and inconsistent terminology, it has been necessary to make certain assumptions and normalizations in the code and documentation of this module.</p>
<p>First, all reports must be in plain text, tab- or comma-delimited format; Excel spreadsheets are not allowed. (To convert an Excel spreadsheet to tab-delimited text, consider using Spreadsheet::ParseExcel::Simple.</p>
<p>(XML formats may be handled in a future version of this module.)</p>
<p>Some terminology notes are in order:</p>
<dl> 
<dt><b>name</b></dt> 
<dd>The <b>name</b> of a report fully denotes the report's type and the version of the COUNTER Codes of Practice that defines it. For example, &quot;Journal Report 1 (R2)&quot;. COUNTER sometimes refers to this as the report <i>title</i>.</dd> 
<dt><b>description</b></dt> 
<dd>This is the phrase, also defined by the COUNTER Codes of Practice, that describes the contents of a report. For example, <b>Journal Report 1</b> is described as &quot;Number of Successful Full-Text Article Requests by Month and Journal&quot;.</dd> 
<dt><b>code</b></dt> 
<dd>This is the term I use for the short name that identifies the type, <b>but not the version</b>, of a COUNTER report. For example, &quot;JR1&quot; is the code for <b>Journal Report 1</b> reports.</dd> 
<dt><b>metric</b></dt> 
<dd>A metric is a particular measure of usage (or non-usage), including the number of searches or sessions in a database or the number of full-text articles in a journal downloaded successfully.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>report</b>(<i></i><i>$how</i><i></i>, [<i></i><i>%args</i><i></i>])</dt> 
<dd>Create a new report instance. <p>Set <i></i><i>$how</i><i></i> to a glob ref (e.g., &quot;\*STDIN&quot;) to specify a filehandle from which an existing report will be read.</p> <p>Specify a report name in <i></i><i>$how</i><i></i> (e.g., &quot;Database Report 2 (R2)&quot;) to instantiate a new, empty report. (Report generation is not yet implemented.)</p> <p><i></i><i>%args</i><i></i> may contain any of the following:</p> </dd>
</dl> <dl> 
<dt><b>treat_blank_counts_as_zero</b></dt> 
<dd>If set to a true value, a blank cell where a count was expected is treated as if it contained a zero; otherwise, blank counts are silently ignored (the default).</dd> 
<dt><b>change_not_available_to_blank</b></dt> 
<dd>If set to a true value (the default), the value &quot;n/a&quot;) in a count field will be changed to the empty string. It will <b>never</b> be treated as if it were zero, regardless of the <b>treat_blank_counts_as_zero</b> setting.</dd> 
<dt><b>callback</b></dt> 
<dd>Get or set a reference to a hash of (<i></i><i>$event</i><i></i>, <i></i><i>$code</i><i></i>) pairs specifying what to do for each of the events described under CALLBACKS. <p>Each <i></i><i>$code</i><i></i> must be a coderef, not the name of a function or method.</p> <p>If an event is not specified in this hash, then the default action for the event will be taken.</p> </dd>
</dl> 
<dl> 
<dt><b>name</b></dt> 
<dd>Get or set the report's name: this is the official name defined by the COUNTER codes of practice. See &quot;REPORTS SUPPORTED&quot; for a complete list of the reports supported by this version of Biblio::COUNTER.</dd> 
<dt><b>code</b></dt> 
<dd>Get or set the report's code: this is the short string (e.g., &quot;JR1&quot;) that identifies the type, <b>but not the version</b>, of a COUNTER report.</dd> 
<dt><b>description</b></dt> 
<dd>Get or set the report's description: this is the official description defined by the COUNTER codes of practice. For example, the &quot;Journal Report 1 (R2)&quot; report has the description &quot;Number of Successful Full-Text Article Requests by Month and Journal&quot;.</dd> 
<dt><b>date_run</b></dt> 
<dd>Get or set the date on which the report was run. The date, if valid, is in the ISO8601 standard form &quot;YYYY-MM-DD&quot;.</dd> 
<dt><b>criteria</b></dt> 
<dd>Get or set the report criteria. This is a free text field.</dd> 
<dt><b>periods</b></dt> 
<dd>Get or set the periods for which the report contains counts. To simplify things, periods are returned (and must be set) in the ISO 8601 standard form &quot;YYYY-MM&quot;.</dd> 
<dt><b>publisher</b></dt> 
<dd>Get or set the publisher common to all of the resources in the report.</dd> 
<dt><b>platform</b></dt> 
<dd>Get or set the platform common to all of the resources in the report.</dd>
</dl> <h2>CALLBACKS</h2>
<p>While processing a report, a number of different <b>events</b> occur. For example, a <b>fixed</b> event occurs when a field whose value is invalid is corrected. For event different kind of event, a <b>callback</b> may be specified that is triggered each time the event occurs; see the <b>report</b> method for how to specify a callback.</p>
<p>Callbacks must be coderefs, not function or method names.</p>
<p>For example, the following callbacks may be used to provide an indication of the progress in processing it:</p>

<pre>    $record_number = 0;
    %callbacks = (
        'begin_report' =&gt; sub {
            print STDERR &quot;Beginning report: &quot;;
        },
        'end_header' =&gt; sub {
            my ($report, $header) = @_;
            print STDERR $report-&gt;name, &quot;\n&quot;;
        }
        'end_record' =&gt; sub {
            my ($report, $record) = @_;
            ++$record_number;
            print STDERR &quot;$record_number &quot;
                if $record_number % 20 == 0;
            print STDERR &quot;\n&quot;
                if $record_number % 200 == 0;
        },
        'end_report' =&gt; sub {
            my ($report) = @_;
            if ($report-&gt;is_valid) {
                print STDERR &quot;OK\n&quot;;
            }
            else {
                print STDERR &quot;INVALID\n&quot;;
            }
        },
    );
</pre>
<p>By default, the only callback defined is for <b>output</b>; it prints each line of input (corrected, if there were correctable problems) to standard output. (Spurious blank lines are not printed.)</p>
<p>Events fall into four broad categories: <b>structure</b>, <b>validation</b>, <b>tracing</b>, and <b>data</b>.</p> <h3>Structure</h3>
<p>Logically, a COUNTER report has the following structure:</p>

<pre>    report
        header
        body
            record
            record
            ...
</pre>
<dl> 
<dt><b>begin_file</b>(<i></i><i>$report</i><i></i>, <i></i><i>$file</i><i></i>)</dt> 
<dd>Parsing of the given file is beginning. This is always the first event triggered. At the time this callback is invoked, the report has not yet been identified.</dd> 
<dt><b>end_file</b>(<i></i><i>$report</i><i></i>, <i></i><i>$file</i><i></i>)</dt> 
<dd>Parsing of the given file has ended. This is always the last event triggered.</dd> 
<dt><b>begin_report</b>(<i></i><i>$report</i><i></i>)</dt> 
<dd>Processing of the report is beginning. At the time this callback is invoked, the report has not yet been identified.</dd> 
<dt><b>end_report</b>(<i></i><i>$report</i><i></i>)</dt> 
<dd>Processing of the report has ended. This is always the last event triggered.</dd> 
<dt><b>begin_header</b>(<i></i><i>$report</i><i></i>, <i></i><i>$header</i><i></i>)</dt> 
<dd>Processing of the report's header is beginning. The header is everything before the first data row. <p><i></i><i>$header</i><i></i> is a reference to an empty hash; the callback code may, if it wishes, put something into this hash.</p> </dd> 
<dt><b>end_header</b>(<i></i><i>$report</i><i></i>, <i></i><i>$header</i><i></i>)</dt> 
<dd>Processing of the report's header is complete. <p><i></i><i>$header</i><i></i> is a reference to the same hash referenced in the <b>begin_header</b> callback, but which now contains one or more of the elements listed below. (These elements are described under <b>METHODS</b> above):</p> </dd>
</dl> <dl> 
<dt><b>date_run</b></dt> 
<dd>The date on which the report was run, in the ISO8601 standard form &quot;YYYY-MM-DD&quot;.</dd> 
<dt><b>criteria</b></dt> 
<dd>The report criteria.</dd> 
<dt><b>description</b></dt> 
<dd>The report's description (e.g., &quot;Turnaways by Month and Database&quot;).</dd> 
<dt><b>periods</b></dt> 
<dd>The periods for which the report contains counts, in the ISO 8601 standard form &quot;YYYY-MM&quot;.</dd> 
<dt><b>publisher</b></dt> 
<dd>The publisher common to all of the resources in the report.</dd> 
<dt><b>platform</b></dt> 
<dd>The platform common to all of the resources in the report.</dd>
</dl> 
<dl> 
<dt><b>begin_body</b>(<i></i><i>$report</i><i></i>)</dt> 
<dd>Processing of the report's body is beginning. The body is the part of the report that contains data rows.</dd> 
<dt><b>end_body</b>(<i></i><i>$report</i><i></i>)</dt> 
<dd>Processing of the report's body is complete.</dd> 
<dt><b>begin_record</b>(<i></i><i>$report</i><i></i>, <i></i><i>$record</i><i></i>)</dt> 
<dd>Processing of a new record is beginning. (In some COUNTER reports, a record occupies more than one row.) <p><i></i><i>$record</i><i></i> is a reference to a hash, which is empty at the time the event is triggered.</p> </dd> 
<dt><b>end_record</b>(<i></i><i>$report</i><i></i>, <i></i><i>$record</i><i></i>)</dt> 
<dd><i></i><i>$record</i><i></i> is a reference to a hash that contains the data found in the record (title, publisher, counts, etc.). Fields that are invalid and uncorrectable will <b>not</b> be represented in the hash -- e.g., if a title is blank then there will be no <b>title</b> element in the hash.</dd>
</dl> <h3>Validation</h3>
<p>Each of these events is triggered when a cell (or, in the case of <b>skip_blank_row</b>, a row) is validated.</p>
<p>The cell's row and column (e.g., &quot;D7&quot;) may be retrieved by calling &quot;$report-&gt;current_position&quot;.</p>
<p>Note that a single cell may trigger more than one validation event -- e.g., a cell may be trimmed and then deleted -- and there is no guarantee that these events will occur in any particular order.</p>
<dl> 
<dt><b>ok</b>(<i></i><i>$report</i><i></i>, <i></i><i>$field_name</i><i></i>, <i></i><i>$value</i><i></i>)</dt> 
<dd>A cell's value is valid.</dd> 
<dt><b>trimmed</b>(<i></i><i>$report</i><i></i>, <i></i><i>$field_name</i><i></i>, <i></i><i>$value</i><i></i>)</dt> 
<dd>Whitespace has been trimmed from the beginning and/or end of a cell.</dd> 
<dt><b>fixed</b>(<i></i><i>$report</i><i></i>, <i></i><i>$field_name</i><i></i>, <i></i><i>$old_value</i><i></i>, <i></i><i>$new_value</i><i></i>)</dt> 
<dd>A cell's value was invalid but has been corrected.</dd> 
<dt><b>cant_fix</b>(<i></i><i>$report</i><i></i>, <i></i><i>$field_name</i><i></i>, <i></i><i>$value</i><i></i>, <i></i><i>$expected</i><i></i>)</dt> 
<dd>A cell's value is invalid and cannot be corrected. The expected value may be an exact string (e.g., &quot;EBSCOhost&quot;) or merely a general hint (e.g., &quot;&lt;issn&gt;&quot;).</dd> 
<dt><b>deleted</b>(<i></i><i>$report</i><i></i>, <i></i><i>$value</i><i></i>)</dt> 
<dd>A spurious cell has been deleted. (A this time, this only occurs for blank cells at the end of a row.)</dd> 
<dt><b>skip_blank_row</b>(<i></i><i>$report</i><i></i>)</dt> 
<dd>A blank row that doesn't belong here has been skipped.</dd>
</dl> <h3>Tracing</h3>
<dl> 
<dt><b>input</b>(<i></i><i>$line</i><i></i>)</dt> 
<dd>A line of input has been read.</dd> 
<dt><b>line</b>(<i></i><i>$line_number</i><i></i>)</dt> 
<dd>The report processor has moved to the next line of input.</dd> 
<dt><b>output</b>(<i></i><i>$line</i><i></i>)</dt> 
<dd>A new line of output is ready. The default is to print the line to standard output. Both valid and invalid lines, including invalid lines that could not be corrected as well as those that could be corrected, trigger an output event. Blank lines that have been skipped do not.</dd>
</dl> <h3>Data</h3>
<dl> 
<dt><b>count</b>(<i></i><i>$report</i><i></i>, <i></i><i>$scope</i><i></i>, <i></i><i>$metric</i><i></i>, <i></i><i>$period</i><i></i>, <i></i><i>$value</i><i></i>)</dt> 
<dd>A valid count has been identified within the report. <p><i></i><i>$scope</i><i></i> is either &quot;report&quot; (for summary counts that appear at the top of the report) or &quot;record&quot; (for counts that occur within the body of the report).</p> <p><i></i><i>$metric</i><i></i> is the type of event being counted, and is always one of the following:</p> </dd>
</dl> <dl> 
<dt>&quot;requests&quot;</dt> 
 
<dt>&quot;searches&quot;</dt> 
 
<dt>&quot;sessions&quot;</dt> 
 
<dt>&quot;turnaways&quot;</dt> 

</dl> <p><i></i><i>$period</i><i></i> is a year and month, in the ISO8601 form &quot;YYYY-MM&quot;.</p>
<p><i></i><i>$value</i><i></i> is the number of requests (or searches, or whatever).</p>
<p><b>count</b> events are <b>not</b> triggered for blank counts unless the <b>treat_blank_counts_as_zero</b> option was set to a true value when the report was instantiated.</p> <dl> 
<dt><b>count_ytd</b>(<i></i><i>$report</i><i></i>, <i></i><i>$scope</i><i></i>, <i></i><i>$metric</i><i></i>, <i></i><i>$value</i><i></i>) =item <b>count_ytd_html</b>(<i></i><i>$report</i><i></i>, <i></i><i>$scope</i><i></i>, <i></i><i>$metric</i><i></i>, <i></i><i>$value</i><i></i>) =item <b>count_ytd_pdf</b>(<i></i><i>$report</i><i></i>, <i></i><i>$scope</i><i></i>, <i></i><i>$metric</i><i></i>, <i></i><i>$value</i><i></i>)</dt> 
<dd>A valid YTD count has been identified. <p><i></i><i>$scope</i><i></i> is either &quot;report&quot; (for summary counts that appear at the top of the report) or &quot;record&quot; (for counts that occur within the body of the report).</p> </dd>
</dl> <h2>REPORTS SUPPORTED</h2>
<p>Biblio::COUNTER implements processing of text-format (comma- or tab-delimited) COUNTER reports only. XML formats are not supported at this time.</p>
<p>The following is a list of COUNTER reports, with full name and description, that are supported by this version of Biblio::COUNTER:</p>
<dl> 
<dt>&quot;Journal Report 1 (R2)&quot;</dt> 
<dd>Number of Successful Full-Text Article Requests by Month and Journal</dd> 
<dt>&quot;Journal Report 1a (R2)&quot;</dt> 
<dd>Number of Successful Full-Text Article Requests from an Archive by Month and Journal</dd> 
<dt>&quot;Journal Report 2 (R2)&quot;</dt> 
<dd>Turnaways by Month and Journal</dd> 
<dt>&quot;Database Report 1 (R2)&quot;</dt> 
<dd>Total Searches and Sessions by Month and Database</dd> 
<dt>&quot;Database Report 2 (R2)&quot;</dt> 
<dd>Turnaways by Month and Database</dd> 
<dt>&quot;Database Report 3 (R2)&quot;</dt> 
<dd>Total Searches and Sessions by Month and Service</dd>
</dl>
<p>Other reports, including Release 3 reports, will be supported in the future.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.projectcounter.org/&gt;</p> <h2>AUTHOR</h2>
<p>Paul Hoffman (nkuitse AT cpan DOT org).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Paul M. Hoffman.</p>
<p>This is free software, and is made available under the same terms as Perl itself.</p>
