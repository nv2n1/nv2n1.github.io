---
title: "message-pass(1)"
name: "message-pass"
section: "1"
letter: "m"
url: "/docs/linux/man/1-message-pass/"
description: "message-pass – command line Message::Passing runner script"
---

<p>message-pass – command line Message::Passing runner script</p> <h2>SYNOPSIS</h2>
<pre><code>  message-pass [options]
  Options:
   --input           - Input short name (required)
   --output          - Output short name (required)
   --filter          - Filter short name (default Null)
   --decoder         - Decoder short name (default JSON)
   --encoder         - Encoder short name (default JSON)
   --input_options   - JSON options string for input
   --output_options  - JSON options string for output
   --filter_options  - JSON options string for filter
   --decoder_options - JSON options string for decoder
   --encoder_options - JSON options string for encoder
  OR:
   --configfile     - Config file (to load with Config::Any)
                      supplying the above options</code></pre><h2>DESCRIPTION</h2>
<p>Builds a simple chain of Message::Passing components, looking like this:</p>

<pre>    Input =&gt; Decoder =&gt; Filter =&gt; Encoder =&gt; Output
</pre>
<p>This allows you to input a message from one protocol, decode it, process it and then output it again having encoded it.</p>
<p>The simplest example of doing this is:</p>

<pre>    message-pass --input STDIN --output STDOUT
</pre>
<p>Which will echo JSON strings you type back to the terminal.</p> <h2>CLASS NAME EXPANSION</h2>
<p>All short class names undergo expansion as detailed below, except for names which are prefixed with a '+', which implies a full class name.</p>
<p>E.g.</p>

<pre>    message-pass --input '+My::Example::Input' --output STDOUT
</pre>
<p>The expansions are:</p>
<dl> 
<dt>input</dt> 
<dd>Message::Passing::Input::XXX</dd> 
<dt>output</dt> 
<dd>Message::Passing::Output::XXX</dd> 
<dt>filter</dt> 
<dd>Message::Passing::Filter::XXX</dd> 
<dt>encoder</dt> 
<dd>Message::Passing::Filter::Encoder::XXX</dd> 
<dt>decoder</dt> 
<dd>Message::Passing::Filter::Decoder::XXX</dd>
</dl> <h2>CONFIG FILE</h2>
<p>If the &quot;--configfile&quot; option is supplied, then a config file will be used.</p>
<p>The format of data in this config file matches that required of the command line options, e.g.</p>

<pre>    {
        &quot;input&quot;:&quot;XXX&quot;,
        &quot;input_options&quot;:{},
        &quot;output&quot;:&quot;XXX&quot;,
        &quot;output_options&quot;:{},
        &quot;filter&quot;:&quot;XXX&quot;,
        &quot;filter_options&quot;:{},
        &quot;encoder&quot;:&quot;XXX&quot;,
        &quot;encoder_options&quot;:{},
        &quot;decoder&quot;:&quot;XXX&quot;,
        &quot;decoder_options&quot;:{}
    }
</pre>
<p>Any config format supported by Config::Any can be used, however JSON is the only format which is certain to work without additional dependencies which are not required by this module.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing</dt> 
 
<dt>Message::Passing::Manual</dt> 

</dl> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
