---
title: "AtteanX::Plan::LDF::Triple(3)"
name: "atteanx-plan-ldf-triple"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-plan-ldf-triple/"
description: "AtteanX::Plan::LDF::Triple – Plan for evaluation of Linked Data Fragments"
---

<p>AtteanX::Plan::LDF::Triple – Plan for evaluation of Linked Data Fragments</p> <h2>SYNOPSIS</h2>
<p>This is typically only constructed by planning hacks deep in the code, but might look like e.g.:</p><pre><code>  use v5.14;
  use AtteanX::Plan::LDF::Triple;
  my $ldf_plan = AtteanX::Plan::LDF::Triple-&gt;new(subject =&gt; $subject,
                                                        predicate =&gt; $predicate,
                                                        object =&gt; $object);</code></pre><h2>DESCRIPTION</h2>
<p>This plan class will aid a query planner that seeks to incorporate Linked Data Fragments into the query planning.</p>
