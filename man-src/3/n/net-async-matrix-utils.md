---
title: "Net::Async::Matrix::Utils(3)"
name: "net-async-matrix-utils"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-matrix-utils/"
description: "\"Net::Async::Matrix::Utils\" – support utilities for Net::Async::Matrix"
---

<p>&quot;Net::Async::Matrix::Utils&quot; – support utilities for Net::Async::Matrix</p>  <h2>FUNCTIONS</h2> <h3>parse_formatted_message</h3>
<pre>   $st = parse_formatted_message( $content )
</pre>
<p>Given the content of a &quot;m.room.message&quot; event of &quot;m.text&quot; or &quot;m.emote&quot; type, returns a String::Tagged instance containing the text of the message with formatting in String::Tagged::Formatting style. If the message is not formatted, or the formatting is of a kind not recognised, the plain-text body is returned in an instance with no tags.</p>
<p>The following formats are recognised:</p>
<dl> 
<dt>org.matrix.custom.html</dt> 
<dd>This format requires the presence of HTML::TreeBuilder to parse; it will be ignored if this module is not available.  <pre> HTML              | String::Tagged::Formatting
 ------------------+---------------------------
 &lt;b&gt;, &lt;strong&gt;     | 'bold'
 &lt;i&gt;, &lt;em&gt;         | 'italic'
 &lt;u&gt;               | 'under'
 &lt;strike&gt;          | 'strike'
 &lt;tt&gt;, &lt;code&gt;      | 'monospace'
 &lt;font color=&quot;...&quot; | 'fg'
    </pre> </dd>
</dl> <h3>build_formatted_message</h3>
<pre>   $content = build_formatted_message( $str )
</pre>
<p>Given a String::Tagged::Formatting instance or plain string, returns a content HASH reference encoding the formatting the message. Plain strings are returned simply as a plain-text body; formatted instances will be output as formatted content if possible:</p>
<dl> 
<dt>org.matrix.custom.html</dt> 
<dd>This format is output for formatted messages if String::Tagged::HTML is available.  <pre> String::Tagged::Formatting | HTML
 ---------------------------+--------------------
 'bold'                     | &lt;strong&gt;
 'italic'                   | &lt;em&gt;
 'under'                    | &lt;u&gt;
 'strike'                   | &lt;strike&gt;
 'monospace'                | &lt;code&gt;
 'fg'                       | &lt;font color=&quot;...&quot;&gt;
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
