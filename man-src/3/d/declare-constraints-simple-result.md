---
title: "Declare::Constraints::Simple::Result(3)"
name: "declare-constraints-simple-result"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-result/"
description: "Declare::Constraints::Simple::Result – Validation Result"
---

<p>Declare::Constraints::Simple::Result – Validation Result</p> <h2>SYNOPSIS</h2>
<pre><code>  my $result = $constraint-&gt;($value);
  my $message = $result-&gt;message;
  my $path    = $result-&gt;path;</code></pre><h2>DESCRIPTION</h2>
<p>This represents a result returned by a Declare::Constraints::Simple constraint. Objects of this kind overload their boolean context, so the value of the <b>is_valid()</b> accessor is reflected to it.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor. As you will mostly just receive result objects, you should never be required to call this yourself.</p> <h3>set_valid($bool)</h3>
<p>Sets the results validity flag.</p> <h3><b>is_valid()</b></h3>
<p>Boolean accessor telling if this is a true result or not.</p> <h3>set_message($message)</h3>
<p>The error message. Useful only on non-valid results.</p> <h3><b>message()</b></h3>
<p>Returns the message of the result object.</p> <h3>add_to_stack($constraint_name)</h3>
<p>This adds another level at the beginning (!) of the results constraint stack. This is mostly intended to use for the &quot;prepare_generator&quot;method in Declare::Constraints::Simple::Library package.</p> <h3>path([$separator])</h3>
<p>Returns a string containing the <b>stack()</b> contents joined together by the $separator string (defaulting to &quot;.&quot;).</p> <h3><b>stack()</b></h3>
<p>Returns an array reference containing the results currrent stack. This is a list of the constraints path parts. This is usually just the constraints name. If there's additional info, it is appended to the name like &quot;[$info]&quot;.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
