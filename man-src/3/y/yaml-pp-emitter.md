---
title: "YAML::PP::Emitter(3)"
name: "yaml-pp-emitter"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-emitter/"
description: "YAML::PP::Emitter – Emitting events"
---

<p>YAML::PP::Emitter – Emitting events</p> <h2>SYNOPSIS</h2>
<pre><code>    my $emitter = YAML::PP::Emitter-&gt;new(
        indent =&gt; 4,
    );
    $emitter-&gt;init;
    $emitter-&gt;stream_start_event;
    $emitter-&gt;document_start_event({ implicit =&gt; 1 });
    $emitter-&gt;sequence_start_event;
    $emitter-&gt;scalar_event({ value =&gt; $input, style =&gt; $style });
    $emitter-&gt;sequence_end_event;
    $emitter-&gt;document_end_event({ implicit =&gt; 1 });
    $emitter-&gt;stream_end_event;
    my $yaml = $emitter-&gt;writer-&gt;output;
    $emitter-&gt;finish;</code></pre><h2>DESCRIPTION</h2>
<p>The emitter emits events to YAML. It provides methods for each event type. The arguments are mostly the same as the events from YAML::PP::Parser.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $emitter = YAML::PP::Emitter-&gt;new(
        indent =&gt; 4,
    );
    </pre> <p>Constructor. Currently takes these options:</p> </dd>
</dl> <dl> 
<dt>indent</dt> 
 
<dt>writer</dt> 

</dl> 
<dl> 
<dt>stream_start_event, stream_end_event, document_start_event, document_end_event, sequence_start_event, sequence_end_event, mapping_start_event, mapping_end_event, scalar_event, alias_event</dt> 
 
<dt>indent, set_indent</dt> 
<dd>Getter/setter for number of indentation spaces. <p>TODO: Currently sequences are always zero-indented.</p> </dd> 
<dt>writer, set_writer</dt> 
<dd>Getter/setter for the writer object. By default YAML::PP::Writer. You can pass your own writer if you want to output the resulting YAML yourself.</dd> 
<dt>init</dt> 
<dd>Initialize</dd> 
<dt>finish</dt> 

</dl>
