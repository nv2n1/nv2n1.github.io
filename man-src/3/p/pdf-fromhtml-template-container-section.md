---
title: "PDF::FromHTML::Template::Container::Section(3)"
name: "pdf-fromhtml-template-container-section"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-section/"
description: "PDF::FromHTML::Template::Container::Section – Provide pagebreak control for a group of children"
---

<p>PDF::FromHTML::Template::Container::Section – Provide pagebreak control for a group of children</p>
<p>-head1 DESCRIPTION</p>
<p>To provide a keep-together for children. If a pagebreak would occur within the section tag, then the entire branch is rendered on the next page. If the branch would take more than a page anyways, the section tag is ignored.</p> <h2>NODE NAME</h2>
<p>SECTION</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;section&gt;
    .. Children here ...
  &lt;/section&gt;
</pre>
<p>The children will be rendered on the same page, if at all possible.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p>
