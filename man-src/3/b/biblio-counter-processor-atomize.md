---
title: "Biblio::COUNTER::Processor::Atomize(3)"
name: "biblio-counter-processor-atomize"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-counter-processor-atomize/"
description: "Biblio::COUNTER::Processor::Atomize – break a COUNTER report into itsy pieces"
---

<p>Biblio::COUNTER::Processor::Atomize – break a COUNTER report into itsy pieces</p> <h2>SYNOPSIS</h2>
<pre><code>    use Biblio::COUNTER::Processor::Atomize;
    $processor = Biblio::COUNTER::Processor::Atomize-&gt;new;
    $report = $processor-&gt;run($file_or_filehandle);</code></pre><h2>DESCRIPTION</h2>
<p><b>Biblio::COUNTER::Processor::Atomize</b> breaks a COUNTER report into tiny pieces (figuratively speaking) and executes a callback for each valid usage number it finds.</p>
<p>The callback function should look something like this:</p>

<pre>    sub my_callback {
        my %data = @_;
        $title  = $data{title};
        $count  = $data{count};
        $metric = $data{metric};
        $period = $data{period};
        # etc.
    }
</pre>
<p>The following elements may appear in the hash passed to the callback function:</p>
<dl> 
<dt><b>code</b></dt> 
<dd>The short code that indicates the type of the report (e.g., &quot;JR1&quot; or &quot;DB3&quot;).</dd> 
<dt><b>file</b></dt> 
<dd>The name of the file containing the report. Set to &quot;-&quot; if processing standard input.</dd> 
<dt><b>processor</b></dt> 
<dd>The Biblio::COUNTER::Processor::Atomize instance.</dd> 
<dt><b>report</b></dt> 
<dd>The instance of the appropriate subclass of Biblio::COUNTER::Report</dd> 
<dt><b>period</b></dt> 
<dd>A string of the form <i>YYYY-mm</i> denoting the period in question.</dd> 
<dt><b>metric</b></dt> 
<dd>The type of event counted (&quot;requests&quot;, &quot;sessions&quot;, &quot;searches&quot;, or &quot;turnaways&quot;).</dd> 
<dt><b>count</b></dt> 
<dd>The count itself. The callback is <b>not</b> executed for a blank or invalid count.</dd> 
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
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><b>new</b>(<i></i><i>%args</i><i></i>)</dt> 
<dd> <pre>    $foo = Biblio::COUNTER::Processor::Atomize-&gt;new;
    </pre> <p><i></i><i>%args</i><i></i> is a list of (key, value) pairs. The only key that means anything is <b>callback</b>; the value associated with it is a reference to the desired callback function.</p> <p>The desired callback function prints (to standard output) a single tab-delimited line for each datum, with a header. Each line of output has the following elements, in the order listed:</p> </dd>
</dl> <dl> 
<dt><b>code</b></dt> 
 
<dt><b>file</b></dt> 
 
<dt><b>platform</b></dt> 
 
<dt><b>period</b></dt> 
 
<dt><b>metric</b></dt> 
 
<dt><b>count</b></dt> 
 
<dt><b>title</b></dt> 
 
<dt><b>publisher</b></dt> 
 
<dt><b>print_issn</b> (journal reports only)</dt> 
 
<dt><b>online_issn</b> (journal reports only)</dt> 
 
<dt><b>isbn</b> (book reports only)</dt> 

</dl> 
<dl> 
<dt><b>run</b>(<i></i><i>$file</i><i></i>)</dt> 
<dd> <pre>    $report = $processor-&gt;run($what);
    </pre> <p>Process the given report.</p> <p><i></i><i>$what</i><i></i> may be a file handle, the name of a file, or an instance of (a subclass of) Biblio::COUNTER::Report.</p> </dd>
</dl> <h2>INHERITANCE</h2>
<p><b>Biblio::COUNTER::Processor::Atomize</b> is designed to be inheritable.</p> <h2>BUGS</h2>
<p>There are no known bugs. Please report bugs to the author via e-mail (see below).</p> <h2>AUTHOR</h2>
<p>Paul Hoffman (nkuitse AT cpan DOT org)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Paul M. Hoffman.</p>
<p>This is free software, and is made available under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Biblio::COUNTER</p>
<p>Biblio::COUNTER::Report</p>
<p>Biblio::COUNTER::Report::Processor</p>
