---
title: "combo.cfg(5)"
name: "combo-cfg"
section: "5"
letter: "c"
url: "/docs/linux/man/5-combo-cfg/"
description: "combo.cfg – Configuration of combostatus tool"
---

<p>combo.cfg – Configuration of combostatus tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>$XYMONHOME/etc/combo.cfg</code></pre><h2>DESCRIPTION</h2>
<p><i>combostatus(1)</i> uses it's own configuration file, $XYMONHOME/etc/combo.cfg Each line in this file defines a combined test.</p>
 <h2>FILE FORMAT</h2>
<p>Each line of the file defines a new combined test. Blank lines and lines starting with a hash mark (#) are treated as comments and ignored.</p>
<p>The configuration file uses the hostnames and testnames that are already used in your Xymon hosts.cfg file. These are then combined using normal logical operators - &quot;||&quot; for &quot;or&quot;, &quot;&amp;&amp;&quot; for &quot;and&quot; etc.</p>
<p>A simple test - e.g. &quot;Web1.http&quot; - results in the value &quot;1&quot; if the &quot;http&quot; test for server &quot;Web1&quot; is green, yellow or clear. It yields the value &quot;0&quot; if it is red, purple or blue.</p>
<p>Apart from the logical operations, you can also do integer arithmetic and comparisons. E.g. the following is valid:</p>
<p>WebCluster.http = (Web1.http + Web2.http + Web3.http) &gt;= 2</p>
<p>This test is green if two or more of the http tests for Web1, Web2 and Web3 are green.</p>
<p>The full range of operators are:</p>
<p> <br/> + Add <br/> - Subtract <br/> * Multiply <br/> / Divide <br/> % Modulo <br/> | Bit-wise &quot;or&quot; <br/> &amp; Bit-wise &quot;and&quot; <br/> || Logical &quot;or&quot; <br/> &amp;&amp; Logical &quot;and&quot; <br/> &gt; Greater than <br/> &lt; Less than <br/> &gt;= Greater than or equal <br/> &lt;= Less than or equal <br/> == Equal</p>
<p>There is currently no support for a &quot;not&quot; operator. If you need it, use the transcription &quot;(host.test == 0)&quot; instead of &quot;!host.test&quot;.</p>
<p>NB: All operators have EQUAL PRECEDENCE. If you need something evaluated in a specific order, use parentheses to group the expressions together.</p>
<p>If the expression comes out as &quot;0&quot;, the combined test goes red. If it comes out as non-zero, the combined test is green.</p>
<p>Note: If the expression involves hostnames with a character that is also an operator - e.g. if you have a host &quot;t1-router-newyork.foo.com&quot; with a dash in the hostname - then the operator-character must be escaped with a backslash '\' in the expression, or it will be interpreted as an operator. E.g. like this:</p>
<p> <br/> nyc.conn = (t1\-router\-nyc.conn || backup\-router\-nyc.conn)</p>

 <h2>EXAMPLE</h2>
<p>WebCluster.http = (Web1.http || Web2.http) <br/> AppSrvCluster.procs = (AppSrv1.conn &amp;&amp; AppSrv1.procs) || (AppSrv2.conn &amp;&amp; AppSrv2.procs) <br/> Customer.cluster = WebCluster.http &amp;&amp; AppSrvCluster.procs</p>
<p>The first line defines a new test, with hostname &quot;WebCluster&quot; and the columnname &quot;http&quot;. It will be green if the http test on either the &quot;Web1&quot; or the &quot;Web2&quot; server is green.</p>
<p>The second line defines a &quot;procs&quot; test for the &quot;AppSrvCluster&quot; host. Each of the AppSrv1 and AppSrv2 hosts is checked for &quot;conn&quot; (ping) and their &quot;procs&quot; test. On each host, both of these must be green, but the combined test is green if that condition is fulfilled on just one of the hosts.</p>
<p>The third line uses the two first tests to build a &quot;double combined&quot; test, defining a test that shows the overall health of the system.</p>

 <h2>FILES</h2>
<p><b>$XYMONHOME/etc/combo.cfg</b></p>
 <h2>SEE ALSO</h2>
<p>combostatus(1)</p>
