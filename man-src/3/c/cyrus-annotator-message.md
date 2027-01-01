---
title: "Cyrus::Annotator::Message(3)"
name: "cyrus-annotator-message"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cyrus-annotator-message/"
description: "Cyrus::Annotator::Message – representation of a message to annotate"
---

<p>Cyrus::Annotator::Message – representation of a message to annotate</p> <h2>SYNOPSIS</h2>
<pre><code>  use warnings;
  use strict;
  package MyAnnotatorDaemon;
  use base Cyrus::Annotator::Daemon;
  sub annotate_message
  {
      my ($message) = @_;
      $message-&gt;set_flag('\Flagged');
      $message-&gt;set_shared_annotation('/comment', 'Hello!!');
  }
  MyAnnotatorDaemon-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>This module encapsulates a message which is being processed by the annotator daemon.</p> <h2>METHODS</h2>
<p>Cyrus::Annotator::Message has the following methods.</p>
<dl> 
<dt><i>new(%args)</i></dt> 
<dd>Takes the following args:  <pre> # required
 * BODYSTRUCTURE =&gt; parsed bodystructure
 # optional (but you need to provide SOMETHING if your code uses any
 # of the accessors)
 * GUID =&gt; 40 character sha1
 * HEADER =&gt; Mail::Header object with headers pre-parsed
 * FILENAME =&gt; path to rfc822 file
 # totally optional (will be considered empty if not set)
 * FLAGS =&gt; array of already set flags
 * ANNOTATIONS =&gt; array of already set annotations
    </pre> </dd> 
<dt><b><i>fh()</i></b><i></i></dt> 
<dd>returns a read-only filehandle to the raw (rfc822) representation of the full message.</dd> 
<dt><i>decode_part($Part, </i><i>$Content</i><i>)</i></dt> 
<dd>Given some content, decode it from the part's content encoding and charset.</dd> 
<dt><i>read_part_content($Part, </i><i>$nbytes</i><i>)</i></dt> 
<dd>returns the first n bytes of the bodypart passed. This is a section of the bodystructure (hashref). If no part is passed, it's the raw message. <p>If no 'nbytes' is passed, read the entire part.</p> </dd> 
<dt><b><i>header()</i></b><i></i></dt> 
<dd>returns a Mail::Header object containing all the headers of the message.</dd> 
<dt><b><i>bodystructure()</i></b><i></i></dt> 
<dd>returns a structure <p>is a structure closely based on the IMAP BODYSTRUCTURE, decoded into a hash, including recursively all MIME sections. In general, the following items are defined for all body structures:</p> </dd>
</dl> <ul> <li>MIME-Type</li> <li>MIME-Subtype</li> <li>Content-Type</li> <li>Content-Description</li> <li>Content-Disposition</li> <li>Content-Language</li>
</ul> <p>Body structures which have a MIME-Type of 'multipart' contain the following items:</p>
<dl> 
<dt>•</dt> 
<dd>MIME-Subparts</dd>
</dl> <p>For body structures <b>except</b> those that have a MIME-Type of 'multipart', the following are defined:</p>
<ul> <li>Content-ID</li> <li>Content-Description</li> <li>Content-Transfer-Encoding</li> <li>Content-MD5</li> <li>Size</li> <li>Lines</li> <li>Offset</li> <li>HeaderSize</li>
</ul> 
<dl> 
<dt><b><i>guid()</i></b><i></i></dt> 
<dd>returns the hex encoded (40 character) sha1 of the rfc822 representation.</dd> 
<dt><i>has_flag($name)</i></dt> 
 
<dt><i>set_flag($name)</i></dt> 
 
<dt><i>clear_flag($name)</i></dt> 
<dd>Check for the boolean value of a flag with $name, set the flag and remove the flag respectively. <p>Note that changes are not immediate. They will be applied by the annotator at the end.</p> <p>For example:</p>  <pre>  $message-&gt;set_flag(&quot;\\Flagged&quot;);
    </pre> </dd> 
<dt><i>get_shared_annotation($entry)</i></dt> 
 
<dt><i>get_private_annotation($entry)</i></dt> 
 
<dt><i>set_shared_annotation($entry, </i><i>$value</i><i>)</i></dt> 
 
<dt><i>set_private_annotation($entry, </i><i>$value</i><i>)</i></dt> 
 
<dt><i>clear_shared_annotation($entry)</i></dt> 
 
<dt><i>clear_private_annotation($entry)</i></dt> 
<dd>Get, set and clear the value of an annotation, either shared or private. The &quot;get&quot; accessors return a string with the value. Clear is the same as set with $value of the empty string (''). <p>For example:</p>  <pre>  $message-&gt;set_shared_annotation('/comment', 'Hello World');
    </pre> </dd> 
<dt><b><i>get_changed()</i></b><i></i></dt> 
<dd>returns two arrayrefs - [['flagname', 'bool']] and [['entry', 'type', 'value']], e.g. <p>[[&quot;\\Flagged&quot;, 1]], [['/comment', 'value.shared', 'Hello World']]</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><i>RFC3501</i>, <i>RFC5257</i>.</p> <h2>AUTHOR</h2>
<p>Greg Banks &lt;gnb@fastmail.fm&gt;. Bron Gondwana &lt;brong@fastmail.fm&gt;.</p>
