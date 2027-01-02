---
title: "Analizo::Metric::AfferentConnections(3)"
name: "analizo-metric-afferentconnections"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-metric-afferentconnections/"
description: "Analizo::Metric::AfferentConnections – Afferent Connections per Class (ACC) metric"
---

<p>Analizo::Metric::AfferentConnections – Afferent Connections per Class (ACC) metric</p> <h2>DESCRIPTION</h2>
<p>The metric calculation is based on the following article and calculates the class connectivity.</p>
<p>PhD Thesis: <i>Monitoramento de metricas de codigo-fonte em projetos de software livre</i> by Paulo Roberto Miranda Meirelles.</p>
<p>See the adaptation of the paragraph about Afferent Connections per Class in the article:</p>
<p>Measures the connectivity of a class. If a class &quot;Ci&quot; access a method or attribute of a class &quot;Cj&quot;, consider &quot;Ci&quot; a client of the supplier class &quot;Cj&quot;, denoting &quot;Ci =&gt; Cj&quot;. Consider the follow function:</p>

<pre>  client(Ci, Cj) = 1, if (Ci =&gt; Cj) and (Ci != Cj)
  client(Ci, Cj) = 0, otherwise.
</pre>
<p>So &quot;ACC(Cj) = (sum(client(Ci, Cj)), i = 1 to N)&quot;, where &quot;N&quot; is the total number of system classes. If the value of this metric is large, a change in the class has substantially more side effects, making maintenance more difficult.</p> <h2>REFERENCES</h2>
<dl> 
<dt>•</dt> 
<dd>Monitoramento de metricas de codigo-fonte em projetos de software livre &lt;https://www.teses.usp.br/teses/disponiveis/45/45134/tde-27082013-090242&gt;</dd>
</dl>
