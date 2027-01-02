---
title: "Metrics::Any::Adapter::Null(3)"
name: "metrics-any-adapter-null"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metrics-any-adapter-null/"
description: "\"Metrics::Any::Adapter::Null\" – a metrics reporting adapter which does nothing"
---

<p>&quot;Metrics::Any::Adapter::Null&quot; – a metrics reporting adapter which does nothing</p> <h2>DESCRIPTION</h2>
<p>This Metrics::Any adapter type contains an empty stub implementation of the adapter API, allowing a module to invoke methods on its metrics collector that do not do anything.</p>
<p>A program would run with this adapter by default unless it has requested a different one, via the &quot;use Metrics::Any::Adapter&quot; statement.</p>
<p>This adapter type claims to support batch mode, though the reporting callback will never be invoked.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
