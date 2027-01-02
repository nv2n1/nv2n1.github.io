---
title: "Metabase::Report(3)"
name: "metabase-report"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-report/"
description: "Metabase::Report – a base class for collections of Metabase facts"
---

<p>Metabase::Report – a base class for collections of Metabase facts</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyReport;
  use Metabase::Report;
  our @ISA = qw/Metabase::Report/;
  __PACKAGE__-&gt;load_fact_classes;
  sub report_spec {
    return {
      'Fact::One' =&gt; 1,     # one of Fact::One
      'Fact::Two' =&gt; "0+",  # zero or more of Fact::Two
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Metabase is a system for associating metadata with CPAN distributions. The metabase can be used to store test reports, reviews, coverage analysis reports, reports on static analysis of coding style, or anything else for which datatypes are constructed.</p>
<p>Metabase::Report is a base class for collections of Metabase::Fact objects that can be sent to or retrieved from a Metabase system.</p>
<p>Metabase::Report is itself a subclass of Metabase::Fact and offers the same API, except as described below.</p> <h2>SUBCLASSING</h2>
<p>A subclass of Metabase::Report only requires one method, &quot;report_spec&quot;.</p> <h2>ATTRIBUTES</h2>
<p><i>content</i></p>
<p>The &quot;content&quot; attribute of a Report must be a reference to an array of Metabase::Fact subclass objects.</p> <h2>METHODS</h2>
<p>In addition to the standard &quot;new&quot; constructor, the following &quot;open&quot;, &quot;add&quot; and &quot;close&quot; methods may be used to construct a report piecemeal, instead.</p> <h3>open</h3>
<pre>  $report = Report::Subclass-&gt;open(
    id =&gt; 'AUTHORID/Foo-Bar-1.23.tar.gz',
  );
</pre>
<p>Constructs a new, empty report. The 'id' attribute is required. The 'refers_to' attribute is optional. The 'content' attribute may be provided, but see &quot;add&quot; below. No other attributes may be provided to &quot;new&quot;.</p> <h3>add</h3>
<pre>  $report-&gt;add( 'Fact::Subclass' =&gt; $content );
</pre>
<p>Using the 'id' attribute of the report, this method constructs a new Fact from a class and a content argument. The resulting Fact is appended to the Report's content array.</p> <h3>close</h3>
<pre>  $report-&gt;close;
</pre>
<p>This method validates the report based on all Facts added so far.</p> <h3>facts</h3>
<p>This method returns a list of all the facts in the report. In scalar context, it returns the number of facts in the report.</p> <h2>CLASS METHODS</h2> <h3>fact_classes</h3> <h3>load_fact_classes</h3>
<p>Loads each class listed in the report spec.</p> <h2>ABSTRACT METHODS</h2>
<p>Methods marked as 'required' must be implemented by a report subclass. (The version in Metabase::Report will die with an error if called.)</p>
<p>In the documentation below, the terms 'must, 'must not', 'should', etc. have their usual RFC 2119 meanings.</p>
<p>Methods MUST throw an exception if an error occurs.</p> <h3>report_spec</h3>
<p><b>required</b></p>

<pre>  $spec = Report::Subclass-&gt;report_spec;
</pre>
<p>The &quot;report_spec&quot; method MUST return a hash reference that defines how many Facts of which types must be in the report for it to be considered valid. Keys MUST be class names. Values MUST be non-negative integers that indicate the number of Facts of that type that must be present for a report to be valid, optionally followed by a '+' character to indicate that the report may contain more than the given number.</p>
<p>For example:</p>

<pre>  {
    Fact::One =&gt; 1,     # one of Fact::One
    Fact::Two =&gt; &quot;0+&quot;,  # zero or more of Fact::Two
  }
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
