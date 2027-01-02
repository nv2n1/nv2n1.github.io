---
title: "HTTP::OAI::Record(3)"
name: "http-oai-record"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-record/"
description: "HTTP::OAI::Record – Encapsulates an OAI record"
---

<p>HTTP::OAI::Record – Encapsulates an OAI record</p> <h2>SYNOPSIS</h2>
<pre><code>        use HTTP::OAI::Record;
        # Create a new HTTP::OAI Record
        my $r = new HTTP::OAI::Record();
        $r-&gt;header-&gt;identifier('oai:myarchive.org:oid-233');
        $r-&gt;header-&gt;datestamp('2002-04-01');
        $r-&gt;header-&gt;setSpec('all:novels');
        $r-&gt;header-&gt;setSpec('all:books');
        $r-&gt;metadata(new HTTP::OAI::Metadata(dom=&gt;$md));
        $r-&gt;about(new HTTP::OAI::Metadata(dom=&gt;$ab));</code></pre><h2>METHODS</h2>
<dl> 
<dt>$r = new HTTP::OAI::Record( %opts )</dt> 
<dd>This constructor method returns a new HTTP::OAI::Record object. <p>Options (see methods below):</p>  <pre>        header =&gt; $header
        metadata =&gt; $metadata
        about =&gt; [$about]
    </pre> </dd> 
<dt>$r-&gt;header([HTTP::OAI::Header])</dt> 
<dd>Returns and optionally sets the record header (an HTTP::OAI::Header object).</dd> 
<dt>$r-&gt;metadata([HTTP::OAI::Metadata])</dt> 
<dd>Returns and optionally sets the record metadata (an HTTP::OAI::Metadata object).</dd> 
<dt>$r-&gt;about([HTTP::OAI::Metadata])</dt> 
<dd>Optionally adds a new About record (an HTTP::OAI::Metadata object) and returns an array of objects (may be empty).</dd>
</dl> <h3>Header Accessor Methods</h3>
<p>These methods are equivalent to &quot;$rec-&gt;header-&gt;$method([$value])&quot;.</p>
<dl> 
<dt>$r-&gt;identifier([$identifier])</dt> 
<dd>Get and optionally set the record OAI identifier.</dd> 
<dt>$r-&gt;datestamp([$datestamp])</dt> 
<dd>Get and optionally set the record datestamp.</dd> 
<dt>$r-&gt;status([$status])</dt> 
<dd>Get and optionally set the record status (valid values are 'deleted' or undef).</dd> 
<dt>$r-&gt;<b>is_deleted()</b></dt> 
<dd>Returns whether this record's status is deleted.</dd>
</dl>
