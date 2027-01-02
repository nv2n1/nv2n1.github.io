---
title: "Biblio::COUNTER::Processor::Validate(3)"
name: "biblio-counter-processor-validate"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-counter-processor-validate/"
description: "Biblio::COUNTER::Processor::Validate – simple COUNTER report validator"
---

<p>Biblio::COUNTER::Processor::Validate – simple COUNTER report validator</p> <h2>SYNOPSIS</h2>
<pre><code>    use Biblio::COUNTER::Processor::Validate;
    $processor = Biblio::COUNTER::Processor::Validate-&gt;new;
    $report = $processor-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p><b>Biblio::COUNTER::Processor::Validate</b> processes a COUNTER report and prints a verbose stream of data from the report to standard error, while printing the report <b>with corrections</b> to standard output.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><b>new</b>(<i></i><i>%args</i><i></i>)</dt> 
<dd> <pre>    $processor = Biblio::COUNTER::Processor::Validate-&gt;new;
    </pre> </dd> 
<dt><b>run</b>(<i></i><i>$file</i><i></i>)</dt> 
<dd> <pre>    $report = $processor-&gt;run($what);
    </pre> <p>Process the given report.</p> <p><i></i><i>$what</i><i></i> may be a file handle, the name of a file, or an instance of (a subclass of) Biblio::COUNTER::Report.</p> </dd> 
<dt><b>ignore</b>(<i></i><i>@events</i><i></i>)</dt> 
<dd> <pre>    $processor-&gt;ignore(qw/line input output/);
    </pre> <p>Specify the events to ignore. The various events are documented in Biblio::COUNTER.</p> </dd>
</dl> <h2>INHERITANCE</h2>
<p><b>Biblio::COUNTER::Processor::Validate</b> is designed to be inheritable.</p> <h2>BUGS</h2>
<p>There are no known bugs. Please report bugs to the author via e-mail (see below).</p> <h2>TO DO</h2>
<p>Document in detail the output that's produced.</p> <h2>AUTHOR</h2>
<p>Paul Hoffman (nkuitse AT cpan DOT org)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Paul M. Hoffman.</p>
<p>This is free software, and is made available under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Biblio::COUNTER</p>
<p>Biblio::COUNTER::Report</p>
<p>Biblio::COUNTER::Report::Processor</p>
