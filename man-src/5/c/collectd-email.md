---
title: "collectd-email(5)"
name: "collectd-email"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-email/"
description: "collectd-email – Documentation of collectd's \"email plugin\""
---

<p>collectd-email – Documentation of collectd's &quot;email plugin&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  # See collectd.conf(5)
  LoadPlugin email
  # ...
  &lt;Plugin email&gt;
    SocketGroup "collectd"
    SocketPerms "0770"
    MaxConns 5
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;email plugin&quot; opens an UNIX-socket over which one can submit email statistics, such as the number of &quot;ham&quot;, &quot;spam&quot;, &quot;virus&quot;, etc. mails received/handled, spam scores and matched spam checks.</p>
<p>This plugin is intended to be used with the Mail::SpamAssassin::Plugin::Collectd SpamAssassin-plugin which is included in <i>contrib/</i>, but is of course not limited to that use.</p> <h2>OPERATION</h2>
<p>This plugin collects data indirectly by providing a UNIX-socket that external programs can connect to. A simple line based protocol is used to communicate with the plugin:</p>
<ul> <li>E-Mail type (e.g. &quot;ham&quot;, &quot;spam&quot;, &quot;virus&quot;, ...) and size (bytes):  <pre>  e:&lt;type&gt;:&lt;size&gt;
    </pre> <p>If &quot;size&quot; is less than or equal to zero, &quot;size&quot; is ignored.</p> </li> <li>Spam score:  <pre>  s:&lt;value&gt;
    </pre> </li> <li>Successful spam checks (e.g. &quot;BAYES_99&quot;, &quot;SUBJECT_DRUG_GAP_C&quot;, ...):  <pre>  c:&lt;type1&gt;[,&lt;type2&gt;,...]
    </pre> <p>Each line is limited to 256 characters (including the newline character). Longer lines will be ignored.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>The &quot;email plugin&quot; has been written by Sebastian Harl &lt;sh at tokkee.org&gt;.</p>
<p>The SpamAssassin-plugin has been written by Alexander Wirt &lt;formorer at formorer.de&gt;.</p>
<p>This manpage has been written by Florian Forster &lt;octo at collectd.org&gt;.</p>
