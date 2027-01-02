---
title: "csv2rdf(1)"
name: "csv2rdf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv2rdf/"
description: "csv2rdf – converts CSV to RDF"
---

<p>csv2rdf – converts CSV to RDF</p> <h2>SYNOPSIS</h2>
<pre><code>csv2rdf -b &lt;instance-base&gt; -p &lt;property-base&gt; [-c &lt;classname&gt;] [-i &lt;identity column(s)&gt;] [-l &lt;label columns&gt;] [-s &lt;N&gt;] [-o &lt;output&gt;] [-f configfile] [--col&lt;N&gt; &lt;colspec&gt;] [--prop&lt;N&gt; &lt;property&gt;] &lt;[-d &lt;delim&gt;] [-C] [files...]</code></pre><h2>DESCRIPTION</h2>
<p>Reads csv files from stdin or given files</p>
<dl> 
<dt>if <b>-d</b> is given, use this delimiter</dt> 
 
<dt>if <b>-s</b> is given, skips N lines at the start</dt> 
 
<dt>Creates a URI from the columns given to <b>-i</b>, or automatically by numbering if none is given</dt> 
 
<dt>Outputs RDFS labels from the columns given to <b>-l</b></dt> 
 
<dt>if <b>-c</b> is given adds a type triple with the given classname</dt> 
 
<dt>if <b>-C</b> is given, the class is defined as rdfs:Class</dt> 
 
<dt>Outputs one RDF triple per column in each row.</dt> 
 
<dt>Output is in n3 format.</dt> 
 
<dt>Output is stdout, unless <b>-o</b> is specified</dt> 

</dl>
<p>Long options also supported: <b>--base</b>, <b>--propbase</b>, <b>--ident</b>, <b>--class</b>, <b>--label</b>, <b>--out</b>, <b>--defineclass</b></p>
<p>Long options <b>--col0</b>, <b>--col1</b>, ... can be used to specify conversion for columns.</p>
<dl> 
<dt>Conversions can be:</dt> 

<dd>float(), int(), split(sep, [more]), uri(base, [class]), date(format)</dd></dl>
<p>Long options <b>--prop0</b>, <b>--prop1</b>, ... can be used to use specific properties, rather than ones auto-generated from the headers</p>
<p><b>-f</b> says to read config from a .ini/config file - the file must contain one section called csv2rdf, with keys like the long options, i.e.:</p>
<dl> 
<dt><b> <br/> [csv2rdf]</b></dt> 
<dd>out=output.n3 <br/> base=http://example.org/ <br/> col0=split(&quot;;&quot;) <br/> col1=split(&quot;;&quot;, uri(&quot;http://example.org/things/&quot;, <br/> &quot;http://xmlns.com/foaf/0.1/Person&quot;)) <br/> col2=float() <br/> col3=int() <br/> col4=date(&quot;%Y-%b-%d %H:%M:%S&quot;)  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Olivier Berger &lt;obergix@debian.org&gt;, for the Debian distribution.</p>
