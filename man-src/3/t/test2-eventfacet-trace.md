---
title: "Test2::EventFacet::Trace(3)"
name: "test2-eventfacet-trace"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-trace/"
description: "Test2::EventFacet::Trace – Debug information for events"
---

<p>Test2::EventFacet::Trace – Debug information for events</p> <h2>DESCRIPTION</h2>
<p>The Test2::API::Context object, as well as all Test2::Event types need to have access to information about where they were created. This object represents that information.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::EventFacet::Trace;
    my $trace = Test2::EventFacet::Trace-&gt;new(
        frame =&gt; [$package, $file, $line, $subname],
    );</code></pre><h2>FACET FIELDS</h2>
<dl> 
<dt>$string = $trace-&gt;{details}</dt> 
 
<dt>$string = $trace-&gt;<b>details()</b></dt> 
<dd>Used as a custom trace message that will be used INSTEAD of &quot;at &lt;FILE&gt; line &lt;LINE&gt;&quot; when calling &quot;$trace-&gt;debug&quot;.</dd> 
<dt>$frame = $trace-&gt;{frame}</dt> 
 
<dt>$frame = $trace-&gt;<b>frame()</b></dt> 
<dd>Get the call frame arrayref.  <pre>    [$package, $file, $line, $subname]
    </pre> </dd> 
<dt>$int = $trace-&gt;{pid}</dt> 
 
<dt>$int = $trace-&gt;<b>pid()</b></dt> 
<dd>The process ID in which the event was generated.</dd> 
<dt>$int = $trace-&gt;{tid}</dt> 
 
<dt>$int = $trace-&gt;<b>tid()</b></dt> 
<dd>The thread ID in which the event was generated.</dd> 
<dt>$id = $trace-&gt;{cid}</dt> 
 
<dt>$id = $trace-&gt;<b>cid()</b></dt> 
<dd>The ID of the context that was used to create the event.</dd> 
<dt>$uuid = $trace-&gt;{uuid}</dt> 
 
<dt>$uuid = $trace-&gt;<b>uuid()</b></dt> 
<dd>The UUID of the context that was used to create the event. (If uuid tagging was enabled)</dd> 
<dt>($pkg, $file, $line, $subname) = $trace-&gt;call</dt> 
<dd>Get the basic call info as a list.</dd> 
<dt>@caller = $trace-&gt;full_call</dt> 
<dd>Get the full caller(N) results.</dd> 
<dt>$warning_bits = $trace-&gt;warning_bits</dt> 
<dd>Get index 9 from the full caller info. This is the warnings_bits field. <p>The value of this is not portable across perl versions or even processes. However it can be used in the process that generated it to reproduce the warnings settings in a new scope.</p>  <pre>    eval &lt;&lt;EOT;
    BEGIN { ${^WARNING_BITS} = $trace-&gt;warning_bits };
    ... context's warning settings apply here ...
    EOT
    </pre> </dd>
</dl> <h3>DISCOURAGED HUB RELATED FIELDS</h3>
<p>These fields were not always set properly by tools. These are <b>MOSTLY</b> deprecated by the Test2::EventFacet::Hub facets. These fields are not required, and may only reflect the hub that was current when the event was created, which is not necessarily the same as the hub the event was sent through.</p>
<p>Some tools did do a good job setting these to the correct hub, but you cannot always rely on that. Use the 'hubs' facet list instead.</p>
<dl> 
<dt>$hid = $trace-&gt;{hid}</dt> 
 
<dt>$hid = $trace-&gt;<b>hid()</b></dt> 
<dd>The ID of the hub that was current when the event was created.</dd> 
<dt>$huuid = $trace-&gt;{huuid}</dt> 
 
<dt>$huuid = $trace-&gt;<b>huuid()</b></dt> 
<dd>The UUID of the hub that was current when the event was created. (If uuid tagging was enabled).</dd> 
<dt>$int = $trace-&gt;{nested}</dt> 
 
<dt>$int = $trace-&gt;<b>nested()</b></dt> 
<dd>How deeply nested the event is.</dd> 
<dt>$bool = $trace-&gt;{buffered}</dt> 
 
<dt>$bool = $trace-&gt;<b>buffered()</b></dt> 
<dd>True if the event was buffered and not sent to the formatter independent of a parent (This should never be set when nested is 0 or &quot;undef&quot;).</dd>
</dl> <h2>METHODS</h2>
<p><b>Note:</b> All facet frames are also methods.</p>
<dl> 
<dt>$trace-&gt;set_detail($msg)</dt> 
 
<dt>$msg = $trace-&gt;detail</dt> 
<dd>Used to get/set a custom trace message that will be used INSTEAD of &quot;at &lt;FILE&gt; line &lt;LINE&gt;&quot; when calling &quot;$trace-&gt;debug&quot;. <p>detail() is an alias to the &quot;details&quot; facet field for backwards compatibility.</p> </dd> 
<dt>$str = $trace-&gt;debug</dt> 
<dd>Typically returns the string &quot;at &lt;FILE&gt; line &lt;LINE&gt;&quot;. If &quot;detail&quot; is set then its value will be returned instead.</dd> 
<dt>$trace-&gt;alert($MESSAGE)</dt> 
<dd>This issues a warning at the frame (filename and line number where errors should be reported).</dd> 
<dt>$trace-&gt;throw($MESSAGE)</dt> 
<dd>This throws an exception at the frame (filename and line number where errors should be reported).</dd> 
<dt>($package, $file, $line, $subname) = $trace-&gt;<b>call()</b></dt> 
<dd>Get the caller details for the debug-info. This is where errors should be reported.</dd> 
<dt>$pkg = $trace-&gt;package</dt> 
<dd>Get the debug-info package.</dd> 
<dt>$file = $trace-&gt;file</dt> 
<dd>Get the debug-info filename.</dd> 
<dt>$line = $trace-&gt;line</dt> 
<dd>Get the debug-info line number.</dd> 
<dt>$subname = $trace-&gt;subname</dt> 
<dd>Get the debug-info subroutine name.</dd> 
<dt>$sig = trace-&gt;signature</dt> 
<dd>Get a signature string that identifies this trace. This is used to check if multiple events are related. The signature includes pid, tid, file, line number, and the cid.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
