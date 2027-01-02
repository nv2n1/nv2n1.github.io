---
title: "Apache::TestReport(3)"
name: "apache-testreport"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-testreport/"
description: "Apache::TestReport – A parent class for generating bug/success reports"
---

<p>Apache::TestReport – A parent class for generating bug/success reports</p> <h2>Synopsis</h2>
<pre><code>  use Apache::TestReport;
  Apache::TestReport-&gt;new(@ARGV)-&gt;run;</code></pre><h2>Description</h2>
<p>This class is used to generate a bug or a success report, providing information about the system the code was running on.</p> <h2>Overridable Methods</h2> <h3>config</h3>
<p>return the information about user's system</p> <h3>report_to</h3>
<p>return a string containing the email address the report should be sent to</p> <h3>postit_note</h3>
<p>return a string to close the report with, e.g.:</p>

<pre>      my($to, $where) = split '@', $self-&gt;report_to;
      return &lt;&lt;EOF;
  Note: Complete the rest of the details and post this bug report to
  $to &lt;at&gt; $where. To subscribe to the list send an empty
  email to $to-subscribe\@$where.
</pre>
