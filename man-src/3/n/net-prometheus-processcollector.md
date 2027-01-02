---
title: "Net::Prometheus::ProcessCollector(3)"
name: "net-prometheus-processcollector"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-processcollector/"
description: "\"Net::Prometheus::ProcessCollector\" – obtain a process collector for the OS"
---

<p>&quot;Net::Prometheus::ProcessCollector&quot; – obtain a process collector for the OS</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Prometheus::ProcessCollector;
   my $collector = Net::Prometheus::ProcessCollector-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This module-loading package provides a method that attempts to load a process collector appropriate for the host OS it is running on.</p>
<p>The following OS-specific modules are provided with this distribution:</p>
<dl> 
<dt>•</dt> 
<dd>Net::Prometheus::ProcessCollector::linux</dd>
</dl>
<p>Other OSes may be supported by 3rd-party CPAN modules by following this naming pattern based on the value of the $^O variable on the OS concerned.</p> <h2>MAGIC CONSTRUCTORS</h2> <h3>new</h3>
<pre>   $collector = Net::Prometheus::ProcessCollector-&gt;new( %args );
</pre>
<p>Attempts to construct a new process collector for the OS named by $^O, passing in any extra arguments into the &quot;new&quot; constructor for the specific class.</p>
<p>If no perl module is found under the appropriate file name, &quot;undef&quot; is returned. If any other error occurs while loading or constructing the instance, the exception is thrown as normal.</p>
<p>Typically a process exporter should support the following named arguments:</p>
<dl> 
<dt>prefix =&gt; STR</dt> 
<dd>A prefix to prepend on all the exported variable names. If not provided, the default should be &quot;process&quot;.</dd> 
<dt>labels =&gt; ARRAY</dt> 
<dd>Additional labels to set on exported variables. If not provided, no extra labels will be set.</dd>
</dl> <h3>for_OS</h3>
<pre>   $collector = Net::Prometheus::ProcessCollector-&gt;for_OS( $os, @args );
</pre>
<p>Attempts to construct a new process collector for the named OS. Except under especially-exceptional circumstances, you don't want to call this method. Call &quot;new&quot; instead.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
