---
title: "Pod::MinimumVersion(3)"
name: "pod-minimumversion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-minimumversion/"
description: "Pod::MinimumVersion – Perl version for POD directives used"
---

<p>Pod::MinimumVersion – Perl version for POD directives used</p> <h2>SYNOPSIS</h2>
<pre><code> use Pod::MinimumVersion;
 my $pmv = Pod::MinimumVersion-&gt;new (filename =&gt; '/some/foo.pl');
 print $pmv-&gt;minimum_version,"\n";
 print $pmv-&gt;reports;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::MinimumVersion&quot; parses the POD in a Perl script, module, or document, and reports what version of Perl is required to process the directives in it with &quot;pod2man&quot; etc.</p> <h2>CHECKS</h2>
<p>The following POD features are identified.</p>
<ul> <li>5.004: new &quot;=for&quot;, &quot;=begin&quot; and &quot;=end&quot;</li> <li>5.005: new L&lt;display text|target&gt; style display part</li> <li>5.6.0: new C&lt;&lt; foo &gt;&gt; etc double-angles</li> <li>5.8.0: new &quot;=head3&quot; and &quot;=head4&quot;</li> <li>5.8.0: new L&lt;http://some.where.com&gt; URLs. (Before 5.8 the &quot;/&quot; is a &quot;section&quot; separator, giving very poor output.)</li> <li>5.8.0: new E&lt;apos&gt;, E&lt;sol&gt;, E&lt;verbar&gt; chars. (Documented in 5.6.0, but pod2man doesn't recognise them until 5.8.)</li> <li>5.10.0: new &quot;=encoding&quot; command. (Documented in 5.8.0, but &quot;pod2man&quot; doesn't recognise it until 5.10.)</li> <li>5.12.0: new L&lt;display text|http://some.where.com&gt; URL with text. (Before 5.12 the combination of display part and URL was explicitly disallowed by perlpodspec.)</li>
</ul>
<p>POD syntax errors are quietly ignored currently. The intention is only to check what &quot;pod2man&quot; would act on but it's probably a good idea to use &quot;Pod::Checker&quot; first.</p>
<p>&quot;J&lt;&lt; &gt;&gt;&quot; for &quot;Pod::MultiLang&quot; is recognised and is allowed for any Perl, including with double-angles. The assumption is that if you're writing that then you'll first crunch with the &quot;Pod::MultiLang&quot; tools, so it's not important what &quot;pod2man&quot; thinks of it.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;$pmv = Pod::MinimumVersion-&gt;new (key =&gt; value, ...)&quot;</dt> 
<dd>Create and return a new &quot;Pod::MinimumVersion&quot; object which will analyze a document. The document is supplied as one of  <pre>    filehandle =&gt; $fh,
    string     =&gt; 'something',
    filename   =&gt; '/my/dir/foo.pod',
    </pre> <p>For &quot;filehandle&quot; and &quot;string&quot;, a &quot;filename&quot; can be supplied too to give a name in the reports. The handle or string is what's actually read.</p> <p>The &quot;above_version&quot; option lets you set a Perl version of you have or are targeting, so reports are only about features above that level.</p>  <pre>    above_version =&gt; '5.006',
    </pre> </dd> 
<dt>&quot;$version = $pmv-&gt;minimum_version ()&quot;</dt> 
 
<dt>&quot;$report = $pmv-&gt;minimum_report ()&quot;</dt> 
<dd>Return the minimum Perl required for the document in $pmv. <p>&quot;minimum_version&quot; returns a &quot;version&quot; number object (see version). &quot;minimum_report&quot; returns a &quot;Pod::MinimumVersion::Report&quot; object (see &quot;REPORT OBJECTS&quot; below).</p> </dd> 
<dt>&quot;@reports = $pmv-&gt;reports ()&quot;</dt> 
<dd>Return a list of &quot;Pod::MinimumVersion::Report&quot; objects concerning the document in $pmv. <p>These multiple reports let you identify multiple places that a particular Perl is required. With the &quot;above_version&quot; option the reports are only about things higher than that.</p> <p>&quot;minimum_version&quot; and &quot;minimum_report&quot; are simply the highest Perl among these multiple reports.</p> </dd>
</dl> <h2>REPORT OBJECTS</h2>
<p>A &quot;Pod::MinimumVersion::Report&quot; object holds a location within a document and a reason that a particular Perl is needed at that point. The hash fields are</p>

<pre>    filename   string
    linenum    integer, with 1 for the first line
    version    version.pm object
    why        string
</pre>
<dl> 
<dt>&quot;$str = $report-&gt;as_string&quot;</dt> 
<dd>Return a formatted string for the report. Currently this is in GNU file:line style, simply  <pre>    &lt;filename&gt;:&lt;linenum&gt;: &lt;version&gt; due to &lt;why&gt;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>version, Pod::MultiLang, Perl::Critic::Policy::Compatibility::PodMinimumVersion</p>
<p>Perl::MinimumVersion, Perl::Critic::Policy::Modules::PerlMinimumVersion, Perl::Critic::Policy::Compatibility::PerlMinimumVersionAndWhy</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/pod-minimumversion/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011 Kevin Ryde</p>
<p>Pod-MinimumVersion is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Pod-MinimumVersion is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Pod-MinimumVersion. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
