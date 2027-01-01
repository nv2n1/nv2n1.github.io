---

title: "stubmaker(1)"
name: "stubmaker"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stubmaker/"
description: "stubmaker – Generates client stubs from a WSDL file."
---

<p>stubmaker – Generates client stubs from a WSDL file.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d &lt;dirname&gt;</dt> 
<dd>Specifies the directory you wish to output the files to. The directory must already exist.</dd> 
<dt>-v</dt> 
<dd>Turns on &quot;verbose&quot; output during the code stub generation process. To be honest, there is not much the program outputs, but if you must see something output to the console, then this fits the bill.</dd> 
<dt>--help</dt> 
<dd>Outputs a short help message.</dd> 
<dt>--version</dt> 
<dd>Outputs the current version of stubmaker.</dd>
</dl> <h2>STUB FILES</h2> <h3>STUB SUBROUTINES</h3>
<p>The &quot;class&quot; or &quot;package&quot; created by stubmaker is actually a sub-class of the core SOAP::Lite object. As a result, all methods one can call upon SOAP::Lite one can also call upon generated stubs.</p>
<p>For example, suppose you wanted to obtain readable output from the generated stub, then simply call readable(1) on the stub's instance. See the example below.</p>
<p>The following subroutines are unique to generated stub classes, and help the user control and configure the stub class.</p>
<dl> 
<dt>want_som(boolean)</dt> 
<dd>When set to 1, SOAP::Lite will return SOAP::SOM objects to the user upon invoking a method on a remote service. This is very helpful when you need to check to see if the return value is a SOAP::Fault or not. When set to 0, SOAP::Lite will return the return value of the method.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Invoking stubmaker from the command line</h3>
<p>&gt; perl stubmaker http://www.xmethods.net/sd/StockQuoteService.wsdl Or: &gt; perl &quot;-MStockQuoteService qw(:all)&quot; -le &quot;print getQuote('MSFT')&quot;</p> <h3>Working with stub classes</h3>
<p>Command line: &gt; perl stubmaker http://ws1.api.re2.yahoo.com/ws/soap-demo/full.wsdl</p>
<p>File: echo &gt; use full; &gt; use SOAP::Lite +trace =&gt; qw( debug ); &gt; my $f = new full; &gt; $f-&gt;<b>use_prefix</b>(0); &gt; $f-&gt;<b>readable</b>(1); &gt; $f-&gt;<b>want_som</b>(1); &gt; $som = $f-&gt;echoViaBase64(&quot;foo&quot;);</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2005 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
