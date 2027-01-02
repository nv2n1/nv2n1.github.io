---
title: "Biblio::COUNTER::Processor(3)"
name: "biblio-counter-processor"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-counter-processor/"
description: "Biblio::COUNTER::Processor – superclass for Biblio::COUNTER processors"
---

<p>Biblio::COUNTER::Processor – superclass for Biblio::COUNTER processors</p> <h2>SYNOPSIS</h2>
<pre><code>    # Use
    use Biblio::COUNTER::Processor;
    $processor = Biblio::COUNTER::Processor-&gt;new;
    $processor-&gt;ignore(@events);
    $report = $processor-&gt;run;
    # Subclass
    use MyProcessor;
    @MyProcessor::ISA = qw(Biblio::COUNTER::Processor);
    # Event handlers
    sub begin_report {
        my ($self, $report) = @_;
        # etc.
    }
    sub count {
        my ($self, $report, $scope, $field, $period, $val) = @_;
        # etc.
    }
    # etc.</code></pre><h2>DESCRIPTION</h2>
<p><b>Biblio::COUNTER::Processor</b> is an inheritable class that provides an intermediate interface to Biblio::COUNTER. When used on its own, it does nothing; subclasses must define handlers for the various events (e.g., &quot;begin_report&quot; or &quot;count&quot;) that are triggered as a report is processed.</p>
<p>Event-handling methods (if defined) are invoked with the arguments documented in Biblio::COUNTER, except that an additional argument (the instance of the Biblio::COUNTER::Processor subclass) is prepended.</p>
<p>For a class that actually <b>does</b> something when events are triggered, see Biblio::COUNTER::Processor::Simple.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    $processor = Biblio::COUNTER::Processor-&gt;new;
    </pre> <p>Create a new processor.</p> </dd> 
<dt><b>run</b>(<i></i><i>$file</i><i></i>)</dt> 
<dd> <pre>    $report = $processor-&gt;run($what);
    </pre> <p>Process the given report.</p> <p><i></i><i>$what</i><i></i> may be a file handle, the name of a file, or an instance of (a subclass of) Biblio::COUNTER::Report.</p> <p>A Biblio::COUNTER::Report object will be instantiated and its <b>process</b> method invoked; each time an event is triggered, a method with the event's name (e.g., &quot;begin_record&quot; or &quot;cant_fix&quot;) is invoked <b>if it is defined</b>. Since this class doesn't define any such methods, the default behavior when an event is triggered is to do nothing.</p> </dd> 
<dt><b>ignore</b>(<i></i><i>@events</i><i></i>)</dt> 
<dd> <pre>    $processor-&gt;ignore(qw/line input output/);
    </pre> <p>Specify the events to ignore. The various events are documented in Biblio::COUNTER.</p> </dd>
</dl> <h2>INHERITANCE</h2>
<p><b>Biblio::COUNTER::Processor</b> is designed to be inheritable; in fact, it doesn't do anything on its own (unless you count <i>ignoring events</i> as doing something).</p> <h2>BUGS</h2>
<p>There are no known bugs. Please report bugs to the author via e-mail (see below).</p> <h2>AUTHOR</h2>
<p>Paul Hoffman (nkuitse AT cpan DOT org)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Paul M. Hoffman.</p>
<p>This is free software, and is made available under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Biblio::COUNTER</p>
<p>Biblio::COUNTER::Report</p>
<p>Biblio::COUNTER::Report::Processor::Simple</p>
