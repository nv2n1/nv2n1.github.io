---
title: "GSSAPI::Status(3)"
name: "gssapi-status"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gssapi-status/"
description: "GSSAPI::Status – methods for handlings GSSAPI statuses"
---

<p>GSSAPI::Status – methods for handlings GSSAPI statuses</p> <h2>SYNOPSIS</h2>
<pre><code>  use GSSAPI;
  
  $status = GSSAPI::Status-&gt;new(GSS_S_COMPLETE, 0);
  if (GSS_ERROR($status-&gt;major)) {
    die "a horrible death";
  }
  if (! $status) {                      # another way of writing the above
    die "a horrible death";
  }
  $status = $some_GSSAPI-&gt;someop($args1, etc);
  if ($status) {
    foreach ($status-&gt;generic_message, $status-&gt;specific_message) {
      print "GSSAPI error: $_\n";
    }
    die "help me";
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;GSSAPI::Status&quot; objects are returned by most other GSSAPI operations. Such statuses consist of a GSSAPI generic code and, for most operations, a mechanism specific code. These numeric codes can be accessed via the methods &quot;major&quot; and &quot;minor&quot;. The standard textual messages that go with the current status can be obtained via the &quot;generic_message&quot; and &quot;specific_message&quot; methods. Each of these returns a list of text which should presumably be displayed in order.</p>
<p>The generic code part of a GSSAPI::Status is composed of three subfields that can be accessed with the &quot;GSS_CALLING_ERROR&quot;, &quot;GSS_ROUTINE_ERROR&quot;, and &quot;GSS_SUPPLEMENTARY_INFO&quot; functions. The returned values can be compared against the constants whose names start with &quot;GSS_S_&quot; if your code wants to handle particular errors itself. The &quot;GSS_ERROR&quot; function returns true if and only if the given generic code contains neither a calling error nor a routine error.</p>
<p>When evaluated in a boolean context, a &quot;GSSAPI::Status&quot; object will be true if and only if the major status code is &quot;GSS_S_COMPLETE&quot;.</p>
<p>When evaluated in a string contect, a &quot;GSSAPI::Status&quot; object will return the generic and specific messages all joined together with newlines. This may or may not make &quot;die $status&quot; work usefully.</p> <h2>BUGS</h2>
<p>The base objects are currently implemented as a blessed C structure containing the major and minor status codes. It should probably be a blessed array or hash instead, thereby cutting down on the amount of C code involved and making it more flexible.</p> <h2>AUTHOR</h2>
<p>Philip Guenther &lt;pguen@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) RFC2743</p>
