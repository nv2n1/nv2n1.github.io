---
title: "Net::AMQP::Value(3)"
name: "net-amqp-value"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amqp-value/"
description: "Net::AMQP::Value – A collection of classes for typing AMQP data"
---

<p>Net::AMQP::Value – A collection of classes for typing AMQP data</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::AMQP::Value;
  # ... somewhere, in an AMQP table:
    Net::AMQP::Value::String-&gt;new("1")     # not an integer
    Net::AMQP::Value::Integer-&gt;new(" 1")   # not a string
    Net::AMQP::Value::Timestamp-&gt;new(1)    # not an integer
    Net::AMQP::Value::Boolean-&gt;new(1)      # not an integer
    Net::AMQP::Value::true                 # shorthand for ...Boolean-&gt;new(1)
    Net::AMQP::Value::false                # shorthand for ...Boolean-&gt;new(0)</code></pre><h2>DESCRIPTION</h2>
<p>Generally in tables Net::AMQP tries to be smart, so e.g. a table value of '1' or '-1' is transmitted as an integer. When this intelligence becomes a problem, use these classes to type your data. For example, a table value of &quot;Net::AMQP::Value::String-&quot;<b><a href="/docs/linux/man/1-new/">new</a></b>(1)&gt; will be transmitted as the string &quot;1&quot;.</p>
<p>These classes also overload the basics like &quot;&quot;, 0+, and bool so if you use them outside an AMQP table, they will probably Do The Right Thing.</p> <h2>SEE ALSO</h2>
<p>Net::AMQP, Net::AMQP::Common</p>
