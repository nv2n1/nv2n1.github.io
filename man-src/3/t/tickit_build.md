---
title: "tickit_build(3)"
name: "tickit_build"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_build/"
description: "tickit_build – create a new toplevel Tickit instance with arguments"
---

<p>tickit_build – create a new toplevel Tickit instance with arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
struct TickitBuilder {
  TickitTerm *tt;
  struct TickitTermBuilder term_builder;
  ...
};
Tickit *tickit_build(const struct TickitBuilder *builder);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_build</b>() creates a new toplevel <b>Tickit</b> instance initialised from the various parameters given in the <i>builder</i> struct. Note that the above definition for the struct is incomplete; the actual struct definition contains more fields than shown as some are for internal purposes. User code should only attempt to interact with those fields documented here.</p>
<p>If the <i>tt</i> field is set, it should contain a <b>TickitTerm</b> instance. If left blank, then one will be constructed by passing the nested <i>term_builder</i> structure to <b>tickit_term_build</b>(3).</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_build</b>() returns a pointer to the new instance. On failure, <b>NULL</b> is returned with <i>errno</i> set to indicate the failure.</p> <h2>SEE ALSO</h2>
<p><b>tickit</b>(7)</p>
